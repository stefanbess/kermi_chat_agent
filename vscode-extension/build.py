"""Erstellt ein versioniertes Agent-Plugin oder eine VS-Code-Erweiterung."""

import argparse
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


def build(vsix):
    directory = Path(__file__).resolve().parent
    source = directory.parent / ".github"
    manifest = json.loads((directory / "plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", version):
        raise SystemExit("plugin.json benötigt eine Release-Version im Format MAJOR.MINOR.PATCH.")

    changelog = (directory / "CHANGELOG.md").read_text(encoding="utf-8")
    if not re.search(rf"^## {re.escape(version)}$", changelog, re.MULTILINE):
        raise SystemExit(f"CHANGELOG.md benötigt einen Eintrag für {version}.")

    output = directory / "dist"
    release_name = f"{manifest['name']}-{version}"
    plugin = output / release_name
    archive = output / f"{release_name}.zip"
    extension = output / f"{release_name}.vsix"
    targets = [extension] if vsix else [plugin, archive]
    if any(target.exists() for target in targets):
        raise SystemExit(f"{release_name} existiert bereits in dist.")

    agents = sorted((source / "agents").glob("*.agent.md"))
    skills = sorted((source / "skills").glob("*/SKILL.md"))
    if not agents or not skills:
        raise SystemExit("Unter .github müssen Agenten und Skills vorhanden sein.")

    output.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as temporary:
        staging = Path(temporary) / release_name
        copilot_agents = staging / ("agents" if vsix else "com.github.copilot/agents")
        copilot_agents.mkdir(parents=True)
        for agent in agents:
            shutil.copyfile(agent, copilot_agents / agent.name)
        for skill in skills:
            skill_name = skill.parent.name
            if not re.search(rf"\A---\n(?:(?!^---$)[\s\S])*?^name: {re.escape(skill_name)}$",
                             skill.read_text(encoding="utf-8"), re.MULTILINE):
                raise SystemExit(f"Skill-Name stimmt nicht mit dem Ordner überein: {skill}")
            shutil.copytree(skill.parent, staging / "skills" / skill_name)

        shutil.copytree(source / "copilot" / "vorlagen", staging / "copilot" / "vorlagen")
        for filename in ("README.md", "CHANGELOG.md"):
            shutil.copyfile(directory / filename, staging / filename)
        shutil.copyfile(source / "copilot-instructions.md", staging / "copilot-instructions.md")
        shutil.copyfile(source / "copilot" / "README.md", staging / "copilot" / "README.md")

        if vsix:
            package_extension(staging, manifest, agents, skills, extension)
        else:
            shutil.copyfile(directory / "plugin.json", staging / "plugin.json")
            staged_zip = shutil.make_archive(str(Path(temporary) / release_name), "zip",
                                             root_dir=temporary, base_dir=release_name)
            staging.rename(plugin)
            Path(staged_zip).rename(archive)

    print(f"{len(agents)} Agenten und {len(skills)} Skills paketiert.")
    for target in targets:
        print(target)


def package_extension(staging, manifest, agents, skills, extension):
    package = {
        "name": manifest["name"],
        "version": manifest["version"],
        "description": manifest["description"],
        "displayName": "Kermi Vue für GitHub Copilot",
        "publisher": "kermi",
        "engines": {"vscode": "^1.148.0"},
        "categories": ["AI"],
        "contributes": {
            "chatAgents": [{"path": f"./agents/{agent.name}"} for agent in agents],
            "chatSkills": [{"path": f"./skills/{skill.parent.name}/SKILL.md"} for skill in skills],
        },
    }
    (staging / "package.json").write_text(
        json.dumps(package, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    npx = shutil.which("npx.cmd") or shutil.which("npx")
    if not npx:
        raise SystemExit("Für den VSIX-Build werden Node.js und npm benötigt.")
    staged_extension = staging.parent / extension.name
    subprocess.run(
        [npx, "--yes", "@vscode/vsce@4.1.1", "package", "--no-dependencies",
         "--allow-missing-repository", "--skip-license", "--out", str(staged_extension)],
        cwd=staging, check=True,
    )
    staged_extension.rename(extension)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vsix", action="store_true", help="VS-Code-Erweiterung als VSIX erstellen")
    build(parser.parse_args().vsix)
