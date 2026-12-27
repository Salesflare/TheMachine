---
title: An Claude Code oder Codex übergeben
area: cards
summary: Übergib eine Programmieraufgabe an Claude Code oder Codex. Das Ergebnis erscheint bei der Aufgabe.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## Aufgabe übergeben

1. Öffne bei der Aufgabe **…**, dann **Übergeben…**, und wähle **Codex** oder **Claude Code**. Es werden nur die Tools angezeigt, die du eingerichtet hast.
2. Prüfe die Zusammenfassung und die Informationen, die das Tool erhält. Füge bei Bedarf eine Notiz hinzu und wähle **Übergeben**. Unter **Ganzen Auftrag ansehen** findest du das vollständige Briefing.

Bei der Aufgabe wird angezeigt, dass sie läuft. Anschließend erscheint das Ergebnis mit **Was es getan hat** und **Änderungen anzeigen**. Über **Änderungen anfragen** kannst du angeben, was geändert werden soll. Mit **Übergeben…** unter **…** startest du den Auftrag neu. **Ausblenden** blendet das Ergebnis aus. Wenn du eine festgefahrene Aufgabe übergibst, wird während der Ausführung des Auftrags **Läuft…** statt **Hängt fest** angezeigt.

Ein Auftrag versendet niemals etwas für dich. Wenn er bei einem Veröffentlichungsschritt oder einer Bereitstellung auf dich wartet, führt **Ausführen** bei der Aufgabe diesen Schritt aus. Eine von ihm verfasste Antwort bleibt ein Entwurf, den du selbst sendest.

## In der Codex-App

- **In Codex öffnen** öffnet nach Abschluss des Auftrags den zugehörigen Thread in der Codex-App.
- **Änderungen anfragen** setzt die Arbeit in derselben Codex-Unterhaltung fort, und die Aufgabe wird entsprechend aktualisiert.
- Wenn der Agent einen Entwurf neu schreibt, kann er auch eine Beschreibung aktualisieren, die nicht mehr dazu passt. Den Entwurf liest und sendest du weiterhin selbst.
- Ein Auftrag wird nach 30 Minuten ohne Fortschritt oder nach insgesamt 6 Stunden beendet. Ein Neustart beendet ihn nicht.

## Einrichten

Gehe in **Einstellungen** unter **Modell** zu **Codex und Claude Code**:

- **Codex**: Hier legst du fest, wo es ausgeführt wird. Auf deiner Machine oder deinem Computer musst du hier nichts weiter einrichten. Über **Ändern** öffnest du deine Einrichtungsseite.
- **Codex Cloud**: Gib die Umgebungs-ID aus Codex und optional einen **Branch** an, von dem aus gestartet werden soll.
- **Claude Code**: Der Link zu einer Claude Code-Sitzung.

Claude sendet das Ergebnis über den The Machine-Connector zurück. Füge ihn einmalig auf claude.ai unter Settings, Connectors, Add custom connector mit der Adresse hinzu, die unter der Sitzung angezeigt wird.

## Wo Codex ausgeführt wird

Wähle bei einer gehosteten Machine auf deiner Einrichtungsseite unter **Jederzeit mehr hinzufügen** die Option **Codex**:

- **Auf deiner Machine** (Standard): Wähle **Codex verbinden** und gib den Code ein, der bei OpenAI angezeigt wird. Codex nutzt denselben ChatGPT-Tarif wie dein Modell, und die Aufträge werden auf deiner Machine ausgeführt. Ein Terminal ist nicht nötig. Wenn du mit demselben ChatGPT-Konto angemeldet bist, kann deine Machine außerdem sehen, wann dein Nutzungslimit zurückgesetzt wird, und das nutzen.
- **Weitere Möglichkeiten**, **Auf meinem Computer**: Der Auftrag wird auf deinem eigenen Computer ausgeführt, auf dem du bei Codex angemeldet bist. Die Verbindung ist verschlüsselt und gilt nur für diesen Computer. Installiere The Machine dort, kopple sie auf deiner Account-Seite, führe `codex login` aus und lass The Machine laufen. Das Ergebnis erscheint bei der Aufgabe. Ist der Computer ausgeschaltet, warten die Aufträge.
- **Weitere Möglichkeiten**, **Codex Cloud**: Der Auftrag wird in der OpenAI-Cloud ausgeführt. Wähle **Codex verbinden**. Codex nutzt denselben ChatGPT-Tarif wie dein Modell. OpenAI fragt dann nach einem weiteren Code für Codex. Gib anschließend in den Einstellungen die Codex-Cloud-Umgebung ein.

Oder melde dich über dein Dashboard an: **Verbindungen**, **Code**, **Codex** und dann **Code kopieren und OpenAI öffnen**. Eine selbst gehostete Machine führt diese Anmeldung selbst durch.

Bei einer gehosteten Machine wird **Codex und Claude Code** in den Einstellungen angezeigt, sobald GitHub oder Codex verbunden ist. Für Entwickler: die [Anleitung für Agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
