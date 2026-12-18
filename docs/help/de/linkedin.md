---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, die deine Machine gelegentlich in ihrem eigenen, bei LinkedIn angemeldeten Browser liest. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: dcd941fe557c4f75
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Dateien, Fotos, GIFs, Videos und Sprachnachrichten werden unter der Nachricht im [Posteingang](inbox.md) und bei Aufgaben angezeigt. Tippe auf einen Anhang, um die Unterhaltung in LinkedIn zu öffnen. Bei Überprüfungen und für verbundene KIs ist sichtbar, was angehängt wurde. Deine Machine lädt Anhänge nicht herunter.

Wenn LinkedIn Dateinamen und Dateigrößen bereitstellt, werden sie angezeigt. Geteilte Beiträge, Profile und weitergeleitete Nachrichten werden mit ihrem Titel gekennzeichnet, sofern LinkedIn ihn angibt.

Wenn deine Machine eine LinkedIn-Nachricht zuerst über [Android-Benachrichtigungen](android.md) erhält, kann sie LinkedIn während deiner Wachzeiten früher prüfen. Pro Verbindung führt sie höchstens alle fünf Minuten eine zusätzliche Prüfung durch. Wenn der Browser beschäftigt ist, versucht sie es kurz darauf erneut. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung bereitstellt. Wenn LinkedIn keine Lesebestätigung teilt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen auf dem neuesten Stand, sofern die Personen bereits in deinem Graph sind. Dafür verwendet sie deine Kontaktliste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, wird das in ihrer Chronik angezeigt, etwa „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Der Titel stammt aus der Überschrift des Profils, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Sie findet Personen über ihren Profillink oder anhand ihres Namens und Unternehmens. Gibt es kein Unternehmen zum Abgleichen, genügt der vollständige Name, sofern ihn nur eine Person in deinem Graph hat. Auf ihrer Seite wird auch angezeigt, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten pro Tag und nur tagsüber. Etwa 3.000 Verbindungen dauern ungefähr vier Tage. Wenn LinkedIn sie blockiert, wartet sie bis zum nächsten Tag.

## Was sie senden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe freigibst. Eine Antwort wird gesendet, sobald du **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach im angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, kann sie für Antworten einen Tab im Hintergrund wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verweist die Sendevorschau auf den öffentlichen Handle der empfangenden Person. Ist der Handle unbekannt, wird **LinkedIn-Profil** angezeigt.

Die LinkedIn-Begrüßung weiter unten folgt nach deiner Freigabe der festgelegten Planung.

LinkedIn bietet keine offizielle Möglichkeit dafür. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht führen sehr wahrscheinlich zu keinen Problemen. Massenversand oder automatisiertes Senden kann jedoch dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden bei der jeweiligen Nachricht angezeigt. Fahre mit der Maus über eine Nachricht oder halte sie gedrückt, um über dein verbundenes LinkedIn-Konto zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen.

## LinkedIn-Begrüßung

Die Voreinstellung **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

Richte die Begrüßung mit **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** ein. Wenn Sequenzen deaktiviert sind, kannst du die eigenständige Begrüßung verwenden:

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Begrüßung** und drücke **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge **Schlüssel hinzufügen** unter **Einstellungen**, **Apps**.
4. Drücke **Genehmigen und aktivieren**.

Ab dann versendet sie die Nachrichten selbstständig während deiner Arbeitszeiten. Personen, mit denen du bereits verbunden bist oder denen du schon eine Einladung geschickt hast, werden übersprungen. Bei einer Person wird der Versand beendet, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut freigibst. Sie wird auch pausiert, wenn du sie vorsichtig anhältst, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Dann zeigt **LinkedIn-Begrüßung** auf der Karte an, dass sie dich braucht und warum. Du kannst sie auch **Pausieren** oder **Stoppen**.

Der Schlüssel startet sie für eine Person mit dem Tool `start_linkedin_welcome` und übergibt ihr `name` und `linkedin_url`.

## LinkedIn-Sequenzen

LinkedIn-Sequenzen sind verfügbar, sobald du LinkedIn verbindest. Jede neue Sequenz bleibt deaktiviert, bis du sie freigibst. Wenn du die Begrüßung bereits eingerichtet hast, bleiben ihre Texte, Personen und Freigabe erhalten.

Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Sequenzen**. Im geschlossenen Zustand wird angezeigt, wie viele Sequenzen aktiviert oder pausiert sind und wann der nächste Versand ansteht. Der Bereich öffnet sich automatisch, wenn eine Sequenz dich braucht. Ansonsten bleibt er so, wie du ihn zuletzt verlassen hast.

Wenn der Browser deiner Machine beschäftigt ist oder neu startet, wartet eine Sequenz und versucht es selbstständig erneut. Sie wird nur pausiert, wenn du etwas tun musst. Öffne sie mit **Bearbeiten**, um den Grund zu sehen, und drücke **Fortsetzen**, sobald das Problem behoben ist.

Drücke **Neue Sequenz** und wähle eine von drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt besteht aus einer Einladung, einer Verbindungsanfrage mit optionaler Notiz oder einer Nachricht. Ein Schritt **Nachricht oder Einladung** enthält einen Text: An Personen, mit denen du verbunden bist, wird er als Nachricht gesendet, an alle anderen als Notiz zur Verbindungsanfrage. Der Zähler darunter zeigt daher den verfügbaren Platz für die Notiz an. Welche Variante gesendet wird, entscheidet sich beim Versand. Wer sich während der Wartezeit mit dir verbindet, erhält die Nachricht.

Ein Schritt, der nach der Annahme folgt, wird direkt danach ausgeführt. Jeder andere Schritt geht entweder an alle, nur an verbundene oder nur an nicht verbundene Personen. Er kann sofort, einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Füge Schritte hinzu, entferne sie oder ändere ihre Reihenfolge.

Füge `first_name`, `name`, `company` oder `personal_line` in geschweiften Klammern ein, um diese Werte einzusetzen. Personen, für die ein benötigter Wert nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke **Genehmigen und aktivieren**. Die Sequenz wird zuerst gespeichert. Wenn sie sich nicht aktivieren lässt, zeigt das Fenster beim betreffenden Feld an, was du korrigieren musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` würde ohne Klammern als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut freigibst.

Ein Limit über dem deines Kontos wird nicht akzeptiert. Erhöhe zuerst das Limit mit **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profillinks ein, einen pro Zeile. Oder wähle **CSV-Datei hochladen** und lade eine Datei mit einem Link, Namen und Unternehmen pro Zeile hoch. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste siehst du den Schritt und Status jeder Person. Mit **Stoppen** beendest du die Sequenz für eine Person. Mit **Entfernen** nimmst du sie aus der Liste.

In der Liste wird angezeigt, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht erfüllt war, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Für diesen Schritt wurde nichts gesendet. Bei Personen, die ohne eine benötigte persönliche Zeile hinzugefügt wurden, wird sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird** angezeigt.

Eine Person wird aus der Sequenz genommen, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn eine Person übersprungen wurde, weil ihr Profil einen anderen Namen hat, füge sie erneut mit dem Namen aus ihrem Profil hinzu. Sie macht dort weiter, wo sie aufgehört hat. Bereits gesendete Nachrichten werden nicht noch einmal verschickt.

### Eine eigene Zeile

Füge `personal_line` in geschweiften Klammern in eine Einladungsnotiz oder Nachricht ein, um jeder Person etwas anderes zu schreiben. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür noch übrig sind.

Wer die Person hinzufügt, schreibt die Zeile: du, in einer CSV-Datei mit dem Header `link,name,company,personal_line`, oder ein Schlüssel, jeweils zusammen mit der Person. Die Texte darum herum gibst du einmal frei. Die Zeile selbst wird wie geschrieben und ohne separate Freigabe versendet.

Unter **Personen** werden die Nachrichten jeder Person so angezeigt, wie sie versendet werden, einschließlich ihrer fett markierten Zeile: zuerst die Person, die eine Zeile braucht, danach die Person, die als Nächstes an der Reihe ist. Weiter unten kannst du auf **Nachrichten anzeigen** drücken. Mit **Zeile bearbeiten** kannst du die Zeile bis zum Versand ändern, während die Sequenz weiterläuft. Mit **Stoppen** beendest du die Sequenz für diese Person. Personen ohne Zeile werden übersprungen. Drücke **Zeile schreiben**, damit es weitergeht. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile besteht aus reinem Text in einer einzigen Zeile und darf bis zu 300 Zeichen lang sein. Sie darf keine Platzhalter oder Links enthalten. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns 200-Zeichen-Limit passen. Das wird beim Hinzufügen geprüft.

### Limits und Versandzeiten

Die **Limits** in der Sequenzübersicht gelten für dein gesamtes LinkedIn-Konto und damit für alle Sequenzen. Antworten aus dem Posteingang zählen ebenfalls dazu:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Dieses darf nie über dem Kontolimit liegen.

Eine Sequenz verteilt die Nachrichten über ihre Versandzeiten. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere Zeiten auswählen. Auch ein Schritt, der sofort gesendet werden soll, wartet auf die passenden Zeiten und Limits. Für jede Sequenz wird der nächste geplante Versand angezeigt.

Unter **Personen** wird „Wird gesendet um“ nur bei der Person angezeigt, die als Nächstes an der Reihe ist. Für später eingeplante Personen gibt es eine Schätzung: heute oder morgen auf fünf Minuten gerundet, für spätere Tage nur mit dem Wochentag. Die Schätzungen können sich ändern, wenn Personen antworten oder Einladungen annehmen oder wenn andere Nachrichten die Kontolimits ausschöpfen. Für Personen, die eine Zeile benötigen, auf eine Annahme warten oder erst deutlich später an der Reihe sind, wird keine Schätzung angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript können mit einem Schlüssel mit Lese- und Bearbeitungszugriff Personen hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist, ein Jahr gültig ist und ausgewählt wird. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Speichere die Änderungen oder gib die Sequenz erneut frei, wenn sie aktiviert ist. Ein Schlüssel, den du unter **Einstellungen**, **Apps** erstellt hast, wird ebenfalls in derselben Liste angezeigt. Sende anschließend eine Anfrage pro Person:

- `POST` an die `/mcp`-Adresse deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Body: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn sie es verwenden, wird eine Person ohne den Wert übersprungen und die Antwort teilt das mit.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts. Ihre Zeile bleibt ebenfalls unverändert.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Bei mehr als 500 Personen wird in der Antwort angezeigt, wann es wieder funktioniert.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. `needs_personal_line` gibt die Namen in einer Sequenz zurück, deren Texte den Platzhalter verwenden. Eine verbundene KI kann in „Fragen“ dieselben beiden Tools nutzen. KIs mit Lese- und Bearbeitungszugriff, wie ChatGPT oder Claude, werden ebenfalls unter **Wer Personen hinzufügen kann** angezeigt. Wenn sie ausgewählt sind, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann **Verbinden**.
3. Drücke **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine kannst du auch die Einrichtungsseite unter app.themachine.computer/setup verwenden: Öffne **Weitere Quellen**, wähle LinkedIn aus und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe in einem Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus und dann **Details** und **Trennen**. Die Nachrichten werden dann nicht mehr gelesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du LinkedIn auch über **Entfernen** auf der Einrichtungsseite entfernen.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
