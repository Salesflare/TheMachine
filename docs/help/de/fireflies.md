---
title: Fireflies
area: connections
summary: Zusammenfassungen und Transkripte der von Fireflies aufgezeichneten Meetings. Die Verbindung ist nur lesend.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## Was gelesen wird

Die Zusammenfassungen und Transkripte der Meetings, an denen du teilgenommen hast und die Fireflies erstellt hat: die der letzten 7 Tage, wenn du die Verbindung herstellst, und danach neue, sobald sie verfügbar sind. Ein Meeting, das Fireflies noch zusammenfasst, wird erst hinzugefügt, wenn die Zusammenfassung fertig ist.

Jeder Eintrag wird dem passenden Meeting in deinem Kalender zugeordnet: dem Meeting, das Fireflies benennt, sonst dem Meeting mit demselben Zoom- oder Google-Meet-Link und andernfalls dem Meeting zur selben Zeit. Die Übersicht, Aktionspunkte und Keywords von Fireflies kommen unter Notizen, das Transkript mit den Sprechern unter Transkript. Beides ist mit **Von Fireflies** gekennzeichnet. Was du selbst hinzugefügt hast, bleibt erhalten.

Nach dem Meeting liest The Machine die Inhalte daraufhin, was versprochen, entschieden oder noch offen ist, zum Beispiel „Ich schicke die Präsentation“, und erstellt Aufgaben nur für klare nächste Schritte. Personen im Meeting werden anhand ihrer E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft.

## Was die Verbindung kann

In Fireflies kann sie nichts tun. Sie liest nur und ändert, teilt oder löscht niemals ein Meeting.

## Was dafür benötigt wird

Dein Fireflies-API-Schlüssel. Die Verbindung liest die Meetings, die du in Fireflies sehen kannst. Hinzugefügt werden nur Meetings, an denen du teilgenommen hast. Der kostenlose Fireflies-Tarif erlaubt 500 API-Anfragen pro Tag. Das reicht aus: The Machine prüft alle 15 Minuten und liest jedes Meeting einmal.

## Verbindung herstellen

1. Öffne in Fireflies **Integrationen** und **Fireflies API**. Kopiere deinen API-Schlüssel.
2. Öffne im Dashboard **Verbindungen**, **Meetings** und Fireflies. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und Fireflies. Auf deinem eigenen Computer fragt `assistant connect fireflies` ebenfalls danach.
3. Füge den Schlüssel ein, wähle **Arbeit** oder **Privat** und klicke auf **Verbinden**.

Der Schlüssel wird sofort überprüft und die Verbindung nach deiner Fireflies-Adresse benannt. Wenn Fireflies den Schlüssel später ablehnt, wirst du bei Fireflies unter **Verbindungen** aufgefordert, einen neuen einzugeben. Falls Fireflies eine Weile ausgelastet oder offline ist, versucht es die Verbindung automatisch erneut.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, wähle Fireflies und dann **Details** und **Trennen**. Bereits importierte Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du Fireflies auch über **Entfernen** daneben auf der Einrichtungsseite entfernen.
