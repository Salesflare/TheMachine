---
title: Zoom
area: connections
summary: Die Zusammenfassungen und Transkripte des AI Companion für Meetings, die du hostest, sowie deine eigenen My Notes. Die Integration liest nur.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, machine/meetings/meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 97c39c353b9563fb
---
## Was gelesen wird

Die Zusammenfassung des AI Companion für jedes Zoom-Meeting, das du hostest, und das Transkript, sofern Zoom eines erstellt hat: die letzten 7 Tage, wenn du Zoom verbindest, und danach neue Meetings, sobald sie verfügbar sind. Außerdem liest die Integration deinen Zoom-Namen und deine E-Mail-Adresse, um zu erkennen, zu wem die Meetings gehören.

Für Zusammenfassungen brauchst du einen kostenpflichtigen Zoom-Tarif. Der AI Companion muss während des Meetings aktiviert sein, und die Ende-zu-Ende-Verschlüsselung darf nicht eingeschaltet sein.

Bei einem Meeting, das jemand anderes hostet, speichert Zoom deine KI-Notizen (My Notes) in deinem eigenen Zoom-Konto. Deine Machine liest sie für die Zoom-Meetings in deinem Kalender, auch wenn sie von einem anderen Unternehmen gehostet werden, sobald deine Zoom-Anmeldung den Zugriff auf My Notes erlaubt.

Zoom schickt dir auch eine E-Mail, wenn die Notizen bereit sind. Wenn geprüft wurde, dass die E-Mail tatsächlich von Zoom stammt, und sie die Zusammenfassung enthält, wird sie beim Meeting angezeigt, bis Zooms eigene Kopie verfügbar ist. Enthält die E-Mail nur einen Link, wird beim Meeting **Notizen in Zoom** angezeigt. Darüber öffnest du die Notizen in Zoom.

## Was damit geschieht

Jede Zusammenfassung wird dem passenden Meeting in deinem Kalender zugeordnet. Sie erscheint unter **Notizen** und das Transkript unter **Transkript**, gekennzeichnet mit **Von Zoom**, neben allem, was du selbst hinzugefügt hast. Deine Machine erstellt aus den nächsten Schritten, die du übernehmen sollst, Aufgaben. Es wird nichts gesendet, bevor du es sendest.

## Was die Integration kann

Sie liest nur, und nur deine eigenen Meetings. Sie erstellt, ändert oder löscht niemals etwas in Zoom. Deine Zoom-Anmeldung bleibt auf deiner Machine.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne Zoom, wähle geschäftlich oder privat und klicke auf **Zoom verbinden**.
3. Melde dich bei Zoom an und erlaube The Machine (von Salesflare).

Oder im Dashboard: **Verbindungen**, **Meetings**, Zoom auswählen und auf **Mit Zoom anmelden** klicken. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **Meetings**, wähle Zoom und klicke auf **Mit Zoom anmelden**.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne die Verbindung und klicke auf **Mit Zoom anmelden**. Verwende dasselbe Zoom-Konto, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Zoom auswählen, auf **Details** und dann auf **Trennen** klicken. Die Verbindung liest dann nichts mehr. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben der Verbindung auf **Entfernen** klicken.

## In Zoom deinstallieren

Melde dich unter marketplace.zoom.us an, öffne Manage und dann Added Apps, und entferne The Machine. Die Integration kann dann nichts mehr lesen. Bereits übertragene Inhalte bleiben auf deiner Machine, bis du sie löschst: siehe [Kündigen und löschen](cancel-and-delete.md).
