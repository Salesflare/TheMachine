---
title: X
area: connections
summary: Deine Machine liest Erwähnungen, Antworten und Direktnachrichten auf X in ihrem eigenen Browser. Gesendet wird erst nach deiner Freigabe.
covers: connector:x
code: connectors/x.py, integrations/x_inbox.py
site: Connect, More sources, Remove
translated: bdd4089feebbc102
---
## Was sie liest

Deine Erwähnungen, Antworten und Direktnachrichten auf X, angemeldet mit deinem Konto im Browser deiner Machine. Sie markiert nichts als gelesen und kann verschlüsselte X Chat-Nachrichten nicht lesen.

Eine Nachricht aus den [Android-Benachrichtigungen](android.md) kann während deiner Wachzeiten die nächste Prüfung vorziehen. Wenn sie zu einem Chat im [Posteingang](inbox.md) gehört, wird eine Vorschau angezeigt, bis die vollständige Nachricht eintrifft.

## Was sie senden kann

Eine Direktnachricht, wenn du in [Posteingang](inbox.md) auf **Senden** drückst, oder eine Antwort oder Direktnachricht, die du bei einer Aufgabe freigibst. Deine Machine verwendet das Konto, das mit der Unterhaltung verbunden ist, und wartet, wenn sie für eine andere X-Anfrage noch das Konto wechselt.

X stellt die Konten auf eine neue Web-App um. Wenn dein Konto bereits umgestellt wurde, kann deine Machine noch keine Antworten senden. Eine von dir freigegebene Antwort wird daher gestoppt, bevor etwas veröffentlicht wird, und du wirst darüber informiert. Direktnachrichten werden weiterhin gesendet.

Diese Verbindung nutzt nicht die offizielle API von X. Lesen und gelegentlich eine von dir freigegebene Antwort führen sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden bei der jeweiligen Direktnachricht angezeigt. Reagiere direkt auf X auf eine Direktnachricht. Über diese Verbindung lassen sich keine Reaktionen senden.

## Verbinden

Bei einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne X, gib deinen Nutzernamen ohne @ ein und melde dich in X im Browser deiner Machine an, wenn du dazu aufgefordert wirst. Drücke dann **Verbinden**.

Auf deinem eigenen Computer:

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle X aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat**, gib deinen Nutzernamen ohne @ ein und drücke **Verbinden**.
3. Drücke **Bei X anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Oder führe `assistant connect x` in einem Terminal aus.

Wenn X deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle X aus, gehe zu **Details** und drücke **Trennen**. Danach liest sie keine Nachrichten mehr. Was sie bereits übernommen hat, bleibt erhalten.
- Bei einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Auf X abmelden

Öffne auf X „Einstellungen“, „Sicherheit und Kontozugriff“, „Apps und Sitzungen“ und „Sitzungen“. Melde dort die Sitzung des Browsers deiner Machine ab.
