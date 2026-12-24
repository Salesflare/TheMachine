---
title: Fireflies
area: connections
summary: Zusammenfassungen und Transkripte der von Fireflies aufgezeichneten Besprechungen. Die Verbindung liest nur.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## Was gelesen wird

Die Zusammenfassungen und Transkripte von Fireflies zu Besprechungen, an denen du teilgenommen hast: die der letzten 7 Tage, wenn du die Verbindung herstellst, und danach neue, sobald sie verfügbar sind. Besprechungen, die Fireflies noch zusammenfasst, werden erst hinzugefügt, wenn die Zusammenfassung fertig ist.

Jede Zusammenfassung wird dem passenden Termin in deinem Kalender zugeordnet: dem Termin, den Fireflies nennt, andernfalls dem Termin mit demselben Zoom- oder Google Meet-Link, andernfalls dem Termin zur selben Uhrzeit. Die Übersicht, Aufgaben und Stichwörter von Fireflies stehen unter „Notizen“, das Transkript samt Sprechern unter „Transkript“, gekennzeichnet mit **Von Fireflies**. Was du selbst hinzugefügt hast, bleibt erhalten.

Nach der Besprechung liest The Machine daraus, was versprochen, beschlossen oder noch offen ist, zum Beispiel „Ich schicke die Präsentation“, und erstellt nur Aufgaben mit klaren nächsten Schritten. Die Personen in der Besprechung werden über ihre E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft.

## Was die Verbindung kann

In Fireflies kann sie nichts tun. Sie liest nur und ändert, teilt oder löscht niemals eine Besprechung.

## Was dafür benötigt wird

Dein Fireflies-API-Schlüssel. Die Verbindung liest die Besprechungen, die du in Fireflies sehen kannst. Hinzugefügt werden nur Besprechungen, an denen du teilgenommen hast. Der kostenlose Tarif von Fireflies erlaubt 500 API-Anfragen pro Tag. Das reicht aus: The Machine prüft alle 15 Minuten und liest jede Besprechung einmal.

## Fireflies verbinden

1. Öffne in Fireflies **Integrationen** und **Fireflies API**. Kopiere deinen API-Schlüssel.
2. Öffne im Dashboard **Verbindungen**, **Meetings** und Fireflies. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und Fireflies. Auf deinem eigenen Computer wirst du ebenfalls von `assistant connect fireflies` danach gefragt.
3. Füge den Schlüssel ein, wähle **Arbeit** oder **Privat** und drücke **Verbinden**.

Der Schlüssel wird sofort geprüft und die Verbindung nach deiner Fireflies-Adresse benannt. Wenn Fireflies den Schlüssel später ablehnt, wirst du bei Fireflies unter **Verbindungen** aufgefordert, einen neuen einzugeben. Wenn Fireflies eine Weile ausgelastet oder offline ist, versucht es die Verbindung automatisch erneut.

## Verbindung trennen

- Öffne im Dashboard **Verbindungen**, Fireflies und **Details**, und wähle dann **Trennen**. Bereits importierte Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du Fireflies auch über **Entfernen** daneben auf der Einrichtungsseite entfernen.
