---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen angemeldeten Browser deiner Machine. Antworten werden erst gesendet, wenn du sie genehmigst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 872f6de61a76c8b5
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen kommen an. Spam bleibt außen vor.

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der normalen Synchronisierung übermittelt. Gibt LinkedIn keine Lesebestätigung weiter, erscheint auch keine Markierung **Gelesen**.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Kontakte auf dem neuesten Stand, wenn diese Personen bereits in deinem Graph sind. Dafür verwendet sie deine Kontaktliste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Ändert sich der Titel oder das Unternehmen einer Person, steht das in ihrer Chronik, zum Beispiel „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und ist nie ein Slogan. Sie findet Personen über den Link zu ihrem Profil oder über Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person steht auch, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, ein paar Dutzend Seiten am Tag und nur tagsüber. Rund 3.000 Kontakte dauern etwa vier Tage. Wenn LinkedIn es nicht zulässt, hört sie bis zum nächsten Tag auf.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe genehmigst. Eine Antwort wird gesendet, wenn du **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, kann sie Antworten im Hintergrund über einen wiederverwendeten Tab senden. Bestätigt LinkedIn eine Antwort nicht, prüft deine Machine nach, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verweist die Sendevorschau auf den öffentlichen Handle des Empfängers oder zeigt **LinkedIn-Profil** an, falls der Handle unbekannt ist.

Die LinkedIn-Begrüßung weiter unten folgt nach der Genehmigung ihrer Texte einem eigenen Zeitplan.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir genehmigte Nachricht sind sehr wahrscheinlich unproblematisch. Massenhaftes oder automatisiertes Senden kann jedoch dazu führen, dass ein Konto gesperrt wird.

Reaktionen erscheinen bei der Nachricht, auf die sie sich beziehen. Reagiere direkt auf LinkedIn auf eine Nachricht. Über diese Verbindung lassen sich keine Reaktionen senden.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die von einem deiner Kontakte hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** die **LinkedIn-Begrüßung** und drücke **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Setze in einem der drei Felder `first_name` in geschweifte Klammern, um den Vornamen der Person einzufügen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge **Schlüssel hinzufügen** zu **Einstellungen** > **Apps**.
4. Drücke **Genehmigen und aktivieren**.

Danach sendet sie die Nachrichten während deiner Arbeitszeiten automatisch. Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast, werden übersprungen. Sie hört bei einer Person auf, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut genehmigst. Auch „Vorsicht“ pausiert sie. Dasselbe passiert, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht dann bei **LinkedIn-Begrüßung**, dass sie dich braucht, und warum. **Pausieren** und **Stoppen** sind ebenfalls verfügbar.

Der Schlüssel startet sie für eine Person mit dem Tool `start_linkedin_welcome` und übermittelt deren `name` und `linkedin_url`.

## LinkedIn-Sequenzen

Noch nicht auf jeder Machine verfügbar. Wenn sie verfügbar sind, wird die obige LinkedIn-Begrüßung zu einer deiner Sequenzen. Ihre Texte, Personen und Genehmigung bleiben dabei erhalten. Eine Sequenz sendet jeder Person, die du hinzufügst, automatisch die von dir genehmigten Schritte, innerhalb der festgelegten Limits.

Öffne auf der LinkedIn-Karte unter **Verbindungen** die **LinkedIn-Sequenzen**. Wenn die Ansicht geschlossen ist, zeigt sie an, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Sie öffnet sich automatisch, wenn eine Sequenz dich braucht. Ansonsten bleibt sie so, wie du sie verlassen hast.

Drücke **Neue Sequenz** und wähle eine von drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Kontaktanfrage mit optionaler Notiz oder eine Nachricht. Ein Schritt **Nachricht oder Einladung** hat einen Text: An eine Person, mit der du verbunden bist, wird er als Nachricht gesendet. An alle anderen geht er als Notiz zur Kontaktanfrage. Der Zähler darunter zeigt deshalb an, wie viel Platz für die Notiz bleibt. Welche Variante gesendet wird, entscheidet sich beim Senden. Wer sich in der Zwischenzeit mit dir verbunden hat, bekommt die Nachricht.

Ein Schritt nach der Annahme folgt ganz natürlich darauf. Jeder andere Schritt kann an alle Personen gehen, nur an verbundene oder nur an nicht verbundene Personen. Er kann sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Setze `first_name`, `name`, `company` oder `personal_line` in geschweifte Klammern, um die entsprechenden Werte einzufügen. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund steht in der Liste.

Drücke **Genehmigen und aktivieren**. Die Änderungen werden zuerst gespeichert. Falls etwas die Aktivierung verhindert, zeigt das Fenster an der betreffenden Stelle, was du ändern musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` würde ohne sie als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut genehmigst.

Ein Limit, das über dem Limit deines Kontos liegt, wird nicht akzeptiert. Erhöhe es zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge Links zu LinkedIn-Profilen ein, einen pro Zeile. Oder wähle **CSV-Datei hochladen** und lade eine Datei mit einem Link, Namen und Unternehmen pro Zeile hoch. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste stehen der jeweilige Schritt und Status. Mit **Stoppen** beendest du die Sequenz für eine Person, mit **Entfernen** nimmst du sie aus der Liste.

In der Liste steht, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht zutraf, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Dafür wurde nichts gesendet. Bei einer hinzugefügten Person, für deren Nachrichten eine persönliche Zeile nötig ist, erscheint sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird**.

Eine Sequenz für eine Person wird beendet, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn eine Sequenz pausiert wurde, weil das Profil einen anderen Namen hat, füge die Person mit dem Namen aus ihrem Profil erneut hinzu. Sie macht dort weiter, wo sie aufgehört hat. Bereits gesendete Nachrichten werden nicht noch einmal gesendet.

### Eine persönliche Zeile

Setze `personal_line` in geschweifte Klammern in eine Einladungsnotiz oder Nachricht, um für jede Person einen eigenen Text einzufügen. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür übrig sind.

Wer die Person hinzufügt, schreibt auch die Zeile: du selbst, in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line`, oder über einen Schlüssel, jeweils für jede Person. Die Texte darum herum genehmigst du einmal. Die Zeile selbst wird genau so gesendet, wie sie geschrieben wurde, ohne separate Genehmigung.

Unter **Personen** werden die Nachrichten jeder Person so angezeigt, wie sie gesendet werden, einschließlich ihrer fett markierten Zeile. Die Liste zeigt zuerst, wer eine Zeile braucht, dann, wer als Nächstes ansteht. Scrolle weiter nach unten und drücke **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du die Zeile ändern, bis sie gesendet wird. Die Sequenz läuft dabei weiter. Mit **Stoppen** beendest du die Sequenz für diese Person. Personen ohne Zeile werden übersprungen. Drücke **Zeile schreiben**, damit sie weitermachen. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile besteht aus einer einzigen Zeile mit einfachem Text und darf bis zu 300 Zeichen lang sein. Sie darf keine Platzhalter oder Links enthalten. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Begrenzung von 200 Zeichen passen. Das wird beim Hinzufügen überprüft.

### Limits und Sendezeiten

Die **Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und damit für alle Sequenzen. Antworten aus dem Posteingang zählen ebenfalls dazu:

- Kontaktanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes Tages- und Stundenlimit für neue Personen. Es kann nie über dem Limit des Kontos liegen.

Eine Sequenz wird während ihrer Sendezeiten gesendet. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere Zeiten festlegen. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit nie mehrere auf einmal gesendet werden. Auch ein Schritt, der sofort gesendet werden soll, wartet bis zu diesen Zeiten. Außerhalb davon steht bei einer Person „Wird um 09:00 gesendet“. Ist ein Limit erreicht, steht dort „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit von morgen“. Es wird nichts verworfen. Jede Sequenz zeigt den nächsten geplanten Sendezeitpunkt.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können mit einem Schlüssel mit Lese- und Bearbeitungszugriff Personen hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist, ein Jahr lang gilt und aktiviert ist. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Speichere die Änderungen oder genehmige die Sequenz erneut, wenn sie aktiv ist. Ein Schlüssel, den du unter **Einstellungen** > **Apps** erstellt hast, wird ebenfalls in derselben Liste angezeigt. Sende anschließend eine Anfrage pro Person:

- `POST` an die `/mcp`-Adresse deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Inhalt: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn sie es verwenden, werden Personen ohne diesen Wert übersprungen und die Antwort erklärt den Grund.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts, auch nicht ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Danach steht in der Antwort, wann du wieder Personen hinzufügen kannst.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. `needs_personal_line` wird für eine Sequenz zurückgegeben, deren Texte den Wert verwenden. Eine verbundene KI in Ask kann dieselben beiden Tools verwenden. KIs, die mit Lese- und Bearbeitungszugriff verbunden sind, zum Beispiel ChatGPT oder Claude, erscheinen ebenfalls unter **Wer Personen hinzufügen kann**. Wenn sie aktiviert sind, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann **Verbinden**.
3. Drücke **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Gehe zu **Weitere Quellen**, öffne LinkedIn und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn häufig einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke **Erneut versuchen**. Wenn LinkedIn eine Prüfung anzeigt, ob du ein Roboter bist, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und gehe zu **Details** > **Trennen**. Dann hört die Verbindung auf zu lesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## Bei LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“ > „Anmelden und Sicherheit“ > „Wo du angemeldet bist“ und melde die Sitzung im Browser deiner Machine ab.
