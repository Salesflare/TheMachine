---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten werden erst gesendet, wenn du sie genehmigst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 9900d0d2cebeedc5
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen kommen an. Spam bleibt außen vor.

Dateien, Fotos, GIFs, Videos und Sprachnachrichten erscheinen unter der Nachricht im [Posteingang](inbox.md) und bei Aufgaben. Tippe auf einen Anhang, um die Unterhaltung in LinkedIn zu öffnen. Bei Prüfungen und verbundene KIs können sehen, was angehängt wurde. Deine Machine lädt die Anhänge nicht herunter.

Wenn LinkedIn Dateinamen und Dateigrößen angibt, werden sie angezeigt. Geteilte Beiträge, Profile und weitergeleitete Nachrichten werden mit ihrem Titel gekennzeichnet, sofern LinkedIn einen angibt.

Wenn deine Machine eine LinkedIn-Nachricht zuerst über [Android-Benachrichtigungen](android.md) erhält, kann sie LinkedIn während deiner Wachzeiten früher prüfen. Pro Verbindung prüft sie höchstens einmal zusätzlich alle fünf Minuten. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf erneut. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der regulären Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung weitergibt, gibt es keine Markierung **Gelesen**.

## Titel und Unternehmen

Deine Machine hält auch die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, sofern die Personen bereits in deinem Graph sind. Dafür nutzt sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, wird das in ihrer Chronik angezeigt, zum Beispiel „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Deine Machine findet Personen anhand des Profil-Links oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person wird auch angezeigt, seit wann ihr verbunden seid.

Die Synchronisierung läuft sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten am Tag und nur tagsüber. Etwa 3.000 Verbindungen brauchen ungefähr vier Tage. Wenn LinkedIn die Synchronisierung blockiert, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe genehmigst. Eine Antwort wird gesendet, sobald du auf **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach im angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten im Hintergrund denselben Tab wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, enthält die Sendevorschau einen Link zum öffentlichen Handle der Person oder zeigt **LinkedIn-Profil**, wenn das Handle unbekannt ist.

Die LinkedIn-Begrüßung unten folgt nach der Genehmigung der Texte ihrem eigenen Zeitplan.

LinkedIn bietet keine offizielle Möglichkeit, das zu tun. Das Lesen und gelegentliche Senden einer von dir genehmigten Nachricht verursachen sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann jedoch dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Nachricht angezeigt. Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um mit deinem verbundenen LinkedIn-Konto darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen.

## LinkedIn-Begrüßung

Die Vorlage **Neue Anmeldungen begrüßen** in **LinkedIn-Sequenzen** begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

Richte die Vorlage über **Neue Anmeldungen begrüßen** in **LinkedIn-Sequenzen** ein. Wenn Sequenzen deaktiviert sind, kannst du die separate Begrüßung verwenden:

1. Öffne auf der LinkedIn-Karte in **Verbindungen** den Bereich **LinkedIn-Begrüßung** und drücke auf **Einrichten**.
2. Verfasse die Notiz und die beiden Nachrichten. Setze in eines der drei Felder geschweifte Klammern um `first_name`, damit der Vorname der Person eingefügt wird. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge den Schritten unter **Schlüssel hinzufügen** in **Einstellungen**, **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Danach werden die Nachrichten während deiner Arbeitszeiten automatisch gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder denen du schon eine Einladung geschickt hast. Außerdem stoppt sie bei einer Person, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut genehmigst. Auch wenn deine Machine vorsichtshalber pausiert oder LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt, wird pausiert. Auf der Karte steht dann bei **LinkedIn-Begrüßung**, dass du gebraucht wirst, und warum. Dort gibt es auch **Pausieren** und **Stoppen**.

Der Schlüssel startet die Begrüßung für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## LinkedIn-Sequenzen

LinkedIn-Sequenzen sind verfügbar, sobald du LinkedIn verbindest. Jede neue Sequenz bleibt deaktiviert, bis du sie genehmigst. Wenn du die Begrüßung bereits eingerichtet hast, bleiben ihre Texte, Personen und Genehmigung erhalten.

Öffne auf der LinkedIn-Karte in **Verbindungen** den Bereich **LinkedIn-Sequenzen**. Wenn er geschlossen ist, wird angezeigt, wie viele Sequenzen aktiviert oder pausiert sind und wann die nächste Nachricht gesendet wird. Der Bereich öffnet sich automatisch, wenn eine Sequenz dich braucht. Andernfalls bleibt er so, wie du ihn zuletzt verlassen hast.

Wenn der Browser deiner Machine beschäftigt ist oder neu startet, wartet eine Sequenz und versucht es automatisch erneut. Sie wird nur pausiert, wenn du etwas tun musst: Öffne sie mit **Bearbeiten**, um den Grund zu sehen, und drücke auf **Fortsetzen**, sobald das Problem behoben ist.

Drücke auf **Neue Sequenz** und wähle eine der drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht, später gefolgt von einer zweiten.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit einer optionalen Notiz oder eine Nachricht. Ein Schritt **Nachricht oder Einladung** hat einen Text: An Personen, mit denen du verbunden bist, wird er als Nachricht gesendet. An alle anderen wird er als Notiz zur Verbindungsanfrage gesendet. Der Zähler darunter zeigt deshalb den verfügbaren Platz für die Notiz an. Welche Variante gesendet wird, entscheidet sich beim Senden: Wer sich während der Wartezeit mit dir verbindet, erhält die Nachricht.

Ein Schritt, der nach der Annahme folgt, wird direkt danach ausgeführt. Jeder andere Schritt geht an alle, nur an Personen, mit denen du verbunden bist, oder nur an Personen, mit denen du nicht verbunden bist. Er kann sofort, einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Setze geschweifte Klammern um `first_name`, `name`, `company` oder `personal_line`, um die Angaben einzufügen. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke auf **Genehmigen und aktivieren**. Die Sequenz wird zuerst gespeichert. Wenn sie sich nicht aktivieren lässt, zeigt das Fenster am betreffenden Feld, was du korrigieren musst. Deine Texte bleiben dabei gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` würde ohne Klammern als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut genehmigst.

Ein Limit, das über dem Limit deines Kontos liegt, wird nicht akzeptiert. Erhöhe zuerst das Limit über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profil-Links ein, einen pro Zeile, oder wähle **CSV-Datei hochladen** mit einem Link, Namen und Unternehmen pro Zeile. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste siehst du für jede Person den Schritt und Status. Mit **Stoppen** beendest du die Sequenz für eine Person, mit **Entfernen** nimmst du sie aus der Liste.

In der Liste wird angezeigt, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht zutraf, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Für diesen Schritt wurde nichts gesendet. Bei Personen, die ohne eine benötigte persönliche Zeile hinzugefügt wurden, wird sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird** angezeigt.

Eine Sequenz für eine Person wird beendet, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du auf **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn eine Sequenz beendet wurde, weil das Profil einen anderen Namen hat, füge die Person erneut mit dem Namen aus ihrem Profil hinzu. Die Sequenz wird an der Stelle fortgesetzt, an der sie gestoppt wurde. Bereits gesendete Nachrichten werden nicht erneut gesendet.

### Eine persönliche Zeile

Setze in geschweiften Klammern `personal_line` in eine Einladungsnotiz oder Nachricht, damit jede Person einen eigenen Text erhält. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür noch verfügbar sind.

Die Person, die die Person hinzufügt, verfasst auch die Zeile: Du kannst sie in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line` angeben oder mit einem Schlüssel für jede Person übermitteln. Die Texte darum herum genehmigst du einmal. Die Zeile selbst wird so gesendet, wie sie geschrieben wurde, ohne separate Genehmigung.

Unter **Personen** werden die Nachrichten jeder Person so angezeigt, wie sie gesendet werden, mit der persönlichen Zeile in Fettschrift. Zuerst siehst du, bei wem zuerst eine Zeile benötigt wird, danach, wer als Nächstes an der Reihe ist. Weiter unten drückst du auf **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du sie ändern, bis sie gesendet wird. Die Sequenz läuft dabei weiter. Mit **Stoppen** beendest du sie für diese Person. Personen ohne Zeile werden übersprungen: Drücke auf **Zeile schreiben**, damit die Sequenz für sie fortgesetzt wird. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile besteht aus einfachem Text in einer einzigen Zeile und darf höchstens 300 Zeichen lang sein. Sie darf keine Platzhalter oder Links enthalten. In einer Einladungsnotiz muss sie zusammen mit dem übrigen Text in LinkedIns 200-Zeichen-Limit passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

Die **Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und alle Sequenzen. Antworten im Posteingang zählen ebenfalls dazu:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Es kann nie höher sein als das Limit des Kontos.

Eine Sequenz verteilt die Nachrichten über ihre Sendezeiten. Das sind deine Arbeitszeiten, sofern du keine anderen Zeiten festlegst. Auch ein Schritt, der sofort gesendet werden soll, wartet, bis die Sendezeiten und Limits es zulassen. Bei jeder Sequenz wird der nächste geplante Sendezeitpunkt angezeigt.

Unter **Personen** steht „Wird gesendet um“ nur bei der Person, die als Nächstes an der Reihe ist. Bei späteren Personen wird eine Schätzung angezeigt: auf fünf Minuten gerundet für heute oder morgen, weiter in der Zukunft nur mit Wochentag. Die Schätzung kann sich ändern, wenn Personen antworten oder Einladungen annehmen oder wenn andere Nachrichten die Kontolimits nutzen. Für Personen, bei denen eine Zeile fehlt, die auf eine Annahme warten oder deren Versand noch zu weit in der Zukunft liegt, gibt es keine Schätzung.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können mit einem Schlüssel mit Lese- und Bearbeitungszugriff Personen hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist und ein Jahr gültig bleibt. Er ist gleich ausgewählt. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Speichere die Sequenz oder genehmige sie erneut, wenn sie aktiviert ist. Ein Schlüssel, den du unter **Einstellungen**, **Apps** erstellt hast, wird ebenfalls in derselben Liste angezeigt. Sende dann pro Person eine Anfrage:

- `POST` an die `/mcp`-Adresse deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte den Wert nicht verwenden. Wenn sie ihn verwenden, werden Personen ohne den Wert übersprungen und in der Antwort darauf hingewiesen.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts, auch nicht ihre Zeile.
- Mit einem Schlüssel können bis zu 500 Personen pro Tag hinzugefügt werden. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Bei Überschreitung wird in der Antwort angezeigt, wann es wieder möglich ist.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück und `needs_personal_line` bei einer Sequenz, deren Texte den Wert verwenden. Eine verbundene KI kann dieselben beiden Tools in „Fragen“ verwenden. Auch KIs mit Lese- und Bearbeitungszugriff, etwa ChatGPT oder Claude, werden unter **Wer Personen hinzufügen kann** angezeigt. Wenn du sie auswählst, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn.
2. Wähle **Arbeit** (mit dem dazugehörigen Unternehmen) oder **Privat** und drücke dann auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, dann LinkedIn, melde dich an, wenn du dazu aufgefordert wirst, und drücke anschließend auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Bot-Prüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, dann LinkedIn und **Details**, und drücke auf **Trennen**. Das Lesen wird beendet. Bereits eingegangene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
