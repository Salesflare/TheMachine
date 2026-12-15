---
title: LinkedIn
area: connections
summary: Lies deine LinkedIn-Nachrichten im angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: e5172dc8dbd27851
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während deiner Wachzeit in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen kommen an. Spam bleibt außen vor.

Im [Posteingang](inbox.md) markiert „**Gelesen**“ die letzte Nachricht, die LinkedIn als gelesen meldet. Die Machine verwendet nur Lesebestätigungen, die LinkedIn bei der normalen Synchronisierung bereitstellt. Wenn LinkedIn keine Lesebestätigung bereitstellt, gibt es keine Markierung „**Gelesen**“.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Kontakte aus deiner Verbindungen-Liste für Personen aktuell, die bereits in deinem Graph sind. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, erscheint das in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Sie findet Personen über den Link zu ihrem Profil oder über Name und Unternehmen. Gibt es kein Unternehmen zum Vergleichen, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite steht auch, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten am Tag und nur tagsüber. Für etwa 3.000 Kontakte braucht sie rund vier Tage. Wenn LinkedIn sich querstellt, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du für eine Aufgabe freigibst. Eine Antwort wird gesendet, sobald du auf „**Senden**“ drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten einen Tab im Hintergrund weiterverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt die Sendevorschau zum öffentlichen Handle des Empfängers oder zeigt „**LinkedIn-Profil**“, falls das Handle unbekannt ist.

Die LinkedIn-Begrüßung unten folgt nach deiner Freigabe der festgelegten Abfolge.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Reaktionen erscheinen bei der jeweiligen Nachricht. Reagiere auf Nachrichten direkt in LinkedIn. Über diese Verbindung können keine Reaktionen gesendet werden.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die von einem deiner Kontakte hinzugefügt werden, ähnlich wie bei einem Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter „**Verbindungen**“ die „**LinkedIn-Begrüßung**“ und drücke auf „**Einrichten**“.
2. Verfasse die Notiz und die beiden Nachrichten. Setze in eines der drei Felder geschweifte Klammern um `first_name`, um den Vornamen der Person einzufügen. Der Zähler für die Notiz schätzt die Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter „**Fügt Personen hinzu**“ den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge unter „**Einstellungen**“ > „**Apps**“ den Anweisungen bei „**Schlüssel hinzufügen**“.
4. Drücke auf „**Genehmigen und aktivieren**“.

Danach sendet sie die Nachrichten in deinen Arbeitszeiten automatisch. Sie überspringt Personen, mit denen du bereits verbunden bist oder an die du bereits eine Einladung gesendet hast. Sie hält bei einer Person an, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut freigibst. Auch „Vorsichtig“ pausiert sie. Das gilt ebenfalls, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Die „**LinkedIn-Begrüßung**“ auf der Karte zeigt dann an, dass du handeln musst, und warum. Auch „**Pausieren**“ und „**Stoppen**“ stehen zur Verfügung.

Der Schlüssel startet sie für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## LinkedIn-Sequenzen

Noch nicht auf jeder Machine verfügbar. Wo die Funktion verfügbar ist, wird die obige LinkedIn-Begrüßung zu einer deiner Sequenzen. Ihre Texte, Personen und Freigabe bleiben erhalten. Eine Sequenz sendet die von dir freigegebenen Schritte automatisch an jede Person, die du hinzufügst, und hält dabei die festgelegten Limits ein.

Öffne auf der LinkedIn-Karte unter „**Verbindungen**“ die „**LinkedIn-Sequenzen**“. Im geschlossenen Zustand wird angezeigt, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Die Ansicht öffnet sich automatisch, wenn eine Sequenz deine Aufmerksamkeit braucht. Ansonsten bleibt sie so, wie du sie verlassen hast.

Drücke auf „**Neue Sequenz**“ und wähle eine von drei Vorlagen:

- „**Bestehende Verbindungen anschreiben (2 Nachrichten)**“: eine Nachricht und später eine zweite.
- „**Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**“: eine Nachricht, wenn ihr bereits verbunden seid, andernfalls eine Verbindungsanfrage mit einer Notiz und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- „**Neue Anmeldungen begrüßen**“: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Er kann an alle gehen, nur an bereits verbundene Personen oder nur an Personen, mit denen du nicht verbunden bist. Er kann sofort gesendet werden, einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Setze `first_name`, `name`, `company` oder `personal_line` in geschweifte Klammern, um sie auszufüllen. Personen, für die ein Wert unbekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke auf „**Genehmigen und aktivieren**“. Die Sequenz wird zuerst gespeichert. Wenn sie sich nicht aktivieren lässt, zeigt das Fenster, was du an der betreffenden Stelle ändern musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` ohne Klammern würde als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du vorher gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut freigibst.

Ein Limit über dem deines Kontos wird nicht akzeptiert. Erhöhe es zuerst über „**Limits**“ auf der LinkedIn-Karte.

Drücke unter „Personen“ auf „**Personen hinzufügen**“ und füge LinkedIn-Profillinks ein, einen pro Zeile. Oder lade über „**CSV-Datei hochladen**“ eine CSV-Datei mit Link, Name und Unternehmen pro Zeile hoch. Bis zu 500 Personen auf einmal. In der Liste siehst du den Schritt und Status jeder Person. Mit „**Stoppen**“ beendest du die Sequenz einer Person, mit „**Entfernen**“ nimmst du sie aus der Liste.

Eine Sequenz für eine Person wird beendet, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird oder du auf „**Stoppen**“ drückst.

### Eine persönliche Zeile

Setze `personal_line` in geschweifte Klammern in eine Einladungsnotiz oder Nachricht, damit jede Person einen individuellen Text erhält. Unter der Notiz zeigt das Fenster an, wie viele Zeichen noch verfügbar sind.

Wer die Person hinzufügt, schreibt auch die Zeile: du selbst, in einer CSV-Datei mit dem Header `link,name,company,personal_line` oder über einen Schlüssel, jeweils für jede Person. Die Texte darum herum gibst du einmal frei. Die Zeile selbst wird wie geschrieben gesendet, ohne separate Freigabe.

Unter „Personen“ werden die Nachrichten für jede Person so angezeigt, wie sie gesendet werden, und die individuelle Zeile ist fett markiert. Zuerst siehst du, wer zuerst eine Zeile braucht, dann, wer als Nächstes dran ist. Weiter unten drückst du auf „**Nachrichten anzeigen**“. Mit „**Zeile bearbeiten**“ kannst du die Zeile bis zum Versand ändern, während die Sequenz weiterläuft. Mit „**Stoppen**“ beendest du die Sequenz für diese Person. Personen ohne Zeile werden übersprungen. Drücke auf „**Zeile schreiben**“, damit es weitergeht. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile ist ein einfacher Text ohne Zeilenumbrüche, höchstens 300 Zeichen lang und ohne Platzhalter oder Links. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns 200-Zeichen-Limit passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

Die „**Limits**“ in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und damit für alle Sequenzen. Antworten im Posteingang zählen ebenfalls:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Es kann nie über dem Limit des Kontos liegen.

Eine Sequenz wird während ihrer Sendezeiten ausgeführt. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere Zeiten auswählen. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit nie zu viele auf einmal gesendet werden. Auch ein Schritt, der sofort gesendet werden soll, wartet auf diese Zeiten. Außerhalb davon wird bei einer Person „Wird um 09:00 gesendet“ angezeigt. Bei einem überschrittenen Limit steht dort „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit für morgen“. Es wird nichts verworfen. Bei jeder Sequenz wird der nächste geplante Versand angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können mit einem Schlüssel mit Lese- und Bearbeitungszugriff Personen hinzufügen. Erstelle einen Schlüssel unter „**Einstellungen**“ > „**Apps**“, aktiviere ihn in der Sequenz unter „Personen mit deinem API-Schlüssel hinzufügen“ und gib die Sequenz erneut frei. Sende dann pro Person eine Anfrage:

- `POST` an die Adresse `/mcp` deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn es in den Texten nicht verwendet wird. Wenn es verwendet wird, werden Personen ohne den Wert übersprungen, und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts, auch nicht ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, werden nicht mitgezählt. Danach zeigt die Antwort an, wann du wieder Personen hinzufügen kannst.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück und `needs_personal_line` die jeweilige Sequenz, wenn ihre Texte den Platzhalter verwenden. Eine verbundene KI in Ask kann dieselben beiden Tools verwenden.

## Verbinden

1. Öffne im Dashboard „**Verbindungen**“, dann „**Chat**“, und wähle LinkedIn aus.
2. Wähle „**Arbeit**“ (mit dem zugehörigen Unternehmen) oder „**Privat**“ und drücke auf „**Verbinden**“.
3. Drücke auf „Bei LinkedIn anmelden“ und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne „Weitere Quellen“, wähle LinkedIn aus und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann auf „**Verbinden**“. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser eingerichtet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn nach einem Code fragt

Wenn deine Machine sich zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter „**Code**“ ein und drücke auf „**Anmelden**“. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf „**Erneut versuchen**“. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne unter „**Verbindungen**“ LinkedIn, dann „**Details**“ und drücke auf „**Trennen**“. Die Machine liest dann keine Nachrichten mehr. Bereits übernommene Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben LinkedIn auf „**Entfernen**“ drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“ > „Anmelden und Sicherheit“ > „Wo du angemeldet bist“ und melde die Sitzung des Browsers deiner Machine ab.
