---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen Browser deiner Machine, in dem du angemeldet bist. Antworten werden erst gesendet, wenn du sie genehmigst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 36d0692b0a6698c9
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie hin und wieder während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen kommen an. Spam bleibt außen vor.

Wenn deine Machine eine LinkedIn-Nachricht zuerst über [Android-Benachrichtigungen](android.md) erhält, kann sie LinkedIn während deiner Wachzeiten früher prüfen. Pro Verbindung prüft sie höchstens einmal zusätzlich alle fünf Minuten. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf erneut. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn ihr bei der üblichen Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung teilt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Außerdem hält deine Machine die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, und zwar für Personen, die bereits in deinem Graph sind und in deiner Verbindungen-Liste stehen. Sie öffnet deren Profile nicht und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, wird das in ihrem Verlauf angezeigt, etwa „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und ist nie ein Slogan. Deine Machine findet die Person über den Profillink oder über Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person wird auch angezeigt, seit wann ihr verbunden seid.

Deine Machine liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten pro Tag und nur tagsüber. Etwa 3.000 Verbindungen dauern ungefähr vier Tage. Wenn LinkedIn blockiert, macht deine Machine bis zum nächsten Tag nicht weiter.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe genehmigst. Eine Antwort wird gesendet, sobald du **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach über den Browser deiner Machine gesendet, in dem du angemeldet bist. Während deine Machine ältere Nachrichten liest, kann sie zum Antworten einen Tab im Hintergrund wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt die Sendevorschau zum öffentlichen Handle des Empfängers oder zeigt **LinkedIn-Profil** an, wenn das Handle unbekannt ist.

Die folgende LinkedIn-Begrüßung folgt ihrem eigenen Zeitplan, nachdem du ihre Texte genehmigt hast.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir genehmigte Nachrichten führen sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann jedoch dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Nachricht angezeigt. Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um von deinem verknüpften LinkedIn-Konto aus zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Die Funktion begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Begrüßung** und drücke **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Setze in eines der drei Felder geschweifte Klammern um `first_name`, um den Vornamen der Person einzufügen. Der Zähler für die Notiz schätzt die Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge in **Einstellungen** unter **Apps** den Schritten bei **Schlüssel hinzufügen**.
4. Drücke **Genehmigen und aktivieren**.

Ab dann werden diese Nachrichten automatisch während deiner Arbeitszeiten gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder die du bereits eingeladen hast, und hält bei einer Person an, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird in der Aktivität angezeigt.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du ihn erneut genehmigst. Auch wenn du vorsichtig bist, LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt, wird sie pausiert. **LinkedIn-Begrüßung** auf der Karte zeigt dann an, dass deine Aufmerksamkeit nötig ist, und warum. **Pausieren** und **Stoppen** sind ebenfalls verfügbar.

Der Schlüssel startet die Funktion für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dieser Person `name` und `linkedin_url`.

## LinkedIn-Sequenzen

Noch nicht auf jeder Machine verfügbar. Wenn die Funktion verfügbar ist, wird die obige LinkedIn-Begrüßung zu einer deiner Sequenzen. Ihre Texte, Personen und Genehmigungen bleiben erhalten. Eine Sequenz sendet die von dir genehmigten Schritte automatisch an jede Person, die du hinzufügst, innerhalb der festgelegten Limits.

Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Sequenzen**. Im geschlossenen Zustand siehst du, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Der Bereich öffnet sich automatisch, wenn eine Sequenz deine Aufmerksamkeit braucht. Andernfalls bleibt er so, wie du ihn verlassen hast.

Drücke **Neue Sequenz** und wähle eine von drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Ein Schritt **Nachricht oder Einladung** enthält einen Text. Er wird als Nachricht an Personen gesendet, mit denen du verbunden bist, und als Notiz zur Verbindungsanfrage an alle anderen. Der Zähler darunter zeigt deshalb an, wie viel Platz für die Notiz bleibt. Welche Variante gesendet wird, entscheidet sich beim Senden: Wer sich während der Wartezeit mit dir verbunden hat, erhält die Nachricht.

Ein Schritt nach der Annahme folgt ganz natürlich darauf. Jeder andere Schritt kann an beliebige Personen, nur an verbundene Personen oder nur an Personen gesendet werden, mit denen du nicht verbunden bist. Er kann sofort, einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Setze geschweifte Klammern um `first_name`, `name`, `company` oder `personal_line`, um diese Werte einzufügen. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke **Genehmigen und aktivieren**. Die Sequenz wird zuerst gespeichert. Wenn etwas die Aktivierung verhindert, zeigt das Fenster am betreffenden Feld an, was du ändern musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` würde sonst als dieses Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut genehmigst.

Ein Limit, das über dem deines Kontos liegt, wird nicht akzeptiert. Erhöhe es zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profillinks ein, einen pro Zeile. Oder drücke **CSV-Datei hochladen**, um eine Datei mit Link, Name und Unternehmen pro Zeile hochzuladen. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste siehst du für jede Person den Schritt und Status. **Stoppen** beendet die Sequenz für eine Person, **Entfernen** nimmt sie aus der Liste.

In der Liste steht, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht erfüllt war, etwa „Schritt 1 übersprungen: nicht verbunden“. Dafür wurde nichts gesendet. Bei Personen, für deren Nachrichten eine persönliche Zeile nötig ist, die aber keine haben, wird sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird** angezeigt.

Eine Person wird aus der Sequenz genommen, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn eine Person angehalten wurde, weil ihr Profil einen anderen Namen hat, füge sie mit dem Namen aus ihrem Profil erneut hinzu. Sie macht dort weiter, wo sie angehalten wurde, und bereits gesendete Nachrichten werden nicht erneut gesendet.

### Eine persönliche Zeile

Setze in einer Einladungsnotiz oder Nachricht geschweifte Klammern um `personal_line`, um für jede Person etwas anderes zu schreiben. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür noch übrig sind.

Wer die Person hinzufügt, schreibt die Zeile: Du kannst sie in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line` angeben. Auch ein Schlüssel kann sie für jede Person übermitteln. Du genehmigst die Texte darum herum einmal. Die Zeile selbst wird genau so gesendet, wie sie geschrieben wurde, ohne separate Genehmigung.

Unter **Personen** werden die Nachrichten jeder Person so angezeigt, wie sie gesendet werden, einschließlich der fett markierten persönlichen Zeile. Angezeigt wird zuerst, wer eine Zeile braucht, und dann, wer als Nächstes kommt. Drücke weiter unten auf **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du die Zeile ändern, bis sie gesendet wurde. Die Sequenz läuft dabei weiter. **Stoppen** beendet sie für diese Person. Personen ohne Zeile werden übersprungen. Drücke **Zeile schreiben**, damit sie weitermachen. In der Aktivität siehst du, was gesendet wurde.

Eine Zeile muss aus einer Zeile Klartext bestehen, darf höchstens 300 Zeichen lang sein und weder Platzhalter noch Links enthalten. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Limit von 200 Zeichen passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

**Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und alle Sequenzen. Antworten im Posteingang zählen ebenfalls dazu:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem eigene tägliche und stündliche Limits für neue Personen. Sie dürfen nie höher sein als die Limits des Kontos.

Eine Sequenz wird während ihrer Sendezeiten gesendet, standardmäßig während deiner Arbeitszeiten, sofern du keine anderen Zeiten festlegst. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit sie nie in Schüben gesendet werden. Auch ein Schritt, der sofort gesendet werden soll, wartet bis zu diesen Zeiten: Außerhalb davon wird bei einer Person „Wird um 09:00 gesendet“ angezeigt. Wenn ein Limit erreicht ist, wird bei einer Person „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit von morgen“ angezeigt. Es wird nichts verworfen. Bei jeder Sequenz wird der nächste geplante Sendezeitpunkt angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Mit Zapier, Make oder deinem eigenen Skript kannst du über einen Schlüssel mit Lese- und Bearbeitungszugriff Personen hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist, ein Jahr lang gilt und aktiviert ist. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Speichere die Änderungen oder genehmige die Sequenz erneut, wenn sie aktiv ist. Ein Schlüssel, den du unter **Einstellungen** in **Apps** erstellt hast, erscheint ebenfalls in derselben Liste. Sende dann eine Anfrage pro Person:

- `POST` an die Adresse `/mcp` deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn in den Texten kein entsprechender Platzhalter verwendet wird. Wenn doch, werden Personen ohne diesen Wert übersprungen und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts. Das gilt auch für ihre persönliche Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, werden nicht mitgezählt. Danach teilt die Antwort mit, wann es wieder funktioniert.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück und `needs_personal_line` bei einer Sequenz, deren Texte diesen Platzhalter verwenden. Eine verbundene KI in Ask kann dieselben beiden Tools verwenden. KIs mit Lese- und Bearbeitungszugriff, etwa ChatGPT oder Claude, werden ebenfalls unter **Wer Personen hinzufügen kann** angezeigt. Wenn sie aktiviert sind, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem dazugehörigen Unternehmen) oder **Privat** aus und drücke dann **Verbinden**.
3. Drücke **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne **Weitere Quellen**, wähle LinkedIn aus und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser eingerichtet. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und drücke **Details** und dann **Trennen**. Deine Machine hört auf zu lesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Bei LinkedIn abmelden

Öffne in LinkedIn die Einstellungen und gehe zu „Anmelden und Sicherheit“, „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
