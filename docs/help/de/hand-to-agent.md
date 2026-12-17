---
title: An Claude Code oder Codex übergeben
area: cards
summary: Übergib eine Programmieraufgabe an Claude Code oder Codex. Das Ergebnis erscheint in der Aufgabe.
covers: hand-to-agent
code: agent_jobs.py, agent_remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 578238fcc780c161
---
## Eine Aufgabe übergeben

1. Öffne in der Aufgabe **…**, dann **Übergeben…**, und wähle **Codex** oder **Claude Code** aus. Es werden nur die Tools angezeigt, die du eingerichtet hast.
2. Sieh dir die Zusammenfassung und den Zugriff an, den das Tool erhält. Wenn du möchtest, füge eine Notiz hinzu und klicke auf **Übergeben**. Unter **Ganzen Auftrag ansehen** findest du die vollständige Beschreibung.

Die Aufgabe zeigt zuerst an, dass sie bearbeitet wird, und anschließend das Ergebnis mit **Was es getan hat** und **Änderungen anzeigen**. Mit **Änderungen anfragen** kannst du mitteilen, was geändert werden soll. Über **Übergeben…** unter **…** startest du den Vorgang neu. Mit **Ausblenden** blendest du das Ergebnis aus. Bei einer festgefahrenen Aufgabe wird während der Ausführung **Läuft…** statt **Hängt fest** angezeigt.

Ein Auftrag sendet nie etwas für dich. Wenn ein Veröffentlichungs- oder Bereitstellungsschritt für dich übrig bleibt, führt **Ausführen** in der Aufgabe diesen Schritt aus. Eine verfasste Antwort bleibt ein Entwurf, den du selbst sendest.

## In der Codex-App

- **In Codex öffnen** öffnet den Thread des Auftrags in der Codex-App, sobald der Auftrag abgeschlossen ist.
- **Änderungen anfragen** setzt dieselbe Codex-Unterhaltung fort, und die Aufgabe folgt ihr.
- Wenn der Agent einen Entwurf neu schreibt, kann er auch eine Beschreibung aktualisieren, die nicht mehr dazu passt. Du liest und sendest den Entwurf weiterhin selbst.
- Ein Auftrag wird nach 30 Minuten ohne Fortschritt oder nach insgesamt 6 Stunden beendet. Ein Neustart beendet ihn nicht.

## Einrichten

Unter **Einstellungen** bei **Modell**, im Bereich **Codex und Claude Code**:

- **Codex**: Hier legst du fest, wo der Auftrag ausgeführt wird. Auf deiner Machine oder deinem Computer musst du hier nichts weiter einrichten. Mit **Ändern** öffnest du deine Einrichtungsseite.
- **Codex Cloud**: die Umgebungs-ID aus Codex und optional ein **Branch**, von dem aus gestartet werden soll.
- **Claude Code**: der Link zu einer Claude-Code-Sitzung.

Claude sendet das Ergebnis über den The Machine-Connector zurück. Füge ihn einmal in claude.ai unter Einstellungen, Connectors, Add custom connector hinzu. Verwende dafür die Adresse, die unter der Sitzung angezeigt wird.

## Wo Codex ausgeführt wird

Wähle die Option auf einer gehosteten Machine auf deiner Einrichtungsseite unter **Jederzeit weitere hinzufügen**, **Codex** aus:

- **Auf deiner Machine** (Standard): Klicke auf **Codex verbinden** und gib den Code ein, der bei OpenAI angezeigt wird. Dafür wird derselbe ChatGPT-Tarif wie für dein Modell verwendet, und die Aufträge werden auf deiner Machine ausgeführt. Ein Terminal ist nicht nötig. Wenn du mit demselben ChatGPT-Konto angemeldet bist, kann deine Machine außerdem sehen und nutzen, wann dein Nutzungslimit zurückgesetzt wird.
- **Weitere Möglichkeiten**, **Auf meinem Computer**: Der Auftrag wird auf deinem eigenen Computer mit dem dort angemeldeten Codex ausgeführt. Die Verbindung ist verschlüsselt und gilt nur für diesen Computer. Installiere The Machine dort, verknüpfe es auf deiner Kontoseite, führe `codex login` aus und lass The Machine laufen. Das Ergebnis erscheint in der Aufgabe. Wenn der Computer ausgeschaltet ist, warten die Aufträge.
- **Weitere Möglichkeiten**, **Codex Cloud**: Der Auftrag wird in der Cloud von OpenAI ausgeführt. Klicke auf **Codex verbinden**. Dafür wird derselbe ChatGPT-Tarif wie für dein Modell verwendet. OpenAI fragt dann nach einem weiteren Code für Codex. Gib anschließend die Codex-Cloud-Umgebung in den Einstellungen ein.

Oder melde dich über dein Dashboard an: **Verbindungen**, **Code**, **Codex**, **Code holen**. Eine selbst gehostete Machine führt diese Anmeldung selbst durch.

Auf einer gehosteten Machine wird **Codex und Claude Code** in den Einstellungen angezeigt, sobald GitHub oder Codex verbunden ist. Für Entwickler: der [Leitfaden für Agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
