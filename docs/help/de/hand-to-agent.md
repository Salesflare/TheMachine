---
title: An Claude Code oder Codex übergeben
area: cards
summary: Übergib eine Programmieraufgabe an Claude Code oder Codex. Das Ergebnis erscheint bei der Aufgabe.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 5f67204b01ea6dce
---
## Eine Aufgabe übergeben

1. Öffne bei der Aufgabe **…**, dann **Übergeben…**, und wähle **Codex** oder **Claude Code**. Es werden nur die Tools angezeigt, die du eingerichtet hast.
2. Prüfe die Zusammenfassung und die bereitgestellten Informationen, füge bei Bedarf eine Notiz hinzu und klicke auf **Übergeben**. Unter **Ganzen Auftrag ansehen** findest du den vollständigen Auftrag.

Bei der Aufgabe wird erst der Status **Läuft…** und dann das Ergebnis mit **Was es getan hat** und **Änderungen anzeigen** angezeigt. Mit **Änderungen anfragen** teilst du mit, was geändert werden soll. Über **Übergeben…** unter **…** kannst du von vorn beginnen. Mit **Ausblenden** blendest du das Ergebnis aus. Bei einer festgefahrenen Aufgabe, die du übergibst, wird während der Ausführung **Läuft…** statt **Hängt fest** angezeigt.

Ein Auftrag sendet niemals etwas für dich. Wenn ein Veröffentlichungs- oder Bereitstellungsschritt an dich übergeben wird, führst du ihn über **Ausführen** bei der Aufgabe aus. Eine verfasste Antwort bleibt ein Entwurf, den du selbst sendest.

## In der Codex-App

- **In Codex öffnen** öffnet den Thread des Auftrags in der Codex-App, sobald der Auftrag abgeschlossen ist.
- **Änderungen anfragen** setzt die Unterhaltung in Codex fort, und die Aufgabe folgt ihr.
- Ein Auftrag wird nach 30 Minuten ohne Fortschritt oder nach insgesamt 6 Stunden beendet. Ein Neustart beendet ihn nicht.

## Einrichtung

Öffne unter **Einstellungen** > **Modell** den Bereich **Codex und Claude Code**:

- **Codex**: Hier legst du fest, wo Codex ausgeführt wird. Auf deiner Machine oder deinem Computer musst du hier nichts weiter einrichten. Mit **Ändern** öffnest du die Einrichtungsseite.
- **Codex Cloud**: Gib die Umgebungs-ID aus Codex und optional einen **Branch** an, von dem aus gestartet werden soll.
- **Claude Code**: Der Link zu einer Claude-Code-Sitzung.

Claude sendet das Ergebnis über den The Machine Connector zurück. Füge ihn einmalig in claude.ai unter Settings, Connectors, Add custom connector hinzu. Verwende dafür die Adresse, die unter der Sitzung angezeigt wird.

## Wo Codex ausgeführt wird

Wähle die Option auf einer gehosteten Machine auf der Einrichtungsseite unter **Jederzeit mehr hinzufügen** > **Codex** aus:

- **Auf deiner Machine** (Standard): Klicke auf **Codex verbinden** und gib den Code ein, der bei OpenAI angezeigt wird. Codex nutzt denselben ChatGPT-Tarif wie dein Modell, und die Aufträge werden auf deiner Machine ausgeführt. Ein Terminal ist nicht nötig. Wenn du mit demselben ChatGPT-Konto angemeldet bist, kann deine Machine außerdem sehen, wann deine Nutzungslimits zurückgesetzt werden, und sie nutzen.
- Unter **Andere Möglichkeiten** > **Auf meinem Computer** wird der Auftrag auf deinem Computer ausgeführt, auf dem du bei Codex angemeldet bist. Die Verbindung ist verschlüsselt und gilt nur für diesen Computer. Installiere The Machine dort, verknüpfe sie auf deiner Kontoseite, führe `codex login` aus und lass The Machine laufen. Das Ergebnis erscheint bei der Aufgabe. Wenn der Computer ausgeschaltet ist, warten die Aufträge.
- Unter **Andere Möglichkeiten** > **Codex Cloud** wird der Auftrag in der Cloud von OpenAI ausgeführt. Klicke auf **Codex verbinden**. Codex nutzt denselben ChatGPT-Tarif wie dein Modell, und OpenAI fragt nach einem weiteren Code für Codex. Gib anschließend die Codex-Cloud-Umgebung in den Einstellungen ein.

Du kannst dich auch über dein Dashboard anmelden: **Verbindungen** > **Code** > **Codex** > **Code holen**. Eine selbst gehostete Machine meldet sich selbst auf demselben Weg an.

Auf einer gehosteten Machine wird **Codex und Claude Code** in den Einstellungen angezeigt, sobald GitHub oder Codex verbunden ist. Für Entwicklerinnen und Entwickler: der [Leitfaden für Agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
