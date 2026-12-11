---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 3584d889370abf25
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Nachrichten aus archivierten Unterhaltungen und Nachrichtenanfragen werden ebenfalls erfasst, Spam bleibt außen vor.

Im [Posteingang](inbox.md) markiert **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Die Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung bereitstellt. Wenn LinkedIn keine Lesebestätigung übermittelt, gibt es keine Markierung **Gelesen**.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen aktuell, die bereits in deinem Graph sind. Dafür verwendet sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, erscheint das in ihrem Zeitstrahl, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und nicht aus einem Slogan. Sie findet die Person über den Profillink oder über Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person wird außerdem angezeigt, seit wann ihr verbunden seid.

Sie liest sehr langsam: jeweils eine Seite, mit mehreren Minuten Abstand, ein paar Dutzend Seiten am Tag und nur tagsüber. Für ungefähr 3.000 Verbindungen braucht sie etwa vier Tage. Wenn LinkedIn den Zugriff einschränkt, hört sie bis zum nächsten Tag auf.

## Was sie senden kann

Eine Antwort im [Posteingang](inbox.md), wenn du **Senden** drückst, oder eine Nachricht, die du für eine Aufgabe freigibst. Antworten aus dem Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Die LinkedIn-Begrüßung unten folgt nach deiner Freigabe der Texte ihrem eigenen Zeitplan.

LinkedIn bietet keine offizielle Möglichkeit dafür. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht führen sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die eine deiner Verbindungen hinzufügen, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann eine Nachricht zwei Stunden nach der Annahme und eine weitere drei Tage später.

1. Drücke auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Verfasse die Notiz und die beiden Nachrichten. Setze den Vornamen an die Stelle, an der er erscheinen soll, in geschweifte Klammern. Sonst ändert sich nichts.
3. Lege fest, wie viele Einladungen pro Tag gesendet werden dürfen, und wähle den Schlüssel zum Hinzufügen von Personen (**Einstellungen**, **Apps**, **Schlüssel hinzufügen**, mit Lesen und Bearbeiten).
4. Drücke auf **Genehmigen und aktivieren**.

Danach sendet sie die Nachrichten automatisch während deiner Arbeitszeiten. Personen, mit denen du bereits verbunden bist oder denen du schon eine Einladung geschickt hast, werden übersprungen. Bei einer Person wird der Ablauf beendet, sobald sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird der Ablauf pausiert, bis du ihn erneut freigibst. Auch der Vorsichtsmodus pausiert ihn. Das gilt ebenso, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht jeweils der Grund. **Pausieren** und **Stoppen** findest du auf der Karte.

Der Schlüssel startet den Ablauf für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Gehe zu **Weitere Quellen**, öffne LinkedIn und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann auf **Verbinden**. Auf deinem eigenen Computer kannst du dasselbe in einem Terminal mit `assistant connect linkedin` tun.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Beim ersten Anmelden deiner Machine schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und gehe zu **Details**. Drücke dann auf **Trennen**. Die Nachrichten werden nicht mehr gelesen. Bereits übertragene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Bei LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
