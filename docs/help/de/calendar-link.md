---
title: Proton Calendar und Kalenderlinks (ICS)
area: connections
summary: Termine über den Freigabelink eines Kalenders: Proton Calendar, veröffentlichte Kalender sowie Schul- oder Sportkalender. Nur lesbar.
covers: connector:proton_calendar, connector:ics
code: machine/sources/ics_feed.py, machine/sources/ical.py, machine/sources/calendar_setup.py
order: 15
translated: 4d06005da669f706
---
## Was gelesen wird

Die Termine im Kalender hinter dem Link, einschließlich wiederkehrender Termine und Zeitzonen: die vergangene Woche und der nächste Monat, danach jede Änderung. Sie erscheinen in Calendar und in der Meeting-Vorbereitung.

Ein Link kann nur gelesen werden und ändert daher niemals einen Termin. Er wird höchstens alle 15 Minuten geprüft. Laut Proton kann es einige Stunden dauern, bis Änderungen über einen Link verfügbar sind.

## Proton Calendar verbinden

Proton Calendar bietet für Apps keine andere Verbindungsmöglichkeit, deshalb wird ein Freigabelink verwendet.

1. Öffne Proton Calendar im Web unter calendar.proton.me. In den Handy-Apps lassen sich keine Freigabelinks erstellen.
2. Gehe zu „Einstellungen“, „Alle Einstellungen“ und „Kalender“ und wähle den Kalender aus.
3. Wähle unter „Für alle freigeben“ die Option „Link erstellen“ und dann „Vollständige Ansicht“. Die eingeschränkte Ansicht zeigt nur, wann du beschäftigt bist.
4. Wähle „Link kopieren“.
5. Öffne im Dashboard **Verbindungen** und dann **Kalender**, wähle **Proton Calendar**, füge den Link ein und wähle **Verbinden**.

## Einen anderen Kalenderlink verbinden

Wähle **Kalenderlink (ICS)** und füge den Link ein: eine https- oder webcal-Adresse, die mit .ics endet, zum Beispiel ein öffentlicher iCloud-Kalender, ein veröffentlichter Outlook-Kalender oder der Schulkalender deines Kindes.

## Link geheim halten

Jede Person mit dem Link kann den Kalender lesen. Die Machine behandelt ihn wie ein Passwort: Sie speichert ihn weder in einem Protokoll noch zeigt sie ihn auf dem Bildschirm an. Um den Zugriff zu beenden, lösche den Link dort, wo du ihn erstellt hast, und wähle hier **Trennen**.

## Wenn es nicht mehr funktioniert

- **Der Kalenderlink funktioniert nicht mehr**: Der Link wurde gelöscht oder geändert. Erstelle einen neuen Link und verbinde ihn erneut.
- **Der Kalenderserver war nicht erreichbar**: Es wird automatisch erneut versucht.
