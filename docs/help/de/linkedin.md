---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen, angemeldeten Browser deiner Machine. Antworten werden erst gesendet, wenn du sie genehmigst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 43ca56f62af73100
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie ab und zu während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in Unterhaltungen, die du archiviert hast, und Nachrichtenanfragen kommen an. Spam bleibt außen vor.

Wenn deine Machine zuerst über [Android-Benachrichtigungen](android.md) eine LinkedIn-Nachricht erhält, kann sie während deiner Wachzeiten früher bei LinkedIn nachsehen. Pro Verbindung prüft sie höchstens einmal alle fünf Minuten zusätzlich. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf noch einmal. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der normalen Synchronisierung bereitstellt. Gibt LinkedIn keine Lesebestätigung weiter, erscheint keine Markierung **Gelesen**.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, sofern diese Personen bereits in deinem Graph sind. Dafür nutzt sie deine Verbindungsliste. Sie öffnet keine Profile und fügt keine Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, erscheint das in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, war Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, etwa „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Deine Machine findet Personen über den Profil-Link oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, der nur bei einer Person in deinem Graph vorkommt. Auf der Profilseite steht auch, seit wann ihr verbunden seid.

Deine Machine liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten am Tag und nur tagsüber. Bei etwa 3.000 Verbindungen dauert es ungefähr vier Tage. Wenn LinkedIn den Zugriff einschränkt, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe genehmigst. Eine Antwort wird gesendet, sobald du auf **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Die Antworten werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten einen Tab im Hintergrund wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verlinkt die Sendevorschau zum öffentlichen Handle des Empfängers. Ist das Handle unbekannt, wird **LinkedIn-Profil** angezeigt.

Die LinkedIn-Begrüßung weiter unten folgt ihrem eigenen Zeitplan, sobald du ihre Texte genehmigt hast.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir genehmigte Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann zur Sperrung eines Kontos führen.

Reaktionen erscheinen bei der Nachricht, auf die sie sich beziehen. Zeig mit der Maus auf eine Nachricht oder halte sie gedrückt, um über dein verknüpftes LinkedIn-Konto zu reagieren. Wähle dasselbe Emoji noch einmal aus, um die Reaktion zu entfernen.

## LinkedIn-Begrüßung

Die Vorlage **Neue Anmeldungen begrüßen** in LinkedIn-Sequenzen begrüßt Personen, die eine deiner Verbindungen hinzufügt. Das funktioniert ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

Richte sie mit **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** ein. Wenn Sequenzen deaktiviert sind, kannst du die eigenständige Begrüßung verwenden:

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** die **LinkedIn-Begrüßung** und drücke auf **Einrichten**.
2. Schreib die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweiften Klammern ein, damit der Vorname der Person eingesetzt wird. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Limit für Einladungen fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge unter **Einstellungen**, **Apps** dem Hinweis **Schlüssel hinzufügen**.
4. Drücke auf **Genehmigen und aktivieren**.

Ab dann werden die Nachrichten während deiner Arbeitszeiten automatisch gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast. Außerdem hält sie bei einer Person an, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht erscheint unter „Aktivität“.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut genehmigst. Vorsicht pausiert sie ebenfalls. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Dann steht auf der Karte unter **LinkedIn-Begrüßung**, dass deine Aufmerksamkeit nötig ist, und warum. **Pausieren** und **Stoppen** sind ebenfalls verfügbar.

Der Schlüssel startet die Begrüßung für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## LinkedIn-Sequenzen

LinkedIn-Sequenzen sind verfügbar, sobald du LinkedIn verbindest. Jede neue Sequenz bleibt ausgeschaltet, bis du sie genehmigst. Wenn du die Begrüßung bereits eingerichtet hast, bleiben ihre Texte, Personen und Genehmigung erhalten.

Öffne auf der LinkedIn-Karte unter **Verbindungen** die **LinkedIn-Sequenzen**. Im geschlossenen Zustand wird angezeigt, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Die Ansicht öffnet sich automatisch, wenn eine Sequenz deine Aufmerksamkeit braucht. Ansonsten bleibt sie so, wie du sie verlassen hast.

Drücke auf **Neue Sequenz** und wähle eine von drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist entweder eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Ein Schritt vom Typ **Nachricht oder Einladung** hat einen Text: An Personen, mit denen du verbunden bist, wird er als Nachricht gesendet, an alle anderen als Notiz zur Verbindungsanfrage. Der Zähler darunter zeigt daher, wie viel Platz für die Notiz ist. Welche Variante gesendet wird, entscheidet sich beim Senden. Wer sich währenddessen mit dir verbunden hat, erhält die Nachricht.

Ein Schritt nach der Annahme folgt direkt auf die Verbindungsannahme. Bei jedem anderen Schritt kannst du festlegen, dass er an alle Personen geht, nur an verbundene oder nur an nicht verbundene Personen. Er kann sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Füge `first_name`, `name`, `company` oder `personal_line` in geschweiften Klammern ein, um sie auszufüllen. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke auf **Genehmigen und aktivieren**. Zuerst wird gespeichert. Wenn etwas die Aktivierung verhindert, zeigt das Fenster an der betreffenden Stelle, was du ändern musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` würde ohne Klammern als Wort versendet und wird deshalb nicht akzeptiert. Wenn du das Fenster bei ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut genehmigst.

Ein Limit über dem deines Kontos wird nicht akzeptiert. Erhöhe es zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profil-Links ein, einen pro Zeile, oder nutze **CSV-Datei hochladen** mit einem Link, Namen und Unternehmen pro Zeile. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste siehst du den jeweiligen Schritt und Status. Mit **Stoppen** beendest du die Sequenz einer Person, mit **Entfernen** nimmst du sie aus der Liste.

In der Liste steht, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht erfüllt war, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Für diesen Schritt wurde nichts gesendet. Bei Personen, deren Nachrichten eine persönliche Zeile benötigen, für die aber keine angegeben wurde, erscheint sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird**.

Eine Sequenz für eine Person endet, wenn sie dir schreibt, bereits eingeladen wurde, das Profil nicht gefunden wird, das Profil einen anderen Namen hat oder du auf **Stoppen** drückst.

Eine Kurzform eines Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn die Sequenz angehalten wurde, weil das Profil einen anderen Namen hat, füge die Person mit dem Namen aus ihrem Profil erneut hinzu. Sie macht dort weiter, wo sie angehalten wurde. Bereits gesendete Nachrichten werden nicht noch einmal gesendet.

### Eine persönliche Zeile

Füge `personal_line` in geschweiften Klammern in einer Einladungsnotiz oder Nachricht ein, um jeder Person etwas anderes zu schreiben. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür übrig sind.

Die Person, die jemanden hinzufügt, schreibt auch die Zeile: du selbst, in einer CSV-Datei mit dem Header `link,name,company,personal_line` oder über einen Schlüssel für jede Person. Die Texte darum herum genehmigst du einmal. Die Zeile selbst wird genau so gesendet, wie sie geschrieben wurde, ohne separate Genehmigung.

Unter **Personen** siehst du die Nachrichten jeder Person so, wie sie gesendet werden, einschließlich ihrer Zeile in Fettdruck. Zuerst siehst du die Personen, die eine Zeile benötigen, dann die übrigen. Drücke weiter unten auf **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du sie ändern, bis sie gesendet wird. Die Sequenz läuft weiter. Mit **Stoppen** wird sie für diese Person beendet. Personen ohne Zeile werden übersprungen. Drücke auf **Zeile schreiben**, damit sie fortfahren. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile besteht aus einfachem Text in einer einzigen Zeile, umfasst höchstens 300 Zeichen und enthält keine Platzhalter oder Links. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Limit von 200 Zeichen passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

**Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und damit für alle Sequenzen. Antworten im Posteingang werden mitgezählt:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen, das nie über dem Limit des Kontos liegt.

Eine Sequenz wird während ihrer Sendezeiten ausgeführt. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere Zeiten auswählen. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit nie mehrere auf einmal gesendet werden. Auch ein Schritt, der sofort gesendet werden soll, wartet bis zu diesen Zeiten. Außerhalb der Sendezeiten wird bei einer Person „Wird um 09:00 gesendet“ angezeigt. Bei einem überschrittenen Limit steht dort „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit für morgen“. Es geht nichts verloren. Jede Sequenz zeigt den nächsten geplanten Sendezeitpunkt an.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können Personen mit einem Schlüssel mit Lese- und Bearbeitungszugriff hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist, ein Jahr lang gültig ist und ausgewählt wird. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Speichere die Änderungen oder genehmige die Sequenz erneut, falls sie aktiv ist. Ein Schlüssel, den du unter **Einstellungen**, **Apps** erstellt hast, erscheint ebenfalls in dieser Liste. Sende dann eine Anfrage pro Person:

- `POST` an die Adresse `/mcp` deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn sie es verwenden, wird eine Person ohne diesen Wert übersprungen und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts, auch nicht ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, werden nicht mitgezählt. Danach zeigt die Antwort an, wann es wieder möglich ist.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. `needs_personal_line` gibt den Namen einer Sequenz zurück, deren Texte den Platzhalter verwenden. Eine verbundene KI kann in „Ask“ dieselben beiden Tools verwenden. KIs mit Lese- und Bearbeitungszugriff, etwa ChatGPT oder Claude, erscheinen ebenfalls unter **Wer Personen hinzufügen kann**. Wenn sie ausgewählt sind, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem dazugehörigen Unternehmen) oder **Privat** und drücke auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Gehe zu **Weitere Quellen**, öffne LinkedIn, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Entfernen

- Im Dashboard: Öffne **Verbindungen**, dann LinkedIn und **Details**, und drücke auf **Trennen**. LinkedIn wird dann nicht mehr gelesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben LinkedIn auf **Entfernen** drücken.

## Bei LinkedIn abmelden

Öffne bei LinkedIn „Einstellungen“, „Anmelden und Sicherheit“, „Wo du angemeldet bist“ und melde die Sitzung des Browsers deiner Machine ab.
