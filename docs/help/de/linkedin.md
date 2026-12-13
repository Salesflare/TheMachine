---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 13113164f80d026a
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst; Spam bleibt außen vor.

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der regulären Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung weitergibt, erscheint auch keine Markierung **Gelesen**.

## Jobtitel und Unternehmen

Deine Machine hält auch die Jobtitel und Unternehmen deiner LinkedIn-Kontakte auf dem neuesten Stand, sofern diese Personen bereits in deinem Graph sind. Dafür nutzt sie deine Kontaktliste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich Jobtitel oder Unternehmen einer Person ändern, steht das in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Jobtitel stammt aus der Überschrift des Profils, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Deine Machine findet Personen über den Link zu ihrem Profil oder anhand ihres Namens und Unternehmens. Wenn kein Unternehmen zum Abgleichen verfügbar ist, genügt ein vollständiger Name, der nur bei einer Person in deinem Graph vorkommt. Auf der Profilseite steht außerdem, seit wann du mit der Person verbunden bist.

Deine Machine liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand und nur tagsüber. Für etwa 3.000 Kontakte braucht sie ungefähr vier Tage. Wenn LinkedIn den Zugriff einschränkt, pausiert sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md), wenn du **Senden** drückst, oder eine Nachricht, die du bei einer Aufgabe freigibst. Antworten aus dem Posteingang werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, kann sie im Hintergrund einen Tab wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, überprüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt der Sendevorschau-Link zum öffentlichen Handle des Empfängers. Ist das Handle unbekannt, wird **LinkedIn-Profil** angezeigt.

Die LinkedIn-Begrüßung weiter unten folgt ihrem eigenen Zeitplan, sobald du die Texte freigegeben hast.

LinkedIn bietet dafür keine offizielle Möglichkeit. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht führen sehr wahrscheinlich zu keinen Problemen. Massenversand oder automatisiertes Senden können dazu führen, dass ein Konto gesperrt wird.

Reaktionen erscheinen bei der Nachricht, auf die sie sich beziehen. Reagiere direkt auf LinkedIn auf eine Nachricht. Über diese Verbindung lassen sich keine Reaktionen senden.

## LinkedIn-Begrüßung

Die Funktion ist noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die von einem deiner Kontakte hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Drücke auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweifte Klammern ein, damit der Vorname der Person eingefügt wird. Der Zähler für die Notiz schätzt die Länge mit einem langen Vornamen.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügen darf. Wenn du keinen Schlüssel zum Lesen und Bearbeiten hast, folge **Schlüssel hinzufügen** zu **Einstellungen** und **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Danach sendet deine Machine die Nachrichten automatisch während deiner Arbeitszeiten. Sie überspringt Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast. Sie stoppt bei einer Person, wenn diese dir schreibt oder in ihrem Profil ein anderer Name steht. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du ihn erneut freigibst. Auch „Vorsichtig“ pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsüberprüfung verlangt. Auf der Karte steht der Grund. **Pausieren** und **Stoppen** findest du auf der Karte.

Der Schlüssel startet den Ablauf für eine Person mit dem Tool `start_linkedin_welcome` und übergibt deren `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat** und drücke dann auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, dann LinkedIn, melde dich an, wenn du dazu aufgefordert wirst, und drücke anschließend auf **Verbinden**. Auf deinem eigenen Computer führt `assistant connect linkedin` in einem Terminal zum selben Ergebnis.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn nach einem Code fragt

Wenn sich deine Machine zum ersten Mal anmeldet, sendet LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn, dann **Details** und anschließend **Trennen**. Deine Machine hört auf zu lesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du LinkedIn auch über **Entfernen** auf der Einrichtungsseite entfernen.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung im Browser deiner Machine ab.
