# Kermi Vue für GitHub Copilot

Das Agent-Plugin enthält den **Kermi Chat Agent**, fünf Spezialisten, sieben Skills für Vue- und TypeScript-Entwicklung sowie die Vorlagen `GOAL.md` und `PLAN.md`.

## Als VS-Code-Erweiterung installieren

1. Öffne in VS Code **Erweiterungen** mit `Strg+Umschalt+X`.
2. Wähle im Menü **…** den Eintrag **Aus VSIX installieren…** und öffne `kermi-vue-copilot-<Version>.vsix`.
3. Starte einen neuen Copilot-Chat und wähle **Kermi Chat Agent**. Die Erweiterung setzt VS Code ab Version 1.148 voraus.

Für ein Update installierst du die neuere VSIX-Datei. Die Erweiterungs-ID `kermi.kermi-vue-copilot` bleibt dabei gleich. Wenn du zuvor das Agent-Plugin installiert hast, deaktiviere es, damit Agenten und Skills nur einmal bereitgestellt werden.

## Als Agent-Plugin installieren

1. Entpacke `kermi-vue-copilot-<Version>.zip`. Bei einem lokalen Build kannst du direkt den gleichnamigen Ordner in `dist` verwenden.
2. Öffne die Befehlspalette und führe **Chat: Install Plugin from Source** aus. Wähle den entpackten Ordner, in dem `plugin.json` liegt.
3. Aktiviere das Plugin für GitHub Copilot, starte einen neuen Copilot-Chat und wähle **Kermi Chat Agent**. Prüfe in **Chat: Open Customizations** unter **Plugins**, ob das Paket aktiv ist. Die verfügbaren Werkzeuge und Modelle hängen von deiner Copilot-Konfiguration ab.

Reagiert VS Code nicht auf den Plugin-Befehl, prüfe die Einstellung `chat.plugins.enabled` und verwende eine aktuelle VS-Code-Version mit GitHub Copilot.

Im Quellrepository lädt Copilot die Agenten und Skills bereits aus `.github`. Prüfe die Plugin-Installation in einem anderen Vue-Workspace, damit du die paketierten Einträge eindeutig erkennst. Die mitgelieferte `copilot-instructions.md` liegt als Referenz im Paket. Für automatisch geladene Repository-Anweisungen führe die gewünschten Regeln mit der `.github/copilot-instructions.md` des Zielprojekts zusammen.

## Bauen und versionieren

Voraussetzung für den Build ist Python 3. Führe im Stammordner des Quellrepositorys aus:

```powershell
python .github/copilot/plugin/build.py
```

Der Build übernimmt die aktuellen Agenten, vollständigen Skill-Ordner und Vorlagen aus `.github`. Unter `.github/copilot/plugin/dist` entstehen der installierbare Ordner und eine gleichnamige ZIP-Datei zur Weitergabe.

Mit Node.js und npm kannst du aus denselben Quellen eine VS-Code-Erweiterung bauen. Die VSIX-Datei landet ebenfalls in `dist`.

```powershell
python .github/copilot/plugin/build.py --vsix
```

1. Pflege Agenten, Skills und Vorlagen in den Quelldateien.
2. Setze die Version in `plugin.json` nach Semantic Versioning. Erhöhe **PATCH** für Korrekturen, **MINOR** für kompatible Ergänzungen oder **MAJOR** für Änderungen, die bestehende Arbeitsabläufe oder Aufrufe brechen.
3. Ergänze in `CHANGELOG.md` eine Überschrift wie `## 1.0.1` mit den Änderungen und führe den Build aus. Jede Version erhält einen eigenen Ordner und ein eigenes Archiv.
4. Committe die Quellen und die Versionsänderung. Du kannst den Commit mit einem Git-Tag wie `kermi-vue-copilot-v1.0.1` markieren und die VSIX- oder ZIP-Datei dem Release anhängen.

Bei Installation aus einem lokalen Ordner installierst du für ein Update den neuen Versionsordner. Deaktiviere oder entferne den bisherigen Eintrag unter **Plugins**, falls VS Code beide Quellen separat aufführt. Für ein Rollback nutze das archivierte ZIP der gewünschten Version.

[VS-Code-Dokumentation zu Agent-Plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins)
