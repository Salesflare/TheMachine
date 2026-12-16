---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: d1de85cbbf8f6f49
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden angezeigt. Spam bleibt außen vor.

Wenn deine Machine zuerst über [Android-Benachrichtigungen](android.md) von einer LinkedIn-Nachricht erfährt, kann sie LinkedIn während deiner Wachzeiten früher überprüfen. Pro Verbindung führt sie höchstens alle fünf Minuten eine zusätzliche Prüfung durch. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf noch einmal. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) zeigt **Gelesen** an, welche letzte Nachricht LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung teilt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen aktuell, die bereits in deinem Graph sind. Dafür verwendet sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Ändert sich der Titel oder das Unternehmen einer Person, steht es in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Überschrift des Profils, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Sie findet Personen über den Link zu ihrem Profil oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf ihrer Seite siehst du auch, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, im Abstand von einigen Minuten, einige Dutzend Seiten pro Tag und nur tagsüber. Rund 3.000 Verbindungen brauchen etwa vier Tage. Wenn LinkedIn den Zugriff einschränkt, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe freigibst. Eine Antwort wird gesendet, sobald du auf **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Die Antworten werden der Reihe nach im angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, kann sie für Antworten einen Tab im Hintergrund weiterverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, überprüft deine Machine, ob sie gesendet wurde, ohne sie noch einmal zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt die Sendevorschau zum öffentlichen Handle der empfangenden Person. Ist das Handle unbekannt, zeigt sie **LinkedIn-Profil** an.

Die LinkedIn-Begrüßung weiter unten folgt nach deiner Freigabe der festgelegten Abfolge.

LinkedIn bietet keine offizielle Möglichkeit, das zu tun. Lesen und gelegentliche, von dir freigegebene Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisierter Versand kann dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Nachricht angezeigt. Fahre mit der Maus über eine Nachricht oder halte sie gedrückt, um mit deinem verknüpften LinkedIn-Konto zu reagieren. Wähle dasselbe Emoji erneut, um es zu entfernen.

## LinkedIn-Begrüßung

Noch nicht auf allen Machines verfügbar. Sie begrüßt Personen, die von einer deiner Verbindungen hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Begrüßung** und drücke auf **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Setze in eines der drei Felder `first_name` in geschweifte Klammern, damit der Vorname der Person eingefügt wird. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Limit für Einladungen fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, mit dem Personen hinzugefügt werden. Wenn du keinen Schlüssel für Lesen & Bearbeiten hast, folge **Schlüssel hinzufügen** zu **Einstellungen** und **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Danach sendet sie die Nachrichten während deiner Arbeitszeiten automatisch. Personen, mit denen du bereits verbunden bist oder an die du schon eine Einladung gesendet hast, werden übersprungen. Bei einer Person hält sie an, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht erscheint unter „Aktivität“.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut freigibst. Auch bei einem Problem pausiert sie. Das gilt ebenfalls, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt: Auf der Karte zeigt **LinkedIn-Begrüßung** dann an, dass sie dich braucht, und warum. Dort gibt es auch **Pausieren** und **Stoppen**.

Der Schlüssel startet sie für eine Person mit dem Tool `start_linkedin_welcome` und übermittelt deren `name` und `linkedin_url`.

## LinkedIn-Sequenzen

Noch nicht auf allen Machines verfügbar. Wo die Funktion verfügbar ist, wird die LinkedIn-Begrüßung oben zu einer deiner Sequenzen. Die Texte, Personen und Freigaben bleiben dabei erhalten. Eine Sequenz sendet die freigegebenen Schritte automatisch an jede Person, die du hinzufügst, und hält sich an die festgelegten Limits.

Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Sequenzen**. Im geschlossenen Zustand siehst du, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Der Bereich öffnet sich automatisch, wenn eine Sequenz dich braucht. Sonst bleibt er so, wie du ihn zuletzt verlassen hast.

Drücke auf **Neue Sequenz** und wähle eine von drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht, dann etwas später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Ein Schritt **Nachricht oder Einladung** enthält einen Text: An eine Person, mit der du verbunden bist, wird er als Nachricht gesendet. An alle anderen wird er als Notiz zur Verbindungsanfrage gesendet. Der Zähler darunter zeigt daher an, wie viel Platz für die Notiz bleibt. Beim Senden wird entschieden, welche Variante verwendet wird. Wer sich während der Wartezeit mit dir verbunden hat, erhält die Nachricht.

Ein Schritt nach der Annahme folgt automatisch auf die Annahme. Bei jedem anderen Schritt kannst du festlegen, ob er an beliebige Personen, nur an verbundene oder nur an nicht verbundene Personen gesendet wird. Er kann sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Setze `first_name`, `name`, `company` oder `personal_line` in geschweifte Klammern, um die entsprechenden Angaben einzufügen. Personen, für die eine Angabe nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke auf **Genehmigen und aktivieren**. Die Änderungen werden zuerst gespeichert. Wenn etwas die Aktivierung verhindert, zeigt das Fenster an, was du an der betreffenden Stelle korrigieren musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` ohne Klammern würde als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut freigibst.

Ein Limit, das über dem Limit deines Kontos liegt, wird nicht akzeptiert. Erhöhe es zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge Links zu LinkedIn-Profilen ein, einen pro Zeile. Du kannst stattdessen auch eine **CSV-Datei hochladen**, in der pro Zeile ein Link, Name und Unternehmen steht. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste siehst du den jeweiligen Schritt und Status. **Stoppen** beendet die Sequenz für eine Person, **Entfernen** nimmt sie aus der Liste.

In der Liste steht, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht erfüllt war, zum Beispiel „Schritt 1 übersprungen: keine Verbindung“. Es wurde dann nichts gesendet. Bei einer Person, für deren Nachrichten eine persönliche Zeile nötig ist, die aber noch keine hat, erscheint sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird**.

Eine Person wird nicht weiter kontaktiert, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du auf **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn eine Person übersprungen wurde, weil ihr Profil einen anderen Namen hat, füge sie mit dem Namen aus ihrem Profil erneut hinzu. Sie macht dort weiter, wo sie aufgehört hat. Bereits gesendete Nachrichten werden nicht erneut gesendet.

### Eine persönliche Zeile

Setze `personal_line` in geschweifte Klammern in einer Einladungsnotiz oder Nachricht, um für jede Person einen eigenen Text einzufügen. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür noch übrig sind.

Die Person, die jemanden hinzufügt, schreibt auch die persönliche Zeile: du, in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line`, oder ein Schlüssel, zusammen mit den Angaben für jede Person. Die übrigen Texte gibst du einmal frei. Die persönliche Zeile selbst wird so gesendet, wie sie geschrieben wurde, ohne separate Freigabe.

Unter **Personen** siehst du die Nachrichten jeder Person so, wie sie gesendet werden, mit der persönlichen Zeile fett markiert: zuerst die Person, für die eine Zeile gebraucht wird, dann die nächste. Scrolle nach unten und drücke auf **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du sie ändern, bis sie gesendet wird. Die Sequenz läuft dabei weiter. **Stoppen** beendet sie für diese Person. Personen ohne Zeile werden übersprungen. Drücke auf **Zeile schreiben**, damit sie weitermachen. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine persönliche Zeile besteht aus einer einzigen Zeile mit reinem Text und darf höchstens 300 Zeichen haben. Sie darf keine Platzhalter oder Links enthalten. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Limit von 200 Zeichen passen. Das wird beim Hinzufügen überprüft.

### Limits und Sendezeiten

**Limits** in der Sequenzenliste gelten für dein gesamtes LinkedIn-Konto und damit für alle Sequenzen. Antworten aus dem Posteingang zählen ebenfalls mit:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Für jede Sequenz gilt außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Es kann nie über dem Limit des Kontos liegen.

Eine Sequenz sendet innerhalb ihrer Sendezeiten. Standardmäßig sind das deine Arbeitszeiten, du kannst aber auch andere Zeiten auswählen. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit nie mehrere auf einmal gesendet werden. Auch ein Schritt, der sofort gesendet werden soll, wartet auf die Sendezeiten. Außerhalb dieser Zeiten wird bei einer Person „Wird um 09:00 gesendet“ angezeigt. Ist ein Limit erreicht, steht bei einer Person „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit von morgen“. Es wird nichts verworfen. Für jede Sequenz wird der nächste geplante Sendezeitpunkt angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können Personen mit einem Schlüssel für Lesen & Bearbeiten hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel für Lesen & Bearbeiten erstellt, der nach der Sequenz benannt ist, ein Jahr gültig bleibt und ausgewählt ist. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Speichere die Änderungen oder gib die Sequenz erneut frei, wenn sie aktiv ist. Ein Schlüssel, den du unter **Einstellungen** und **Apps** erstellt hast, erscheint ebenfalls in derselben Liste. Sende dann eine Anfrage pro Person:

- `POST` an die Adresse `/mcp` deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Inhalt: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte den Platzhalter nicht verwenden. Wenn sie ihn verwenden, wird eine Person ohne den entsprechenden Wert übersprungen und die Antwort weist darauf hin.
- Wenn du jemanden zweimal hinzufügst, ändert sich nichts. Das gilt auch für die persönliche Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht mit. Bei mehr als 500 Personen gibt die Antwort an, wann du wieder Personen hinzufügen kannst.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. Für eine Sequenz, deren Texte `needs_personal_line` verwenden, wird dieser Wert ebenfalls zurückgegeben. Eine verbundene KI in Ask kann dieselben beiden Tools verwenden. KIs, die mit Lesen & Bearbeiten verbunden sind, zum Beispiel ChatGPT oder Claude, werden ebenfalls unter **Wer Personen hinzufügen kann** angezeigt. Wenn du sie auswählst, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem Unternehmen) oder **Privat** und drücke auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, dann LinkedIn, melde dich an, wenn du dazu aufgefordert wirst, und drücke auf **Verbinden**. Auf deinem eigenen Computer kannst du dasselbe in einem Terminal mit `assistant connect linkedin` tun.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, dann LinkedIn und **Details**. Drücke anschließend auf **Trennen**. Deine Machine hört dann auf, Nachrichten zu lesen. Bereits übernommene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Auf LinkedIn abmelden

Öffne LinkedIn und gehe zu „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung im Browser deiner Machine ab.
