---
title: Aufgabe an Claude Code oder Codex übergeben
area: cards
summary: Übergib eine Programmieraufgabe an Claude Code oder Codex. Das Ergebnis erscheint bei der Aufgabe.
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## Aufgabe übergeben

1. Öffne bei der Aufgabe **…**, dann **Übergeben…**, und wähle **Codex** oder **Claude Code**. Es werden nur die Tools angezeigt, die du eingerichtet hast.
2. Prüfe die Zusammenfassung und die Informationen, die das Tool erhält. Wenn du möchtest, füge eine Notiz hinzu und klicke auf **Übergeben**. Unter **Ganzen Auftrag ansehen** findest du den vollständigen Auftrag.

Bei der Aufgabe wird angezeigt, dass sie läuft. Anschließend erscheint das Ergebnis mit **Was es getan hat** und **Änderungen anzeigen**. Über **Änderungen anfragen** kannst du dem Tool mitteilen, was es ändern soll. Mit **Übergeben…** unter **…** startest du den Auftrag neu. **Ausblenden** blendet das Ergebnis aus. Bei einer hängenden Aufgabe wird während der Ausführung **Läuft…** statt **Hängt fest** angezeigt.

Ein Auftrag sendet nie etwas für dich. Wenn ein Schritt zum Veröffentlichen oder Bereitstellen ansteht, führst du ihn mit **Ausführen** bei der Aufgabe aus. Eine verfasste Antwort bleibt ein Entwurf, den du selbst sendest.

## In der Codex-App

- **In Codex öffnen** öffnet nach Abschluss des Auftrags den zugehörigen Thread in der Codex-App.
- **Änderungen anfragen** wird in derselben Codex-Unterhaltung fortgesetzt, und die Aufgabe folgt dieser Unterhaltung.
- Wenn der Agent einen Entwurf neu schreibt, kann er auch eine Beschreibung aktualisieren, die nicht mehr dazu passt. Du liest und sendest den Entwurf weiterhin selbst.
- Ein Auftrag wird nach 30 Minuten ohne Fortschritt oder nach insgesamt 6 Stunden beendet. Ein Neustart beendet ihn nicht.

## Einrichten

Unter **Einstellungen** bei **Modell**, im Abschnitt **Codex und Claude Code**:

- **Codex**: Hier legst du fest, wo der Auftrag ausgeführt wird. Auf deiner Machine oder deinem Computer musst du hier nichts weiter einrichten. Über **Ändern** öffnest du deine Einrichtungsseite.
- **Codex Cloud**: Gib die Umgebungs-ID aus Codex ein und optional einen **Branch**, von dem aus gestartet werden soll.
- **Claude Code**: Füge den Link zu einer Claude Code-Sitzung ein.

Claude sendet das Ergebnis über den The Machine-Connector zurück. Füge ihn einmalig in claude.ai unter Settings, Connectors und Add custom connector hinzu. Verwende dafür die Adresse, die unter der Sitzung angezeigt wird.

## Wo Codex ausgeführt wird

Wähle bei einer gehosteten Machine auf deiner Einrichtungsseite unter **Add more any time** die Option **Codex**:

- **Auf deiner Machine** (Standard): Klicke auf **Codex verbinden** und gib den Code ein, der dir bei OpenAI angezeigt wird. Codex nutzt denselben ChatGPT-Tarif wie dein Modell, und die Aufträge werden auf deiner Machine ausgeführt. Du brauchst kein Terminal. Wenn du mit demselben ChatGPT-Konto angemeldet bist, kann deine Machine außerdem sehen, wann dein Nutzungslimit zurückgesetzt wird, und die zurückgesetzten Nutzungslimits verwenden.
- **Weitere Möglichkeiten**, **Auf meinem Computer**: Der Auftrag wird auf deinem Computer ausgeführt, auf dem du bei Codex angemeldet bist. Die Verbindung ist verschlüsselt und nur für diesen Computer bestimmt. Installiere The Machine dort, kopple es über deine Kontoseite, führe `codex login` aus und lass The Machine laufen. Das Ergebnis erscheint bei der Aufgabe. Wenn der Computer ausgeschaltet ist, warten die Aufträge.
- **Weitere Möglichkeiten**, **Codex Cloud**: Der Auftrag wird in der Cloud von OpenAI ausgeführt. Klicke auf **Codex verbinden**. Codex nutzt denselben ChatGPT-Tarif wie dein Modell. OpenAI fragt dann nach einem zusätzlichen Code für Codex. Gib anschließend in den Einstellungen die Codex-Cloud-Umgebung ein.

Du kannst dich auch über dein Dashboard anmelden: **Verbindungen**, **Code**, **Codex** und dann **Code kopieren und OpenAI öffnen**. Eine selbst gehostete Machine führt diese Anmeldung selbst durch.

Bei einer gehosteten Machine wird **Codex und Claude Code** in den Einstellungen angezeigt, sobald GitHub oder Codex verbunden ist. Für Entwickler: der [Leitfaden für Agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
