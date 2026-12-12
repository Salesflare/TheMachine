---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 53b043f7998fb2b5
---
## Was sie liest

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während du wach bist, in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Nachrichten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Im [Posteingang](inbox.md) markiert „**Gelesen**“ die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung bereitstellt. Gibt LinkedIn keine Lesebestätigung weiter, erscheint auch keine Markierung „**Gelesen**“.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Kontakte im Graph aktuell, sofern diese Personen bereits darin sind. Dafür nutzt sie deine Kontaktliste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Ändert sich der Titel oder das Unternehmen einer Person, wird es in ihrer Chronik angezeigt, zum Beispiel: „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und niemals aus einem Slogan. Deine Machine findet Personen über den Link zu ihrem Profil oder anhand ihres Namens und Unternehmens. Gibt es kein Unternehmen zum Abgleichen, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf ihrer Seite steht auch, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand und nur tagsüber. Ein paar Dutzend Seiten pro Tag. Bei etwa 3.000 Kontakten dauert es ungefähr vier Tage. Wenn LinkedIn sich wehrt, pausiert sie bis zum nächsten Tag.

## Was sie senden kann

Eine Antwort im [Posteingang](inbox.md), wenn du auf „**Senden**“ drückst, oder eine Nachricht, die du bei einer Aufgabe freigibst. Antworten im Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten im Hintergrund einen bereits geöffneten Tab wiederverwenden. Bestätigt LinkedIn eine Antwort nicht, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt die Sendevorschau zum öffentlichen Handle der empfangenden Person. Ist das Handle unbekannt, zeigt sie „**LinkedIn-Profil**“.

Die LinkedIn-Begrüßung weiter unten folgt nach deiner Freigabe der dort beschriebenen Zeitplanung.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## LinkedIn-Begrüßung

Noch nicht auf allen Machines verfügbar. Die Funktion begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter „**Verbindungen**“ die Option „**Einrichten**“.
2. Verfasse die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter „**Fügt Personen hinzu**“ den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge „**Schlüssel hinzufügen**“ zu „**Einstellungen**“ > „**Apps**“.
4. Drücke auf „**Genehmigen und aktivieren**“.

Ab dann sendet sie die Nachrichten während deiner Arbeitszeiten automatisch. Sie überspringt Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast. Sie stoppt bei einer Person, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht erscheint unter „Aktivität“.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du sie erneut freigibst. Auch „**Pausieren**“ pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht der Grund. „**Pausieren**“ und „**Stoppen**“ findest du auf der Karte.

Der Schlüssel startet die Funktion für jemanden mit dem Tool `start_linkedin_welcome` und übergibt `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard „**Verbindungen**“ und dann „**Chat**“. Wähle LinkedIn aus.
2. Wähle „**Arbeit**“ (mit dem zugehörigen Unternehmen) oder „**Privat**“ aus und drücke auf „**Verbinden**“.
3. Drücke auf „Bei LinkedIn anmelden“ und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne „Weitere Quellen“, wähle LinkedIn aus und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann auf „**Verbinden**“. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn nach einem Code fragt

Beim ersten Anmelden deiner Machine sendet LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter „**Code**“ ein und drücke auf „**Anmelden**“. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf „**Erneut versuchen**“. Zeigt LinkedIn eine Roboterprüfung an, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne „**Verbindungen**“, wähle LinkedIn aus und gehe zu „**Details**“ > „**Trennen**“. Das Lesen wird beendet. Bereits übertragene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben LinkedIn auf „**Entfernen**“ drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“ > „Anmeldung und Sicherheit“ > „Wo du angemeldet bist“ und melde die Sitzung des Browsers deiner Machine ab.
