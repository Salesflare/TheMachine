---
title: Eine Verbindung braucht deine Hilfe
area: troubleshooting
summary: Eine Quelle meldet „Braucht deine Hilfe“ oder liefert nichts mehr. Das kannst du tun.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: c5792be7ad320c1c
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle siehst du ihren Status:

- **Verbindet sich automatisch neu**: eine kurze Unterbrechung. Die Quelle versucht es von selbst erneut.
- **Wartet auf die erste Synchronisierung**: gerade erst verbunden. Warte ein paar Minuten.
- **Liest wieder um** 07:00: X und LinkedIn lesen nur tagsüber. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand angemeldet. Drücke auf **Verbinden**. Innerhalb einer Minute geht es los.
- **Braucht deine Hilfe**: Öffne **Details**. Dort steht, was schiefgelaufen ist und was du tun kannst.
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne darauf die OpenClaw-App.

Eine Quelle, die länger als gewöhnlich nichts liefert, zeigt **Wartet auf eine neue Synchronisierung**. Der Status wird automatisch aufgehoben, sobald eine Synchronisierung durchläuft.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich noch einmal bei Google an“ (oder Microsoft): Mit **Neu verbinden** werden alle Quellen dieses Kontos wiederhergestellt, zum Beispiel Gmail und Calendar.
- „Du musst dich erneut anmelden“: Drücke auf **Neu verbinden** und melde dich an.
- „Ein Programm, das nicht auf diesem Computer ist, wird benötigt“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was du installieren musst, oder es wird ein verschobenes Programm gefunden.
- Microsoft richtet den Zugriff noch ein: Microsoft versucht es automatisch erneut.
- „Verbinde Microsoft To Do erneut“ (oder eine andere Quelle): Drücke auf **Neu verbinden** und melde dich an.
- „Anfrage abgelehnt“, „Konnte nicht lesen“ oder „Verbindung nicht möglich“: Die Quelle versucht es automatisch erneut. Wenn diese Meldung weiterhin erscheint, sende über **Stimmt etwas nicht?** einen Bericht.
- Slack oder Zoom: Drücke auf **Neu verbinden**. Bei einer älteren Verbindung drücke auf **Mit Slack anmelden** oder **Mit Zoom anmelden** und verwende dasselbe Konto.
- Android: Öffne die OpenClaw-App auf dem Handy und erlaube ihr den Zugriff auf Benachrichtigungen.

Auf deinem eigenen Computer prüft `assistant doctor` jede Quelle und erklärt, wie du die jeweiligen Probleme behebst.

Kommst du nicht weiter? Siehe [Support kontaktieren](get-support.md).
