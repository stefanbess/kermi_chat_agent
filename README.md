# Kermi Chat Agent

Kermi Chat Agent unterstützt die Entwicklung von Vue- und TypeScript-Anwendungen mit GitHub Copilot in VS Code. Er begleitet Aufgaben von der Zielklärung über die Umsetzung bis zur Prüfung und bindet bei Bedarf Spezialisten für Planung, UI, API und Zustand, Qualitätssicherung und Review ein. Sieben Skills und die Vorlagen für Ziele und Ablaufpläne ergänzen den Arbeitsablauf.

## Installation

1. Öffne in VS Code ab Version 1.148 die Ansicht **Erweiterungen** mit `Strg+Umschalt+X`.
2. Wähle **… → Aus VSIX installieren…** und öffne die zum Release gehörende Datei `kermi-vue-copilot-<Version>.vsix`. Beim lokalen Build findest du sie unter `vscode-extension/dist`.
3. Öffne im Zielprojekt einen neuen GitHub-Copilot-Chat und wähle **Kermi Chat Agent**. Beschreibe die betroffene Anwendung, das gewünschte Ergebnis und die Kriterien, an denen du es prüfen möchtest.

Für ein Update installierst du die neuere VSIX auf demselben Weg. Die Erweiterungs-ID bleibt `kermi.kermi-vue-copilot`.

## Erweiterung bauen

Du brauchst Python 3 sowie Node.js mit npm. Führe im Projektstamm aus:

```powershell
python vscode-extension/build.py --vsix
```

Der Build liest die Agenten, Skills und Vorlagen aus `.github` und legt die VSIX unter `vscode-extension/dist` ab. Dort bleiben auch ältere lokale Builds verfügbar.

## Projektstruktur

| Pfad | Inhalt |
| --- | --- |
| [`.github/agents`](.github/agents) | Kermi Chat Agent und fünf Spezialisten |
| [`.github/skills`](.github/skills) | Skills für Planung, Umsetzung und Prüfung |
| [`.github/copilot/vorlagen`](.github/copilot/vorlagen) | Vorlagen für Ziele und Ablaufpläne |
| [`vscode-extension`](vscode-extension) | Build-Skript, Manifest und Installationsanleitung |

## Versionierung

Erhöhe für ein Release die Version im [Manifest](vscode-extension/plugin.json) nach Semantic Versioning und ergänze den passenden Eintrag im [Changelog](vscode-extension/CHANGELOG.md). Baue anschließend die VSIX. Weitere Details zum Release-Ablauf und zur Installation als Copilot-Agent-Plugin stehen in der [Paketierungsanleitung](vscode-extension/README.md).
