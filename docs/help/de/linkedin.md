---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen Browser deiner Machine, in dem du angemeldet bist. Antworten werden erst gesendet, wenn du sie genehmigst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 5c1d33bb537cbeb2
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie ab und zu während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden abgerufen, Spam nicht.

Dateien, Fotos, GIFs, Videos und Sprachnachrichten werden unter der Nachricht im [Posteingang](inbox.md) und bei den Aufgaben angezeigt. Tippe auf einen Anhang, um die Unterhaltung in LinkedIn zu öffnen. Bei Überprüfungen und für verbundene KIs ist zu sehen, was angehängt war. Deine Machine lädt die Anhänge nicht herunter.

Wenn LinkedIn Dateinamen und -größen angibt, werden diese angezeigt. Geteilte Beiträge, Profile und weitergeleitete Nachrichten werden mit ihrem Titel gekennzeichnet, sofern LinkedIn einen angibt.

Wenn deine Machine eine LinkedIn-Nachricht zuerst über [Android-Benachrichtigungen](android.md) erhält, kann sie LinkedIn während deiner Wachzeiten früher überprüfen. Pro Verbindung führt sie höchstens alle fünf Minuten eine zusätzliche Prüfung durch. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf erneut. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung bereitstellt. Wenn LinkedIn keine Lesebestätigung teilt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Deine Machine hält auch die Titel und Unternehmen deiner LinkedIn-Kontakte auf dem neuesten Stand, sofern sie bereits in deinem Graph sind. Dafür greift sie auf deine Liste der Verbindungen zu. Sie öffnet keine Profile und fügt keine Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, steht es in ihrer Chronik, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Deine Machine findet die Person über den Link zu ihrem Profil oder anhand ihres Namens und Unternehmens. Gibt es kein Unternehmen zum Abgleichen, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person steht auch, seit wann ihr verbunden seid.

Deine Machine liest sehr langsam: immer nur eine Seite, mit mehreren Minuten Abstand, einige Dutzend Seiten am Tag und nur tagsüber. Für etwa 3.000 Kontakte braucht sie ungefähr vier Tage. Wenn LinkedIn sie ausbremst, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe genehmigst. Eine Antwort wird gesendet, sobald du **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach über den Browser deiner Machine gesendet, in dem du angemeldet bist. Antworten können einen Tab im Hintergrund weiterverwenden, während deine Machine ältere Nachrichten liest. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, enthält die Sendevorschau einen Link zum öffentlichen Handle des Empfängers. Ist das Handle unbekannt, steht dort **LinkedIn-Profil**.

Die LinkedIn-Begrüßung unten folgt nach der Genehmigung ihrer Texte einem eigenen Zeitplan.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentlich eine von dir genehmigte Nachricht zu senden, führt sehr wahrscheinlich zu keinen Problemen. Massenversand oder automatisiertes Senden kann jedoch dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Nachricht angezeigt. Fahre mit der Maus über eine Nachricht oder halte sie gedrückt, um von deinem verknüpften LinkedIn-Konto aus zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen.

## LinkedIn-Begrüßung

Die Vorlage **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** begrüßt Personen, die ein Kontakt von dir hinzufügt. Sie funktioniert wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

Richte die Vorlage **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** ein. Wenn Sequenzen deaktiviert sind, kannst du die eigenständige Begrüßung verwenden:

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** die Option **LinkedIn-Begrüßung** und drücke **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler der Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, mit dem Personen hinzugefügt werden. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge unter **Einstellungen** > **Apps** den Anweisungen bei **Schlüssel hinzufügen**.
4. Drücke **Genehmigen und aktivieren**.

Danach werden die Nachrichten während deiner Arbeitszeiten automatisch gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder an die du schon eine Einladung gesendet hast. Sie stoppt bei einer Person, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut genehmigst. Auch wenn du vorsichtshalber pausierst, deine Machine von LinkedIn abgemeldet wird oder LinkedIn eine Sicherheitsprüfung verlangt, wird sie pausiert. Dann steht auf der Karte unter **LinkedIn-Begrüßung**, dass du etwas tun musst, und warum. **Pausieren** und **Stoppen** sind ebenfalls verfügbar.

Der Schlüssel startet die Begrüßung mit dem Tool `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## LinkedIn-Sequenzen

LinkedIn-Sequenzen sind verfügbar, sobald du LinkedIn verbindest. Jede neue Sequenz bleibt ausgeschaltet, bis du sie genehmigst. Wenn du die Begrüßung bereits eingerichtet hast, bleiben ihre Texte, Personen und Genehmigung erhalten.

Öffne auf der LinkedIn-Karte unter **Verbindungen** die Option **LinkedIn-Sequenzen**. Im geschlossenen Zustand wird angezeigt, wie viele Sequenzen laufen oder pausiert sind und wann die nächste Nachricht gesendet wird. Die Ansicht öffnet sich automatisch, wenn eine Sequenz dich braucht. Andernfalls bleibt sie so, wie du sie verlassen hast.

Wenn der Browser deiner Machine beschäftigt ist oder neu startet, wartet die Sequenz und versucht es automatisch erneut. Sie wird nur pausiert, wenn du etwas tun musst. Öffne sie mit **Bearbeiten**, um den Grund zu sehen, und drücke **Fortsetzen**, sobald das Problem behoben ist.

Drücke **Neue Sequenz** und wähle eine der drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Ein Schritt **Nachricht oder Einladung** hat nur einen Text. An Personen, mit denen du verbunden bist, wird er als Nachricht gesendet. An alle anderen wird er als Notiz zur Verbindungsanfrage gesendet. Der Zähler darunter zeigt deshalb, wie viel Platz für die Notiz bleibt. Welche Variante gesendet wird, entscheidet sich beim Senden: Wenn sich jemand während der Wartezeit mit dir verbunden hat, erhält die Person die Nachricht.

Ein Schritt nach der Annahme folgt automatisch. Bei jedem anderen Schritt kannst du festlegen, dass er an alle Personen geht, nur an verbundene oder nur an nicht verbundene Personen. Er wird sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Füge `first_name`, `name`, `company` oder `personal_line` in geschweiften Klammern ein, um diese Werte einzusetzen. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund steht in der Liste.

Drücke **Genehmigen und aktivieren**. Die Sequenz wird zuerst gespeichert. Wenn etwas ihre Aktivierung verhindert, zeigt das Fenster, was du an der betreffenden Stelle ändern musst. Deine Texte bleiben gespeichert. Bei Platzhaltern sind geschweifte Klammern erforderlich: `first_name` würde ohne sie als dieses Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du vorher gefragt.

Wenn du einen Text oder einen Schritt änderst, wird die Sequenz pausiert, bis du sie erneut genehmigst.

Ein Limit, das über dem Limit deines Kontos liegt, wird nicht akzeptiert. Erhöhe es zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge Links zu LinkedIn-Profilen ein, einen pro Zeile. Du kannst stattdessen auch eine **CSV-Datei hochladen**, in der pro Zeile ein Link, ein Name und ein Unternehmen stehen. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste stehen der jeweilige Schritt und Status jeder Person. Mit **Stoppen** beendest du die Sequenz einer Person, mit **Entfernen** nimmst du sie aus der Liste.

In der Liste steht, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht erfüllt war, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Dabei wurde nichts gesendet. Bei Personen, deren Nachrichten eine persönliche Zeile benötigen, diese aber fehlt, wird sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird** angezeigt.

Eine Person wird entfernt, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du auf **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn eine Person gestoppt wurde, weil ihr Profil einen anderen Namen hat, füge sie erneut mit dem Namen aus ihrem Profil hinzu. Sie macht dort weiter, wo sie aufgehört hat. Bereits gesendete Nachrichten werden nicht noch einmal gesendet.

### Eine persönliche Zeile

Füge `personal_line` in geschweiften Klammern in einer Einladungsnotiz oder Nachricht ein, um jeder Person etwas anderes zu schreiben. Unter der Notiz zeigt das Fenster an, wie viele Zeichen noch übrig sind.

Wer die Person hinzufügt, schreibt die Zeile: du, in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line` oder über einen Schlüssel, jeweils für jede Person. Du genehmigst die Texte darum herum einmal. Die Zeile selbst wird wie geschrieben gesendet, ohne separate Genehmigung.

Unter **Personen** werden die Nachrichten für jede Person so angezeigt, wie sie gesendet werden, und ihre Zeile ist fett gedruckt. Zuerst siehst du die Person, die zuerst eine Zeile braucht, danach die Person, die als Nächstes dran ist. Scrolle weiter nach unten und drücke **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du die Zeile vor dem Senden ändern, während die Sequenz weiterläuft. Mit **Stoppen** beendest du die Sequenz für diese Person. Personen ohne Zeile werden übersprungen. Drücke **Zeile schreiben**, damit es für sie weitergeht. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile muss aus reinem Text in einer einzigen Zeile bestehen und darf höchstens 300 Zeichen lang sein. Sie darf keine Platzhalter oder Links enthalten. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Grenze von 200 Zeichen passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

Die **Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto, also für alle Sequenzen. Antworten aus dem Posteingang zählen ebenfalls dazu:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Es kann nie höher sein als das Kontolimit.

Eine Sequenz verteilt Nachrichten über ihre Sendezeiten. Standardmäßig gelten deine Arbeitszeiten, du kannst aber andere Zeiten auswählen. Auch ein Schritt, der sofort gesendet werden soll, wartet auf die Sendezeiten und Limits. Für jede Sequenz wird der nächste geplante Versand angezeigt.

Unter **Personen** steht „Wird gesendet um“ nur bei der Person, die als Nächstes dran ist. Für spätere Personen wird eine Schätzung angezeigt: für heute oder morgen auf fünf Minuten gerundet, für spätere Tage nur der Wochentag. Die Schätzungen können sich ändern, wenn Personen antworten oder Einladungen annehmen oder andere Nachrichten die Kontolimits ausschöpfen. Für Personen, die noch eine Zeile brauchen, auf eine Annahme warten oder erst viel später dran sind, wird keine Schätzung angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Mit Zapier, Make oder deinem eigenen Skript kannst du Personen über einen Schlüssel mit Lese- und Bearbeitungszugriff hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist, ein Jahr lang gilt und automatisch ausgewählt wird. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Speichere die Änderungen oder genehmige die Sequenz erneut, falls sie aktiv ist. Ein Schlüssel, den du unter **Einstellungen** > **Apps** erstellt hast, wird ebenfalls in derselben Liste angezeigt. Sende dann eine Anfrage pro Person:

- `POST` an die `/mcp`-Adresse deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Inhalt: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn doch, wird eine Person ohne diesen Wert übersprungen und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts. Das gilt auch für ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Danach wird in der Antwort angegeben, wann es wieder möglich ist.

`list_linkedin_sequences` liefert die Namen deiner Sequenzen und `needs_personal_line` den Namen einer Sequenz, deren Texte den Platzhalter verwenden. Eine verbundene KI kann in „Fragen“ dieselben beiden Tools verwenden. KIs mit Lese- und Bearbeitungszugriff, zum Beispiel ChatGPT oder Claude, werden ebenfalls unter **Wer Personen hinzufügen kann** angezeigt. Wenn du sie auswählst, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat** und drücke dann **Verbinden**.
3. Drücke **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, wähle LinkedIn aus, melde dich bei entsprechender Aufforderung an und drücke dann **Verbinden**. Auf deinem eigenen Computer kannst du dasselbe über `assistant connect linkedin` in einem Terminal machen.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code anfordert

Wenn deine Machine sich zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus, dann **Details** und anschließend **Trennen**. Danach werden keine Nachrichten mehr gelesen. Bereits abgerufene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du LinkedIn auch über **Entfernen** auf der Einrichtungsseite entfernen.

## Auf LinkedIn abmelden

Öffne auf LinkedIn „Einstellungen“ > „Anmelden und Sicherheit“ > „Wo du angemeldet bist“ und melde die Sitzung des Browsers deiner Machine ab.
