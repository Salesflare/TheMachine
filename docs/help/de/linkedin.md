---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, die deine Machine gelegentlich in ihrem eigenen angemeldeten Browser liest. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 4b79ce58bc211945
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während des Tages in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen kommen an, Spam bleibt außen vor.

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung übermittelt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Deine Machine hält außerdem die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, sofern diese Personen bereits in deinem Graph sind. Dafür verwendet sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, steht das in ihrer Zeitleiste, zum Beispiel: „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Überschrift des Profils, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Deine Machine findet die Person über den Link zu ihrem Profil oder anhand ihres Namens und Unternehmens. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph trägt. Auf der Profilseite wird außerdem angezeigt, seit wann ihr verbunden seid.

Deine Machine liest sehr langsam: jeweils eine Seite, mit mehreren Minuten Abstand und nur einige Dutzend Seiten pro Tag, ausschließlich tagsüber. Etwa 3.000 Verbindungen dauern rund vier Tage. Wenn LinkedIn die Abrufe blockiert, wartet deine Machine bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe freigibst. Eine Antwort wird gesendet, sobald du **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, kann sie Antworten im Hintergrund über einen bereits geöffneten Tab senden. Wenn LinkedIn eine Antwort nicht bestätigt, sucht deine Machine danach, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verweist die Sendevorschau auf den öffentlichen Nutzernamen der empfangenden Person oder zeigt **LinkedIn-Profil** an, falls der Nutzername unbekannt ist.

Die unten beschriebene LinkedIn-Begrüßung folgt ihrem eigenen Zeitplan, nachdem du ihre Texte freigegeben hast.

LinkedIn bietet keine offizielle Möglichkeit, das zu tun. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht führt sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Nachricht angezeigt. Reagiere auf eine Nachricht direkt in LinkedIn. Über diese Verbindung lassen sich keine Reaktionen senden.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Die Begrüßung richtet sich an Personen, die eine deiner Verbindungen hinzufügt. Sie funktioniert wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Drücke auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Verfasse die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, mit dem Personen hinzugefügt werden. Wenn du keinen Schlüssel für Lesen und Bearbeiten hast, folge den Schritten unter **Schlüssel hinzufügen** in **Einstellungen** > **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Danach werden diese Nachrichten automatisch während deiner Arbeitszeiten gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder die du bereits eingeladen hast. Bei einer Person hält sie an, sobald diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird der Ablauf pausiert, bis du ihn erneut freigibst. Auch „Vorsichtig“ pausiert ihn. Dasselbe passiert, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht jeweils der Grund. **Pausieren** und **Stoppen** findest du auf der Karte.

Der Schlüssel startet den Ablauf für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dessen `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann auf **Verbinden**.
3. Drücke auf **Anmelden** und melde dich im Browser deiner Machine bei LinkedIn an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, wähle LinkedIn aus und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe in einem Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn nach einem Code fragt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn wieder zum Anfang zurückspringt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und drücke auf **Details** und dann auf **Trennen**. Deine Machine hört dann auf zu lesen. Bereits übernommene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben LinkedIn auf **Entfernen** drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, dann „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
