---
title: X
area: connections
summary: Deine Erwähnungen, Antworten und Direktnachrichten auf X, gelesen im Browser deiner Machine. Gesendet wird erst nach deiner Freigabe.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: fb0c25064edfc2fe
---
## Was sie liest

Deine Erwähnungen, Antworten und Direktnachrichten auf X, in ihrem eigenen Browser und bei deinem Konto angemeldet. Sie markiert nichts als gelesen und kann verschlüsselte X-Chats nicht lesen.

## Was sie senden kann

Eine Direktnachricht, wenn du in [Posteingang](inbox.md) auf **Senden** drückst, oder eine Antwort oder Direktnachricht, die du für eine Aufgabe freigibst. Deine Machine verwendet das Konto, das mit der Unterhaltung verbunden ist, und wartet, falls sie für eine weitere X-Anfrage noch das Konto wechselt.

X stellt die Konten auf eine neue Web-App um. Wenn dein Konto bereits umgestellt wurde, kann deine Machine noch keine Antworten senden. Eine von dir freigegebene Antwort wird deshalb nicht veröffentlicht, und deine Machine weist dich darauf hin. Direktnachrichten werden weiterhin gesendet.

Das läuft nicht über die offizielle API von X. Lesen und gelegentlich eine von dir freigegebene Antwort verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Reagiere auf eine Direktnachricht direkt auf X. Über diese Verbindung lassen sich keine Reaktionen senden.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne X, gib deinen Nutzernamen ohne @ ein und melde dich auf X im Browser deiner Machine an, wenn du dazu aufgefordert wirst. Drücke dann **Verbinden**.

Auf deinem eigenen Computer:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle X aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat**, gib deinen Nutzernamen ohne @ ein und drücke **Verbinden**.
3. Drücke **Bei X anmelden** und melde dich im Browser deiner Machine an. Die Verbindung wird automatisch hergestellt, sobald du angemeldet bist.

Oder führe `assistant connect x` in einem Terminal aus.

Wenn X deine Machine abmeldet, lies [Von einer Website abgemeldet](signed-out.md).

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle X aus und dann **Details** > **Trennen**. Die Verbindung liest dann nichts mehr. Bereits importierte Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Auf X abmelden

Öffne auf X Einstellungen, Sicherheit und Kontozugriff, Apps und Sitzungen, Sitzungen und melde die Sitzung des Browsers deiner Machine ab.
