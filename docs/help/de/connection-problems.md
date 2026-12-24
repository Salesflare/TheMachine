---
title: Eine Verbindung braucht Hilfe
area: troubleshooting
summary: Eine Quelle zeigt **Braucht deine Hilfe** oder liefert nichts mehr. Das kannst du tun.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 19541a85c00787a2
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle siehst du ihren Status:

- **Verbindet sich automatisch neu**: eine kurze Unterbrechung. Die Verbindung wird automatisch wiederhergestellt.
- **Wartet auf die erste Synchronisierung**: gerade erst verbunden. Warte ein paar Minuten.
- **Liest wieder ab** 07:00: X und LinkedIn lesen nur tagsüber. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand dafür angemeldet. Tippe auf **Verbinden**. Die Verbindung wird innerhalb einer Minute hergestellt.
- **Braucht deine Hilfe**: Öffne **Details**. Dort steht, was schiefgelaufen ist und was du tun kannst.
- **Von deiner Organisation blockiert**: Die Microsoft-Regeln deines Unternehmens halten The Machine fern. Frag deine Admins. Weitere Informationen findest du unter [Wenn deine Organisation den Zugriff blockiert](microsoft.md#if-your-organization-blocks-it).
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne darauf die The Machine-App oder, falls du die Verbindung darüber eingerichtet hast, die OpenClaw-App.

Eine Quelle, die länger als üblich nichts liefert, zeigt **Wartet auf eine neue Synchronisierung**. Der Status wird automatisch aufgehoben, sobald eine Synchronisierung erfolgreich ist.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich wieder bei Google an“ (oder Microsoft): Einmal auf **Neu verbinden** tippen, um alle Quellen dieses Kontos wiederherzustellen, zum Beispiel Gmail und Kalender.
- „Du musst dich erneut anmelden“: Tippe auf **Neu verbinden** und melde dich an.
- „Benötigt ein Programm, das auf diesem Computer nicht installiert ist“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was du installieren musst, oder es wird ein Programm gefunden, das verschoben wurde.
- Microsoft richtet den Zugriff noch ein: Es wird automatisch erneut versucht.
- „Microsoft To Do erneut verbinden“ (oder eine andere Quelle): Tippe auf **Neu verbinden** und melde dich an.
- „Anfrage abgelehnt“, „Konnte nicht lesen“ oder „Verbindung fehlgeschlagen“: Es wird automatisch erneut versucht. Wenn die Meldung weiterhin erscheint, sende über **Hilfe** > **Fehler melden** einen Bericht.
- Slack oder Zoom: Tippe auf **Neu verbinden**. Bei einer älteren Verbindung tippe auf **Mit Slack anmelden** oder **Mit Zoom anmelden** und verwende dasselbe Konto.
- Android: Öffne die The Machine-App auf deinem Handy und erlaube den Zugriff auf Benachrichtigungen. Wenn du die Verbindung über die OpenClaw-App eingerichtet hast, erlaube den Zugriff dort.

Auf deinem eigenen Computer prüft `assistant doctor` alle Quellen und erklärt, wie du jedes Problem behebst.

Kommst du nicht weiter? Siehe [Support kontaktieren](get-support.md).
