---
title: X
area: connections
summary: Deine Erwähnungen, Antworten und Direktnachrichten auf X, gelesen im eigenen Browser deiner Machine. Gesendet wird erst nach deiner Bestätigung.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: 312c9243079d65e0
---
## Was sie liest

Deine Erwähnungen, Antworten und Direktnachrichten auf X, in ihrem eigenen Browser und mit deinem Konto angemeldet. Sie markiert nichts als gelesen und kann verschlüsselte X Chats nicht lesen.

## Was sie senden kann

Eine Direktnachricht, wenn du in [Posteingang](inbox.md) auf **Senden** drückst, oder eine Antwort oder Direktnachricht, die du bei einer Aufgabe bestätigst. Deine Machine verwendet das Konto, das mit der Unterhaltung verbunden ist, und wartet, falls sie für eine weitere X-Anfrage gerade das Konto wechselt.

X stellt seine Konten auf eine neue Web-App um. Wenn dein Konto bereits umgestellt wurde, kann deine Machine noch keine Antworten senden. Eine von dir bestätigte Antwort wird daher nicht veröffentlicht. Deine Machine weist dich darauf hin. Direktnachrichten werden weiterhin gesendet.

Das läuft nicht über die offizielle X-API. Lesen und gelegentliches Senden einer von dir bestätigten Antwort führen sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne X, gib deinen Handle ohne @ ein, melde dich auf X im Browser deiner Machine an, wenn du dazu aufgefordert wirst, und drücke dann **Verbinden**.

Auf deinem eigenen Computer:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle X aus.
2. Wähle **Arbeit** und das dazugehörige Unternehmen oder **Privat**, gib deinen Handle ohne @ ein und drücke **Verbinden**.
3. Drücke **Bei X anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Oder führe `assistant connect x` in einem Terminal aus.

Wenn X deine Machine abmeldet, lies [Von einer Website abgemeldet](signed-out.md).

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle X aus, gehe zu **Details** und drücke dann **Trennen**. Deine Machine hört dann auf, Inhalte zu lesen. Bereits importierte Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Bei X abmelden

Öffne auf X Einstellungen, Sicherheit und Kontozugriff, Apps und Sitzungen, Sitzungen und melde die Sitzung des Browsers deiner Machine ab.
