---
title: Eine Verbindung braucht Hilfe
area: troubleshooting
summary: Eine Quelle zeigt „Braucht deine Hilfe“ an oder liefert keine neuen Daten mehr. Das kannst du tun.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: beb27938b59d4bf1
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle siehst du den Status:

- **Verbindet sich automatisch neu**: eine kurze Unterbrechung. Die Verbindung wird automatisch wiederhergestellt.
- **Wartet auf die erste Synchronisierung**: gerade erst verbunden. Warte ein paar Minuten.
- **Liest wieder um** 07:00: X und LinkedIn lesen nur tagsüber. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand angemeldet. Klick auf **Verbinden**. Innerhalb einer Minute beginnt die Synchronisierung.
- **Braucht deine Hilfe**: Öffne **Details**. Dort erfährst du, was schiefgelaufen ist und was du tun kannst.
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne die OpenClaw-App darauf.

Eine Quelle, die länger als gewöhnlich keine Daten liefert, zeigt **Wartet auf eine neue Synchronisierung** an. Der Status wird automatisch aufgehoben, sobald eine Synchronisierung erfolgreich ist.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich noch einmal bei Google an“ (oder Microsoft): Mit **Neu verbinden** stellst du alle Quellen dieses Kontos wieder her, zum Beispiel Gmail und Kalender.
- „Du musst dich noch einmal anmelden“: Klick auf **Neu verbinden** und melde dich an.
- „Benötigt ein Programm, das nicht auf diesem Computer installiert ist“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was installiert werden muss, oder es wird ein verschobenes Programm gefunden.
- Microsoft richtet den Zugriff noch ein: Es wird automatisch erneut versucht.
- „Microsoft To Do erneut verbinden“ (oder eine andere Quelle): Klick auf **Neu verbinden** und melde dich an.
- „Anfrage abgelehnt“, „Konnte nicht lesen“ oder „Konnte keine Verbindung herstellen“: Es wird automatisch erneut versucht. Wenn die Meldung weiterhin erscheint, sende über **Stimmt etwas nicht?** einen Bericht.
- Slack: Klick auf **Neu verbinden**. Verbindung mit einem Maton-Schlüssel? Überprüfe den Schlüssel und die Slack-Verbindung in Maton.
- Android: Öffne die OpenClaw-App auf dem Handy und erlaube den Zugriff auf Benachrichtigungen.

Auf deinem eigenen Computer prüft `assistant doctor` jede Quelle und erklärt, wie du die einzelnen Probleme behebst.

Kommst du nicht weiter? Unter [Support kontaktieren](get-support.md) findest du Hilfe.
