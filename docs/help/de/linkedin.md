---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten erst nach deiner Freigabe.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: da88eff9942fa35b
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie ab und zu während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der normalen Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung weitergibt, gibt es keine **Gelesen**-Markierung.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem aktuellen Stand, sofern diese Personen bereits in deinem Graph sind. Dafür verwendet sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Ändert sich der Titel oder das Unternehmen einer Person, steht es in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, nicht aus einem Slogan. Sie findet die Person über den Link zu ihrem Profil oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Profilseite steht außerdem, seit wann ihr verbunden seid.

Sie liest sehr langsam: jeweils eine Seite, mit mehreren Minuten Abstand, nur einige Dutzend Seiten pro Tag und nur tagsüber. Für etwa 3.000 Verbindungen braucht sie ungefähr vier Tage. Wenn LinkedIn sie ausbremst, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du für eine Aufgabe freigibst. Eine Antwort wird gesendet, sobald du auf **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Die Antworten werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten einen Tab im Hintergrund wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt die Sendevorschau zum öffentlichen Handle des Empfängers oder zeigt **LinkedIn-Profil**, wenn das Handle unbekannt ist.

Die folgende LinkedIn-Begrüßung wird nach deiner Freigabe nach ihrem eigenen Zeitplan gesendet.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche Nachrichten, die du freigegeben hast, führen sehr wahrscheinlich zu keinen Problemen. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden bei der Nachricht angezeigt, auf die sie sich beziehen. Reagiere direkt auf LinkedIn auf eine Nachricht. Über diese Verbindung lassen sich keine Reaktionen senden.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die von einer deiner Verbindungen hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Nachricht, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Drücke auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Verfasse die Nachricht für die Kontaktanfrage und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweifte Klammern ein, um den Vornamen der Person einzusetzen. Der Zeichenzähler der Nachricht für die Kontaktanfrage schätzt die Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, mit dem Personen hinzugefügt werden. Wenn du keinen Schlüssel zum Lesen und Bearbeiten hast, folge dem Link **Schlüssel hinzufügen** zu **Einstellungen** und dann zu **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Ab dann sendet sie die Nachrichten während deiner Arbeitszeiten selbstständig. Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast, werden übersprungen. Bei einer Person wird der Versand gestoppt, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut freigibst. Auch „Sorgfältig“ pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsüberprüfung verlangt. Auf der Karte steht der Grund. **Pausieren** und **Stoppen** findest du auf der Karte.

Der Schlüssel startet die Begrüßung für eine Person mit dem Tool `start_linkedin_welcome` und übergibt deren `name` und `linkedin_url`.

## LinkedIn-Sequenzen

Noch nicht auf jeder Machine verfügbar. Wenn die Funktion verfügbar ist, wird die LinkedIn-Begrüßung oben zu einer deiner Sequenzen, einschließlich ihrer Texte, Personen und Freigabe. Eine Sequenz sendet die freigegebenen Schritte selbstständig an jede Person, die du hinzufügst, innerhalb der festgelegten Limits.

Drücke auf der LinkedIn-Karte unter **Verbindungen** bei **LinkedIn-Sequenzen** auf **Neue Sequenz**. Wähle eine von drei Vorlagen:

- **Nachricht an bestehende Verbindungen (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Kontakt aufnehmen oder Nachricht senden, bei Annahme bedanken**: eine Nachricht, wenn ihr bereits verbunden seid. Andernfalls eine Kontaktanfrage mit einer Nachricht und innerhalb einer Stunde nach der Annahme eine Dankesnachricht.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Kontaktanfrage mit optionaler Nachricht oder eine Nachricht. Sie kann an alle Personen gehen, nur an verbundene Personen oder nur an nicht verbundene Personen. Sie wird sofort, einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet. Du kannst Schritte hinzufügen, entfernen und neu anordnen. Füge `first_name`, `name` oder `company` in geschweifte Klammern ein, um die Werte einzusetzen. Personen, für die kein Wert bekannt ist, werden übersprungen. Der Grund steht in der Liste.

Drücke auf **Genehmigen und aktivieren**. Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut freigibst.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profillinks ein, einen pro Zeile. Oder klicke auf **CSV-Datei hochladen** und lade eine CSV-Datei mit je einem Link, Namen und Unternehmen pro Zeile hoch. In der Liste siehst du den Schritt und Status jeder Person. Mit **Stoppen** beendest du die Sequenz für eine Person, mit **Entfernen** nimmst du sie aus der Liste.

Für eine Person wird der Versand gestoppt, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird oder du auf **Stoppen** drückst.

### Limits und Sendezeiten

Die **Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und alle Sequenzen. Antworten im Posteingang zählen ebenfalls dazu:

- Kontaktanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes Tages- und Stundenlimit für neue Personen. Dieses liegt immer unter oder gleich dem Limit des Kontos.

Eine Sequenz wird während ihrer Sendezeiten verschickt. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere Zeiten auswählen. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit sie nicht in Schüben gesendet werden. Auch ein sofort zu sendender Schritt wartet auf die Sendezeiten. Außerhalb dieser Zeiten wird bei einer Person „Wird um 09:00 gesendet“ angezeigt. Bei überschrittenem Limit steht dort „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit von morgen“. Es geht nichts verloren. Jede Sequenz zeigt den nächsten geplanten Versand an.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können Personen mit einem Schlüssel zum Lesen und Bearbeiten hinzufügen. Erstelle einen Schlüssel unter **Einstellungen** und **Apps**, aktiviere ihn in der Sequenz unter **Personen mit deinem API-Schlüssel hinzufügen** und gib die Sequenz erneut frei. Sende anschließend eine Anfrage pro Person:

- `POST` an die Adresse `/mcp` deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Inhalt: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company"}}}`
- `name` und `company` sind optional. Wenn du eine Person zweimal hinzufügst, ändert sich nichts.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. Eine verbundene KI in „Fragen“ kann dieselben beiden Tools verwenden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat** und drücke auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, wähle LinkedIn aus, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Beim ersten Anmelden deiner Machine schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus, gehe zu **Details** und drücke auf **Trennen**. Die Verbindung liest dann keine Nachrichten mehr. Bereits importierte Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben LinkedIn auf **Entfernen** drücken.

## Auf LinkedIn abmelden

Öffne auf LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
