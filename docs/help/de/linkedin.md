---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 85753d5501fe6ba0
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie ab und zu während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Nachrichten in archivierten Unterhaltungen und Nachrichtenanfragen werden abgerufen, Spam bleibt außen vor.

Im [Posteingang](inbox.md) zeigt **Gelesen** an, welche Nachricht LinkedIn zuletzt als gelesen meldet. Deine Machine verwendet dafür nur die Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung übermittelt. Gibt LinkedIn keine Lesebestätigung weiter, erscheint keine Markierung **Gelesen**.

## Titel und Unternehmen

Außerdem hält sie die Jobtitel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, sofern diese Personen bereits in deinem Graph stehen. Dafür verwendet sie deine Liste „Verbindungen“. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Ändert sich der Titel oder das Unternehmen einer Person, erscheint das in ihrer Zeitleiste, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Sie findet Personen über den Link zu ihrem Profil oder anhand ihres Namens und Unternehmens. Gibt es kein Unternehmen zum Abgleichen, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person wird auch angezeigt, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten am Tag und nur tagsüber. Für etwa 3.000 Verbindungen braucht sie ungefähr vier Tage. Wenn LinkedIn sich querstellt, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md), wenn du auf „**Senden**“ drückst, oder eine Nachricht, die du bei einer Aufgabe freigibst. Antworten aus dem Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten einen Tab im Hintergrund wiederverwenden. Bestätigt LinkedIn eine Antwort nicht, sucht deine Machine danach, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verweist die Sendevorschau auf den öffentlichen Handle des Empfängers oder zeigt **LinkedIn-Profil** an, wenn der Handle unbekannt ist.

Die folgende LinkedIn-Begrüßung folgt ihrem eigenen Zeitplan, sobald du die Texte freigegeben hast.

LinkedIn bietet keine offizielle Möglichkeit dafür. Lesen und gelegentliche, von dir freigegebene Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann dagegen zur Sperrung eines Kontos führen.

Reagiere auf Nachrichten direkt in LinkedIn. Über diese Verbindung lassen sich keine Reaktionen senden.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: erst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** die Option „**Einrichten**“.
2. Schreibe die Notiz und die beiden Nachrichten. Setze in eines der drei Felder geschweifte Klammern um `first_name`, um den Vornamen der Person einzufügen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Limit für Einladungen fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge in **Einstellungen** unter **Apps** dem Link „**Schlüssel hinzufügen**“.
4. Drücke auf „**Genehmigen und aktivieren**“.

Ab dann sendet sie diese Nachrichten während deiner Arbeitszeiten selbstständig. Sie überspringt Personen, mit denen du bereits verbunden bist oder an die du schon eine Einladung gesendet hast. Sie stoppt bei einer Person, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht erscheint unter „Aktivität“.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du ihn erneut freigibst. Auch bei Vorsicht wird sie pausiert. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht der Grund. Dort findest du auch „**Pausieren**“ und „**Stoppen**“.

Der Schlüssel startet das für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dessen `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann auf „**Verbinden**“.
3. Drücke auf „**Anmelden**“ bei LinkedIn und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne **Weitere Quellen**, wähle LinkedIn aus, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann auf „**Verbinden**“. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn nach einem Code fragt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf „**Anmelden**“. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf „**Erneut versuchen**“. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und dann **Details**. Drücke anschließend auf „**Trennen**“. Das Lesen wird beendet. Bereits übertragene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auf deiner Einrichtungsseite auch neben LinkedIn auf „**Entfernen**“ drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung im Browser deiner Machine ab.
