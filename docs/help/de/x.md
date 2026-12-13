---
title: X
area: connections
summary: Deine Erwähnungen, Antworten und Direktnachrichten auf X, gelesen im eigenen Browser deiner Machine. Gesendet wird erst, wenn du es freigibst.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: a92b40a9e9adfc4b
---
## Was gelesen wird

Deine Erwähnungen, Antworten und Direktnachrichten auf X, im eigenen Browser deiner Machine und mit deinem Konto angemeldet. Sie markiert nichts als gelesen und kann verschlüsselte X-Chats nicht lesen.

## Was gesendet werden kann

Eine Direktnachricht, wenn du in [Posteingang](inbox.md) auf **Senden** drückst, oder eine Antwort oder Direktnachricht, die du bei einer Aufgabe freigibst. Deine Machine verwendet das Konto, das mit der Unterhaltung verbunden ist, und wartet, falls sie für eine andere X-Anfrage gerade das Konto wechselt.

X stellt Konten auf eine neue Web-App um. Wenn dein Konto bereits umgestellt wurde, können Antworten noch nicht über deine Machine gesendet werden. Eine von dir freigegebene Antwort wird daher nicht veröffentlicht und deine Machine weist dich darauf hin. Direktnachrichten werden weiterhin gesendet.

Diese Verbindung nutzt nicht die offizielle API von X. Lesen und gelegentlich eine von dir freigegebene Antwort sind sehr wahrscheinlich unproblematisch. Massenversand oder automatisierter Versand können dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Direktnachricht angezeigt. Reagiere direkt auf X auf eine Direktnachricht. Über diese Verbindung können keine Reaktionen gesendet werden.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne X, gib deinen Handle ohne @ ein und melde dich auf X im Browser deiner Machine an, wenn du dazu aufgefordert wirst. Drücke dann auf **Verbinden**.

Auf deinem eigenen Computer:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle X aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat**, gib deinen Handle ohne @ ein und drücke auf **Verbinden**.
3. Drücke auf **Bei X anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Oder führe `assistant connect x` in einem Terminal aus.

Wenn X deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, wähle X aus und gehe zu **Details**. Drücke dann auf **Trennen**. Die Verbindung liest nichts mehr. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Auf X abmelden

Öffne auf X **Einstellungen**, **Sicherheit und Kontozugriff**, **Apps und Sitzungen** und **Sitzungen**. Melde dort die Sitzung des Browsers deiner Machine ab.
