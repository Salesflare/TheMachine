---
title: Granola
area: connections
summary: Notizen und Transkripte deiner Meetings in Granola. Sie werden nur gelesen.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## Was gelesen wird

Notizen und Transkripte der Meetings, an denen du teilgenommen hast: beim Verbinden die letzten 7 Tage und danach neue, sobald sie dazukommen. Noch nicht fertige Notizen werden erst übernommen, wenn Granola sie fertiggestellt hat.

Jede Notiz wird dem passenden Termin in deinem Kalender zugeordnet: dem Termin, den Granola benennt, oder andernfalls dem Termin zur selben Uhrzeit. Granolas Notizen erscheinen unter „Notizen“, das Transkript unter „Transkript“, gekennzeichnet mit **Von Granola**. Was du selbst hinzugefügt hast, bleibt erhalten.

Nach dem Meeting liest The Machine heraus, was versprochen, beschlossen oder noch offen ist, zum Beispiel „Ich schicke das Deck“, und erstellt nur für eindeutige nächste Schritte Aufgaben. Die Personen im Meeting werden anhand ihrer E-Mail-Adresse mit deinem [Graph](graph.md) verknüpft.

## Was es tun kann

In Granola kann sie nichts tun. Sie liest nur und ändert, teilt oder löscht niemals Notizen.

## Was du dafür brauchst

Einen persönlichen API-Schlüssel von Granola. Granola bietet API-Schlüssel in den Tarifen Business und Enterprise an. Der Schlüssel liest deine eigenen Notizen und die mit dir geteilten, genau so, wie du sie in Granola siehst.

## Verbinden

1. Öffne in der Granola-Desktop-App „**Einstellungen**“, „**Konnektoren**“ und „**API-Schlüssel**“. Erstelle einen Schlüssel mit Zugriff auf persönliche Notizen und kopiere ihn.
2. Öffne im Dashboard „**Verbindungen**“, „**Meetings**“ und Granola. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup „**Weitere Quellen**“ und dann Granola. Auf deinem eigenen Computer fragt `assistant connect granola` ebenfalls danach.
3. Füge den Schlüssel ein, wähle „**Arbeit**“ oder „**Privat**“ und klicke auf „**Verbinden**“.

Der Schlüssel wird sofort überprüft. Wenn Granola ihn später nicht mehr akzeptiert, wirst du bei Granola unter „**Verbindungen**“ aufgefordert, einen neuen Schlüssel einzugeben.

## Verbindung entfernen

- Öffne im Dashboard „**Verbindungen**“, dann Granola und „**Details**“, und wähle anschließend „**Trennen**“. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Granola auf „**Entfernen**“ klicken.

## Schlüssel in Granola widerrufen

Öffne in der Granola-Desktop-App „**Einstellungen**“, „**Konnektoren**“ und „**API-Schlüssel**“ und lösche den Schlüssel.
