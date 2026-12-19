---
title: Eine Verbindung braucht deine Hilfe
area: troubleshooting
summary: Eine Quelle zeigt **Braucht deine Hilfe** an oder liefert nichts mehr. Das kannst du versuchen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 8ebecc90a678034d
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle steht, wie es um sie steht:

- **Verbindet sich automatisch neu**: eine kurze Unterbrechung. Die Quelle versucht es von selbst erneut.
- **Wartet auf die erste Synchronisierung**: gerade verbunden. Warte ein paar Minuten.
- **Liest wieder um** 07:00: X und LinkedIn lesen nur tagsüber. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand dafür angemeldet. Wähle **Verbinden**. Die Quelle startet innerhalb einer Minute.
- **Braucht deine Hilfe**: Öffne **Details**. Dort steht, was schiefgelaufen ist und was du tun kannst.
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne darauf die OpenClaw-App.

Eine Quelle, die länger als gewöhnlich nichts liefert, zeigt **Wartet auf eine neue Synchronisierung** an. Der Hinweis verschwindet von selbst, sobald eine Synchronisierung klappt.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich wieder bei Google an“ (oder Microsoft): Mit **Neu verbinden** werden alle Quellen dieses Kontos wiederhergestellt, zum Beispiel Gmail und Kalender.
- „Du musst dich wieder anmelden“: Wähle **Neu verbinden** und melde dich an.
- „Benötigt ein Programm, das nicht auf diesem Computer ist“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was du installieren musst, oder es wird ein verschobenes Programm gefunden.
- Microsoft richtet den Zugriff noch ein: Es versucht es von selbst erneut.
- „Microsoft To Do erneut verbinden“ (oder eine andere Quelle): Wähle **Neu verbinden** und melde dich an.
- „Anfrage abgelehnt“, „Konnte nicht lesen“ oder „Konnte keine Verbindung herstellen“: Es wird von selbst erneut versucht. Wenn die Meldung weiterhin erscheint, sende unter **Hilfe** über **Fehler melden** einen Bericht.
- Slack oder Zoom: Wähle **Neu verbinden**. Bei einer älteren Verbindung wähle **Mit Slack anmelden** oder **Mit Zoom anmelden** und verwende dasselbe Konto.
- Android: Öffne die OpenClaw-App auf dem Handy und erlaube den Zugriff auf Benachrichtigungen.

Auf deinem eigenen Computer prüft `assistant doctor` jede Quelle und erklärt, wie du die einzelnen Probleme behebst.

Kommst du trotzdem nicht weiter? Sieh dir [Support kontaktieren](get-support.md) an.
