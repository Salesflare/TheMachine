---
title: Eine Verbindung braucht Hilfe
area: troubleshooting
summary: Eine Quelle zeigt **Braucht deine Hilfe** an oder liefert nichts mehr. Das kannst du versuchen.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 5ebf56b2b34eb999
---
## Status prüfen

Öffne **Verbindungen**. Bei jeder Quelle siehst du ihren Status:

- **Verbindet sich automatisch neu**: ein kurzer Aussetzer. Die Verbindung wird automatisch wiederhergestellt.
- **Wartet auf die erste Synchronisierung**: gerade erst verbunden. Warte ein paar Minuten.
- **Liest wieder um** 07:00: X und LinkedIn lesen nur tagsüber. Du musst nichts tun.
- **Noch nicht eingerichtet**: Hier hat sich noch niemand angemeldet. Wähle **Verbinden**. Die Verbindung wird innerhalb einer Minute hergestellt.
- **Braucht deine Hilfe**: Öffne **Details**. Dort steht, was schiefgelaufen ist und was du tun kannst.
- **Von deiner Organisation blockiert**: Die Microsoft-Regeln deines Unternehmens lassen The Machine nicht zu. Frag deine Admins. Siehe [Wenn deine Organisation es blockiert](microsoft.md#if-your-organization-blocks-it).
- **Handy getrennt**: Dein Android-Handy erreicht deine Machine nicht. Öffne darauf die App von The Machine oder die OpenClaw-App, falls du die Verbindung darüber eingerichtet hast.

Eine Quelle, die länger als üblich nichts liefert, zeigt **Wartet auf eine neue Synchronisierung** an. Der Status wird automatisch aufgehoben, sobald eine Synchronisierung klappt.

Die Zahl bei **Verbindungen** zählt nur Quellen, die deine Hilfe brauchen.

## Häufige Lösungen

- „Melde dich wieder bei Google an“ (oder Microsoft): Mit einmal **Neu verbinden** werden alle Quellen dieses Kontos wiederhergestellt, zum Beispiel Gmail und Calendar. Das wird angezeigt, wenn deine Anmeldung abgelaufen ist oder du The Machine den Zugriff in deinem Google- oder Microsoft-Konto entzogen hast.
- „Du musst dich erneut anmelden“: Wähle **Neu verbinden** und melde dich an.
- „Benötigt ein Programm, das auf diesem Computer nicht vorhanden ist“: Führe den Befehl auf der zugehörigen Karte in einem Terminal auf diesem Computer aus. Dort steht, was du installieren musst, oder es wird ein Programm gefunden, das verschoben wurde.
- Microsoft richtet den Zugriff noch ein: Es wird automatisch erneut versucht.
- „Microsoft To Do erneut verbinden“ (oder eine andere Quelle): Wähle **Neu verbinden** und melde dich an.
- „Anfrage abgelehnt“, „Konnte nicht lesen“ oder „Konnte keine Verbindung herstellen“: Es wird automatisch erneut versucht. Wenn die Meldung weiterhin erscheint, sende über **Hilfe** einen Bericht unter **Fehler melden**.
- Slack oder Zoom: Wähle **Neu verbinden**. Bei einer älteren Verbindung wählst du **Mit Slack anmelden** oder **Mit Zoom anmelden** und verwendest dasselbe Konto.
- Android: Öffne die App von The Machine auf deinem Handy und erlaube den Zugriff auf Benachrichtigungen. Wenn du die Verbindung über die OpenClaw-App eingerichtet hast, erlaube den Zugriff dort.

Auf deinem eigenen Computer prüft `assistant doctor` jede Quelle und erklärt, wie du die einzelnen Probleme behebst.

Kommst du trotzdem nicht weiter? Siehe [Support kontaktieren](get-support.md).
