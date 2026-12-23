---
title: iCloud und andere Kalender (CalDAV)
area: connections
summary: Besprechungen aus iCloud-Kalender oder beliebigen CalDAV-Kalendern wie Fastmail, Nextcloud oder Zoho. Nur Lesezugriff.
covers: connector:icloud_calendar, connector:caldav
code: machine/sources/caldav_calendar.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 14
translated: 265ca7be3a970814
---
## Was gelesen wird

Deine Besprechungen mit Gästen, Räumen und Notizen: die vergangene Woche und der nächste Monat, wenn du die Verbindung herstellst, danach jede Änderung. Sie erscheinen im Kalender und in der Besprechungsvorbereitung, wie Besprechungen aus Google oder Outlook. Es werden alle Kalender des Kontos gelesen oder nur der Kalender, den du angibst.

Die Verbindung ist schreibgeschützt: Besprechungen werden nie hinzugefügt, verschoben oder gelöscht.

## iCloud-Kalender verbinden

1. Erstelle unter **Anmeldung und Sicherheit** auf [appleid.apple.com](https://appleid.apple.com) ein anwendungsspezifisches Passwort. Das Passwort, das du für iCloud Mail erstellt hast, funktioniert ebenfalls.
2. Öffne im Dashboard **Verbindungen**, dann **Kalender**, und wähle **iCloud-Kalender** aus.
3. Gib deine Apple-ID und das anwendungsspezifische Passwort ein und tippe auf **Verbinden**.

## Einen anderen Kalender verbinden

1. Öffne **Verbindungen**, dann **Kalender**, und wähle **Anderer Kalender** aus.
2. Gib deine E-Mail-Adresse und dein Passwort ein. Viele Anbieter verlangen hier ein App-Passwort, das du in deinen Kontoeinstellungen erstellst.
3. Tippe auf **Verbinden**.

Der Server wird für Fastmail, Yahoo, Zoho und Server, die ihre Adresse bekannt geben, automatisch gefunden. Wird deiner nicht gefunden? Öffne **Servereinstellungen** und gib die CalDAV-Adresse ein, zum Beispiel `nextcloud.example.com/remote.php/dav`. Mit **Nur dieser Kalender** wird nur ein Kalender anhand seines Namens gelesen.

Für Google- oder Microsoft-Kalender wählst du stattdessen **Google Calendar** oder **Outlook-Kalender** aus.

## Wenn die Verbindung abbricht

- **Der Kalenderserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde den Kalender mit einem neuen Passwort erneut.
- **Der Kalenderserver war nicht erreichbar**: Es wird automatisch erneut versucht. Falls es weiterhin nicht klappt, prüfe die Adresse in den Servereinstellungen.

## Verbindung entfernen

Öffne **Verbindungen**, wähle den Kalender aus und tippe auf **Details** und dann auf **Trennen**. Bereits importierte Daten bleiben erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
