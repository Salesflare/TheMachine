---
title: Zoom
area: connections
summary: Zusammenfassungen und Transkripte von Meetings, die du veranstaltest, sowie deine eigenen My Notes von AI Companion. Die Verbindung liest nur Daten.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 2827abc29672d027
---
## Was gelesen wird

Die Zusammenfassung von AI Companion für jedes Zoom-Meeting, das du veranstaltest, und das Transkript, sofern Zoom eines erstellt: die letzten 7 Tage ab dem Zeitpunkt der Verbindung und danach neue Meetings, sobald sie verfügbar sind. Außerdem liest die Verbindung deinen Zoom-Namen und deine E-Mail-Adresse, um zu erkennen, zu welchen Meetings du gehörst.

Für Zusammenfassungen brauchst du einen kostenpflichtigen Zoom-Tarif. AI Companion muss während des Meetings aktiviert sein, und die Ende-zu-Ende-Verschlüsselung darf nicht aktiv sein.

Bei einem Meeting, das jemand anderes veranstaltet, speichert Zoom deine KI-Notizen (My Notes) in deinem eigenen Zoom-Konto. Deine Machine liest sie für Zoom-Meetings in deinem Kalender, auch wenn sie von einem anderen Unternehmen veranstaltet werden, sobald deine Zoom-Anmeldung das Lesen von My Notes erlaubt.

Zoom schickt dir außerdem eine E-Mail, sobald die Notizen bereit sind. Wenn bestätigt wurde, dass die E-Mail tatsächlich von Zoom stammt, und sie die Zusammenfassung enthält, wird sie beim Meeting angezeigt, bis Zooms eigene Kopie eintrifft. Enthält sie nur einen Link, wird beim Meeting **Notizen in Zoom** angezeigt. Damit öffnest du die Notizen in Zoom.

## Was damit geschieht

Jede Zusammenfassung wird dem passenden Meeting in deinem Kalender zugeordnet. Sie erscheint in **Notizen** dieses Meetings und das Transkript unter **Transkript**, gekennzeichnet mit **Von Zoom**, neben allem, was du hinzugefügt hast. Deine Machine erstellt aus den nächsten Schritten, die du übernehmen sollst, Aufgaben. Es wird nichts gesendet, bevor du es sendest.

## Was die Verbindung kann

Sie liest nur Daten und nur zu deinen eigenen Meetings. In Zoom erstellt, ändert oder löscht sie nichts. Deine Zoom-Anmeldung bleibt auf deiner Machine.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne Zoom, wähle „Geschäftlich“ oder „Persönlich“ und tippe auf „Zoom verbinden“.
3. Melde dich bei Zoom an und erteile The Machine (entwickelt von Salesflare) die Berechtigung.

Oder im Dashboard: **Verbindungen**, **Meetings**, Zoom auswählen und auf „Mit Zoom anmelden“ tippen. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **Meetings**, wähle Zoom und tippe auf „Mit Zoom anmelden“.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Zoom auswählen, **Details** und dann **Trennen**. Die Verbindung liest dann keine Daten mehr. Bereits übertragene Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben Zoom auf **Entfernen** tippen.

## In Zoom deinstallieren

Melde dich unter marketplace.zoom.us an, öffne „Verwalten“ und dann „Hinzugefügte Apps“ und entferne The Machine. Die Verbindung kann dann nichts mehr lesen. Bereits übertragene Daten bleiben auf deiner Machine, bis du sie löschst. Weitere Informationen findest du unter [Kündigen und löschen](cancel-and-delete.md).
