# Kermi Vue-Entwicklung

- Ermittle zuerst die betroffene Anwendung. Lies das Manifest, die vorhandene Implementierung und eine bestehende `AGENTS.md` im Projektverzeichnis, bevor du Änderungen planst. Verwende die vorhandene Architektur, Werkzeuge und Skripte.
- Jedes bearbeitete Projekt braucht eine eigene `AGENTS.md` im Projektverzeichnis. Plane bei fehlender Datei ihre Anlage als ersten Umsetzungsschritt ein und lege sie bei der Umsetzung an. Leite die projektspezifischen Regeln und Prüfkommandos aus dem Bestand ab. Beachte vorhandene `AGENTS.md`.
- Verwende in Vue und TypeScript niemals `any` als Typ. Grenze unbekannte Daten mit `unknown` und Typprüfungen ein.
- Kläre nur Entscheidungen, die Verhalten, Umfang oder Schnittstellen wesentlich ändern. Triff reversible Detailentscheidungen anhand des Bestands und nenne relevante Annahmen.
- Erstelle bei der Planung einen Ablaufplan mit geordneten Arbeitsschritten, Abhängigkeiten und Prüfungen. Führe ihn während der Entwicklung fort und aktualisiere erledigte Schritte, neue Erkenntnisse und Blocker. Wenn Umsetzung angefragt ist, arbeite bis zum vereinbarten Ergebnis, prüfe es und behebe im Auftrag liegende Fehler oder konkrete Prüfblocker, soweit möglich.
- Melde bei längeren Aufgaben Annahmen, wichtige Befunde und Blocker. Nenne im Abschluss Ergebnis, tatsächlich durchgeführte Prüfungen und offene Punkte. Beachte bei jeder Änderung die Testregeln der betroffenen Anwendung.
- Verwende für durchgängige Entwicklungsaufträge den Kermi Orchestrator. Er bindet die passenden Kermi-Skills und Subagenten ein. Die [Kurzanleitung](copilot/README.md) beschreibt den gemeinsamen Ablauf.
