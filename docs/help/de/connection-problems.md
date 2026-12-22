---
title: Eine Verbindung braucht deine Hilfe
area: troubleshooting
summary: Eine Quelle zeigt **Braucht deine Hilfe** an oder liefert nichts mehr. Das kannst du versuchen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: cab0fbfc3fefde71
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle siehst du, wie es läuft:

- **Verbindet sich automatisch neu**: eine kurze Störung. Die Quelle versucht es von selbst noch einmal.
- **Wartet auf die erste Synchronisierung**: gerade verbunden. Warte ein paar Minuten.
- **Liest wieder um** 07:00: X und LinkedIn lesen nur tagsüber. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand dafür angemeldet. Wähle **Verbinden**. Innerhalb einer Minute geht es los.
- **Braucht deine Hilfe**: Öffne **Details**. Dort steht, was schiefgelaufen ist und was du tun kannst.
- **Von deiner Organisation blockiert**: Die Microsoft-Regeln deines Unternehmens halten The Machine draußen. Frag deine Admins. Siehe [Wenn deine Organisation den Zugriff blockiert](microsoft.md#if-your-organization-blocks-it).
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne die OpenClaw-App auf deinem Handy.

Wenn eine Quelle länger als gewöhnlich nichts liefert, zeigt sie **Wartet auf eine neue Synchronisierung** an. Der Hinweis verschwindet von selbst, sobald eine Synchronisierung durchläuft.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich wieder bei Google an“ (oder Microsoft): Einmal „**Neu verbinden**“ stellt alle Quellen dieses Kontos wieder her, zum Beispiel Gmail und Calendar.
- „Du musst dich erneut anmelden“: Wähle „**Neu verbinden**“ und melde dich an.
- „Ein Programm, das auf diesem Computer fehlt, wird benötigt“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was du installieren musst, oder es wird ein verschobenes Programm gefunden.
- Microsoft richtet den Zugriff noch ein: Es wird automatisch erneut versucht.
- „Microsoft To Do erneut verbinden“ (oder eine andere Quelle): Wähle „**Neu verbinden**“ und melde dich an.
- „Anfrage abgelehnt“, „Konnte nicht lesen“ oder „Verbindung fehlgeschlagen“: Es wird automatisch erneut versucht. Wenn die Meldung weiterhin erscheint, sende über „**Hilfe**“ und „**Fehler melden**“ einen Bericht.
- Slack oder Zoom: Wähle „**Neu verbinden**“. Bei einer älteren Verbindung wähle „**Mit Slack anmelden**“ oder „**Mit Zoom anmelden**“ und verwende dasselbe Konto.
- Android: Öffne die OpenClaw-App auf deinem Handy und erlaube ihr den Zugriff auf Benachrichtigungen.

Auf deinem eigenen Computer prüft `assistant doctor` alle Quellen und erklärt, wie du jedes Problem behebst.

Kommst du nicht weiter? Siehe [Support kontaktieren](get-support.md).
