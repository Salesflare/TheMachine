---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen angemeldeten Browser deiner Machine. Antworten erst nach deiner Freigabe.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: f8232df6843b2bc8
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Unterhaltungen, die du archiviert hast, und Nachrichtenanfragen werden eingelesen. Spam bleibt außen vor.

Im [Posteingang](inbox.md) markiert **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Die Machine verwendet nur Lesebestätigungen, die LinkedIn bei der regulären Synchronisierung bereitstellt. Wenn LinkedIn keine Lesebestätigung übermittelt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, sofern diese Personen bereits in deinem Graph sind. Dafür verwendet sie deine Liste „Verbindungen“. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, wird das in ihrer Chronik angezeigt, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und nie aus einem Slogan. Sie findet Personen über den Link zu ihrem Profil oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person wird auch angezeigt, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit einigen Minuten Abstand, nur wenige Dutzend Seiten am Tag und nur tagsüber. Für etwa 3.000 Verbindungen braucht sie ungefähr vier Tage. Wenn LinkedIn sie blockiert, pausiert sie bis zum nächsten Tag.

## Was sie senden kann

Eine Antwort im [Posteingang](inbox.md), wenn du auf „**Senden**“ drückst, oder eine Nachricht, die du für eine Aufgabe freigibst. Antworten im Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Wenn LinkedIn eine Antwort nicht bestätigt, sucht deine Machine danach, ohne sie erneut zu senden.

Die LinkedIn-Begrüßungsnachrichten weiter unten folgen nach deiner Freigabe ihrem eigenen Zeitplan.

LinkedIn bietet dafür keine offizielle Möglichkeit. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht wird sehr wahrscheinlich keine Probleme verursachen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die von einer deiner Verbindungen hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Drücke auf der LinkedIn-Karte unter „**Verbindungen**“ auf „**Einrichten**“.
2. Schreibe die Notiz und die beiden Nachrichten. Füge in eines der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter „**Fügt Personen hinzu**“ den Schlüssel aus, mit dem Personen hinzugefügt werden. Wenn du keinen Schlüssel zum Lesen und Bearbeiten hast, folge unter „**Einstellungen**“ > „**Apps**“ den Anweisungen bei „**Schlüssel hinzufügen**“.
4. Drücke auf „**Genehmigen und aktivieren**“.

Danach sendet sie diese Nachrichten während deiner Arbeitszeiten selbstständig. Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast, werden übersprungen. Bei einer Person hört sie auf, wenn diese dir schreibt oder in ihrem Profil ein anderer Name steht. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du ihn erneut freigibst. Auch „Vorsichtig“ pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht der Grund. „**Pausieren**“ und „**Stoppen**“ findest du auf der Karte.

Der Schlüssel startet die Funktion für eine Person mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## Verbindung herstellen

1. Öffne im Dashboard „**Verbindungen**“, dann „**Chat**“, und wähle LinkedIn aus.
2. Wähle „**Arbeit**“ (mit dem zugehörigen Unternehmen) oder „**Privat**“ und drücke auf „**Verbinden**“.
3. Drücke auf „**Bei LinkedIn anmelden**“ und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne „Weitere Quellen“, wähle LinkedIn aus, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann auf „**Verbinden**“. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter „**Code**“ ein und drücke auf „**Anmelden**“. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf „**Erneut versuchen**“. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung trennen

- Im Dashboard: Öffne „**Verbindungen**“, wähle LinkedIn aus und dann „**Details**“ > „**Trennen**“. Die Nachrichten werden dann nicht mehr gelesen. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben LinkedIn auf „**Entfernen**“ drücken.

## Bei LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
