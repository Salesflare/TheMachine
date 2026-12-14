---
title: Zoom
area: connections
summary: Zusammenfassungen und Transkripte des AI Companion für Meetings, die du hostest, sowie deine eigenen My Notes. Die Verbindung liest nur Daten.
covers: connector:zoom
code: connectors/zoom.py, meeting_notes.py, meeting_mail.py, onboarding.py
site: Connect Zoom, More sources, Remove, Sign in with Zoom
translated: 9d19950677f8f5c8
---
## Was gelesen wird

Die Zusammenfassung des AI Companion für jedes Zoom-Meeting, das du hostest, und das Transkript, falls Zoom eines erstellt: die der letzten 7 Tage, sobald du die Verbindung herstellst, und danach alle neuen. Außerdem liest die Verbindung deinen Zoom-Namen und deine E-Mail-Adresse, damit sie weiß, zu wem die Meetings gehören.

Für Zusammenfassungen brauchst du einen kostenpflichtigen Zoom-Tarif. Außerdem muss AI Companion während des Meetings aktiviert sein und die Ende-zu-Ende-Verschlüsselung ausgeschaltet.

Bei einem Meeting, das jemand anderes hostet, speichert Zoom deine KI-Notizen (My Notes) in deinem eigenen Zoom-Konto. Deine Machine liest sie für die Zoom-Meetings in deinem Kalender, auch wenn sie von einem anderen Unternehmen gehostet werden, sobald deine Zoom-Anmeldung das Lesen von My Notes erlaubt.

Zoom schickt dir außerdem eine E-Mail, sobald die Notizen bereit sind. Wenn geprüft wurde, dass die E-Mail wirklich von Zoom stammt und die Zusammenfassung enthält, wird sie im Meeting angezeigt, bis Zooms eigene Kopie eintrifft. Enthält die E-Mail nur einen Link, wird im Meeting **Notizen in Zoom** angezeigt. Damit öffnest du die Notizen in Zoom.

## Was damit passiert

Jede Zusammenfassung wird dem passenden Meeting in deinem Kalender zugeordnet. Sie erscheint unter **Notizen** und das Transkript unter **Transkript**, jeweils mit der Markierung **Von Zoom** und neben allem, was du hinzugefügt hast. Deine Machine erstellt aus den nächsten Schritten, die du übernehmen sollst, Aufgaben. Es wird nichts verschickt, bis du es selbst verschickst.

## Was die Verbindung tun kann

Sie liest nur Daten und nur zu deinen eigenen Meetings. In Zoom erstellt, ändert oder löscht sie niemals etwas. Deine Zoom-Anmeldung bleibt auf deiner Machine.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne Zoom, wähle Arbeit oder privat und klicke auf **Zoom verbinden**.
3. Melde dich bei Zoom an und erteile The Machine (von Salesflare) die Berechtigung.

Oder im Dashboard: **Verbindungen** öffnen, **Meetings** auswählen, Zoom wählen und auf **Mit Zoom anmelden** klicken. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **Meetings**, wähle Zoom und klicke auf **Mit Zoom anmelden**.

Eine bestehende Maton-Verbindung funktioniert weiterhin. Öffne sie und klicke auf **Mit Zoom anmelden**. Verwende dasselbe Zoom-Konto, damit dein Verlauf und deine Einstellungen erhalten bleiben.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Zoom auswählen, **Details** und dann **Trennen**. Die Verbindung liest dann keine Daten mehr. Bereits übertragene Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch daneben auf **Entfernen** klicken.

## In Zoom deinstallieren

Melde dich bei marketplace.zoom.us an, öffne Manage und dann Added Apps und entferne The Machine. Die Verbindung kann dann nichts mehr lesen. Bereits übertragene Daten bleiben auf deiner Machine, bis du sie löschst: siehe [Kündigen und löschen](cancel-and-delete.md).
