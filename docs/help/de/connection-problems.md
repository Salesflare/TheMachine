---
title: Eine Verbindung braucht Hilfe
area: troubleshooting
summary: Bei einer Quelle steht **Braucht deine Hilfe** oder sie liefert nichts mehr. Das kannst du versuchen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: af9a2cc691f572ce
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle wird ihr Status angezeigt:

- **Verbindet sich automatisch neu**: eine kurze Unterbrechung. Die Quelle versucht es selbst erneut.
- **Wartet auf die erste Synchronisierung**: gerade verbunden. Warte ein paar Minuten.
- **Nächster Abruf um** 07:00: X und LinkedIn rufen Daten nur tagsüber ab. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand angemeldet. Tippe auf **Verbinden**. Innerhalb einer Minute geht es los.
- **Braucht deine Hilfe**: Öffne **Details**. Dort steht, was schiefgelaufen ist und was du tun kannst.
- **Von deiner Organisation blockiert**: Die Microsoft-Regeln deines Unternehmens verhindern, dass The Machine zugreift. Frag deine Admins. Siehe [Wenn deine Organisation den Zugriff blockiert](microsoft.md#if-your-organization-blocks-it).
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne darauf die App von The Machine oder die OpenClaw App, wenn du die Verbindung auf diesem Weg eingerichtet hast.

Eine Quelle, die länger als üblich nichts liefert, zeigt **Wartet auf eine neue Synchronisierung**. Die Meldung verschwindet von selbst, sobald eine Synchronisierung durchgeht.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich wieder bei Google an“ (oder Microsoft): Einmal auf **Neu verbinden** tippen, um alle Quellen dieses Kontos wiederherzustellen, etwa Gmail und Kalender.
- „Du musst dich erneut anmelden“: Tippe auf **Neu verbinden** und melde dich an.
- „Ein Programm, das auf diesem Computer nicht installiert ist, wird benötigt“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was installiert werden muss, oder es wird ein verschobenes Programm gefunden.
- Microsoft richtet den Zugriff noch ein: Es wird automatisch erneut versucht.
- „Microsoft To Do erneut verbinden“ (oder eine andere Quelle): Tippe auf **Neu verbinden** und melde dich an.
- „Anfrage abgelehnt“, „Lesen nicht möglich“ oder „Verbindung nicht möglich“: Die Quelle versucht es selbst erneut. Wenn diese Meldung weiterhin erscheint, sende über **Hilfe** und **Fehler melden** einen Bericht.
- Slack oder Zoom: Tippe auf **Neu verbinden**. Bei einer älteren Verbindung tippe auf **Mit Slack anmelden** oder **Mit Zoom anmelden** und verwende dasselbe Konto.
- Android: Öffne die OpenClaw App auf dem Handy und erlaube der App den Zugriff auf Benachrichtigungen.

Auf deinem eigenen Computer prüft `assistant doctor` jede Quelle und erklärt, wie du jedes Problem behebst.

Kommst du nicht weiter? Siehe [Support kontaktieren](get-support.md).
