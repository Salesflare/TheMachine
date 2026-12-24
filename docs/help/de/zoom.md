---
title: Zoom
area: connections
summary: Zusammenfassungen und Transkripte von AI Companion für Meetings, die du veranstaltest, sowie deine eigenen My Notes. Die Machine liest nur.
covers: connector:zoom
code: connectors/zoom.py, machine/meetings/meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 1b9b7e274fc81df6
---
## Was sie liest

Die Zusammenfassung von AI Companion zu jedem Zoom-Meeting, das du veranstaltest, und das Transkript, falls Zoom eines erstellt: die der letzten 7 Tage, wenn du die Verbindung herstellst, und danach neue, sobald sie verfügbar sind. Außerdem liest sie deinen Zoom-Namen und deine E-Mail-Adresse, um zu wissen, zu wem die Meetings gehören.

Für Zusammenfassungen brauchst du einen kostenpflichtigen Zoom-Tarif. AI Companion muss während des Meetings aktiviert sein, und die Ende-zu-Ende-Verschlüsselung darf nicht eingeschaltet sein.

Bei einem Meeting, das jemand anderes veranstaltet, speichert Zoom deine KI-Notizen (My Notes) in deinem eigenen Zoom-Konto. Deine Machine liest sie für die Zoom-Meetings in deinem Kalender, auch wenn eine andere Firma sie veranstaltet, sobald deine Zoom-Anmeldung den Zugriff auf My Notes erlaubt.

Zoom schickt dir außerdem eine Mail, wenn die Notizen bereit sind. Wenn bestätigt wurde, dass die Mail wirklich von Zoom stammt, und sie die Zusammenfassung enthält, wird sie beim Meeting angezeigt, bis Zooms eigene Kopie eintrifft. Enthält sie nur einen Link, wird beim Meeting **„Notizen in Zoom“** angezeigt. Darüber öffnest du die Notizen in Zoom.

## Was sie damit macht

Jede Zusammenfassung wird dem passenden Meeting in deinem Kalender zugeordnet. Sie erscheint dort unter **„Notizen“** und das Transkript unter **„Transkript“**, jeweils gekennzeichnet als **„Von Zoom“**, neben allem, was du hinzugefügt hast. Deine Machine erstellt aus den nächsten Schritten, die du übernehmen sollst, Aufgaben. Nichts wird gesendet, bis du es sendest.

## Was sie kann

Sie liest nur deine eigenen Meetings. In Zoom erstellt, ändert oder löscht sie niemals etwas. Deine Zoom-Anmeldung bleibt auf deiner Machine.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **„Weitere Quellen“**.
2. Öffne Zoom, wähle „beruflich“ oder „privat“ und klicke auf **„Mit Zoom verbinden“**.
3. Melde dich bei Zoom an und erteile The Machine (von Salesflare) die Berechtigung.

Oder im Dashboard: Öffne **„Verbindungen“**, dann **„Meetings“**, wähle Zoom aus und klicke auf **„Mit Zoom anmelden“**. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **„Verbindungen“**, dann **„Meetings“**, wähle Zoom aus und klicke auf **„Mit Zoom anmelden“**.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne die Verbindung und klicke auf **Mit Zoom anmelden**. Verwende dasselbe Zoom-Konto, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: Öffne **„Verbindungen“**, dann Zoom und **Details**, und klicke auf **Trennen**. Die Verbindung liest dann nichts mehr. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben der Verbindung auf **Entfernen** klicken.

## In Zoom deinstallieren

Melde dich unter marketplace.zoom.us an, öffne „Verwalten“ und dann „Hinzugefügte Apps“. Entferne The Machine. Sie kann dann nichts mehr lesen. Bereits übertragene Inhalte bleiben auf deiner Machine, bis du sie löschst. Mehr dazu unter [Kündigen und löschen](cancel-and-delete.md).
