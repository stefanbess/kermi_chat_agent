# Kermi-Entwicklung mit GitHub Copilot in VS Code

Öffne `PortalUIV3` als Ordner in VS Code und wähle im Chat GitHub Copilot. Die gemeinsamen Agenten, Skills und Anweisungen liegen in den Standardpfaden unter [`.github`](..). In **Chat: Open Customizations** kannst du prüfen, ob Copilot sie erkennt.

Wähle **Kermi Orchestrator** in der Agentenauswahl. Gib Anwendung und gewünschtes Ergebnis direkt im Chat an. Beispiel:

> Ergänze in `DealerSearch` einen verständlichen Leerzustand. Berücksichtige die vorhandenen UI-Muster und führe die passenden lokalen Prüfungen aus.

Der Orchestrator klärt das Ziel, plant, delegiert bei Bedarf, integriert die Änderungen und prüft das Ergebnis. Für einen reinen Planungsauftrag beginne mit „Plane …“. Für ein reines Review beginne mit „Prüfe den Diff …“. Bleibe für Rückfragen und Folgeaufträge im selben Chat.

Der Agent erstellt bei der Planung einen Ablaufplan und aktualisiert ihn während der Entwicklung. Fehlt im betroffenen Projekt eine eigene `AGENTS.md`, legt er sie zu Beginn der Umsetzung im Projektverzeichnis an.

Der Goal-Skill führt Ziel, Kriterien, offene Punkte und Prüfnachweise im Chat. Mit [GOAL.md](vorlagen/GOAL.md) und [PLAN.md](vorlagen/PLAN.md) kannst du den Arbeitsstand über Chats hinweg dokumentieren. Bitte Copilot ausdrücklich darum, wenn er eine ausgefüllte Datei speichern soll. Die Rollen und Skills übertragen den Arbeitsablauf auf Copilot. Welche Werkzeuge verfügbar sind, hängt von VS Code und der Copilot-Konfiguration ab.

Die Paketdateien unter `.github` lassen sich in ein anderes Vue-Repository übernehmen. Prüfe dort bestehende Copilot-Anweisungen und führe sie bei Bedarf zusammen. Die Projektregeln der jeweiligen Anwendung gelten weiterhin.

## Modelle und Subagenten

| Rolle | Bevorzugtes Modell | Aufgabe |
| --- | --- | --- |
| Kermi Planung | Claude Opus 5.5 | Architektur, Abhängigkeiten und Akzeptanzkriterien klären |
| Kermi Orchestrator | GPT-6.2 Sol | Änderungen koordinieren, umsetzen und integrieren |
| Kermi Review | GPT-6.2 Astra | Änderungen unabhängig auf Regressionen prüfen |
| Kermi UI | Claude Sonnet 5.5 | Abgegrenzte Komponenten- und Designänderungen |
| Kermi API und Zustand | GPT-6.2 Sol | Datenflüsse, Zustandslogik und API-Verträge |
| Kermi Qualitätssicherung | GPT-6.2 Sol | Bestehende Tests pflegen und lokale Prüfungen ausführen |

Die Agentendateien enthalten Modell-IDs in bevorzugter Reihenfolge. Die tatsächlich verfügbaren Modelle hängen vom Copilot-Tarif und den Organisationsrichtlinien ab. Copilot verwendet bei der direkten Agentenauswahl das erste verfügbare Modell aus der Liste. Bei Delegation kann das Werkzeug je nach Sitzung ein anderes verfügbares Modell verlangen. [Copilot-Modellübersicht](https://docs.github.com/en/copilot/reference/ai-models/supported-models) · [VS-Code-Subagenten](https://code.visualstudio.com/docs/agents/run/subagents)

Alle fünf Spezialisten bleiben in der Agentenauswahl ausgeblendet. Ihr Fortschritt und ihre Ergebnisse sind über die Subagentenanzeige im Orchestrator-Chat einsehbar. VS-Code-Freigaben bleiben wirksam. [Subagenten-Aktivität in VS Code](https://code.visualstudio.com/docs/agents/run/subagents)
