---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: fadbdf30eeb5ae97
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie ab und zu während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Kontakte aus deiner Connections-Liste für Personen aktuell, die bereits in deinem Graph sind. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, steht das in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Werbespruch. Sie findet die Person über den Link zu ihrem Profil oder anhand von Name und Unternehmen. Gibt es kein Unternehmen zum Abgleichen, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der jeweiligen Seite steht auch, seit wann du mit der Person verbunden bist.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand und nur einige Dutzend Seiten am Tag, ausschließlich tagsüber. Bei etwa 3.000 Kontakten dauert es ungefähr vier Tage. Wenn LinkedIn nicht mitspielt, wartet sie bis zum nächsten Tag.

## Was sie senden kann

Eine Antwort in [Posteingang](inbox.md), wenn du **Senden** drückst, oder eine Nachricht, die du für eine Aufgabe freigibst. Antworten im Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Die LinkedIn-Begrüßungsnachrichten weiter unten werden nach ihrer eigenen Abfolge gesendet, sobald du ihre Texte freigegeben hast.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche Nachrichten, die du freigegeben hast, verursachen sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## LinkedIn-Begrüßungsnachrichten

Noch nicht auf jeder Machine verfügbar. Die Funktion begrüßt Personen, die von einem deiner Kontakte hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: eine Kontaktanfrage mit einer Notiz, dann eine Nachricht 2 Stunden nach der Annahme und eine weitere 3 Tage später.

1. Drücke auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Setze den Vornamen an die Stelle, an der der Vorname stehen soll, in geschweifte Klammern: first_name. Sonst wird nichts verändert.
3. Lege fest, wie viele Einladungen pro Tag gesendet werden dürfen, und wähle den Schlüssel aus, mit dem Personen hinzugefügt werden (**Einstellungen**, **Apps**, **Schlüssel hinzufügen**, mit „Lesen und Bearbeiten“).
4. Drücke **Genehmigen und aktivieren**.

Ab dann sendet sie die Nachrichten während deiner Arbeitszeiten selbstständig. Personen, mit denen du bereits verbunden bist oder denen du schon eine Einladung geschickt hast, werden übersprungen. Bei einer Person wird der Versand beendet, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du ihn erneut freigibst. Auch „Vorsicht“ pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsüberprüfung verlangt. Auf der Karte steht der Grund. **Pausieren** und **Stoppen** findest du auf der Karte.

Der Schlüssel startet die Funktion für eine Person mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem dazugehörigen Unternehmen) oder **Privat**, und drücke dann **Verbinden**.
3. Drücke **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Gehe zu **Weitere Quellen**, öffne LinkedIn, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn nach einem Code fragt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und gehe zu **Details**. Drücke dann **Trennen**. Das Lesen wird beendet. Bereits übernommene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben LinkedIn auf **Entfernen** drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
