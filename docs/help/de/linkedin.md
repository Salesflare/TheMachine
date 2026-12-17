---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen angemeldeten Browser deiner Machine. Antworten erst nach deiner Freigabe.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0a794613ad97357f
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Nachrichten aus archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Dateien, Fotos, GIFs, Videos und Sprachnachrichten erscheinen unter der Nachricht im [Posteingang](inbox.md) und bei Aufgaben. Tippe auf einen Anhang, um die Unterhaltung in LinkedIn zu öffnen. Prüfungen und verbundene KIs können erkennen, was angehängt wurde. Deine Machine lädt die Anhänge nicht herunter.

Wenn LinkedIn Dateinamen und Dateigrößen angibt, werden sie angezeigt. Geteilte Beiträge, Profile und weitergeleitete Nachrichten werden mit ihrem Titel gekennzeichnet, sofern LinkedIn diesen angibt.

Wenn deine Machine eine LinkedIn-Nachricht zuerst über [Android-Benachrichtigungen](android.md) erhält, kann sie LinkedIn während deiner Wachzeiten früher prüfen. Pro Verbindung führt sie höchstens alle fünf Minuten eine zusätzliche Prüfung durch. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf erneut. In der [Posteingang](inbox.md) ersetzt die vollständige Nachricht die Vorschau.

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der regulären Synchronisierung bereitstellt. Wenn LinkedIn keine Lesebestätigung teilt, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Deine Machine hält auch die Titel und Unternehmen deiner LinkedIn-Verbindungen aktuell, die bereits in deinem Graph sind. Dafür nutzt sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, wird das in ihrem Zeitstrahl angezeigt, zum Beispiel „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Überschrift des Profils, etwa „Head of Sales bei Acme“ oder „VP Sales and Strategy“, nicht aus einem Slogan. Deine Machine findet die Person über den Profil-Link oder über Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der Seite der Person siehst du auch, seit wann ihr verbunden seid.

Die Abfrage ist sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten pro Tag und nur tagsüber. Für etwa 3.000 Verbindungen dauert es ungefähr vier Tage. Wenn LinkedIn die Abfragen blockiert, wartet deine Machine bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe freigibst. Eine Antwort wird gesendet, sobald du auf **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach über den angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, kann sie im Hintergrund denselben Tab für Antworten verwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verweist die Sendevorschau auf den öffentlichen Handle des Empfängers oder zeigt **LinkedIn-Profil**, wenn der Handle unbekannt ist.

Die LinkedIn-Begrüßung unten folgt nach deiner Freigabe ihrem eigenen Zeitplan.

LinkedIn bietet dafür keine offizielle Möglichkeit. Lesen und gelegentliche, von dir freigegebene Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenversand oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

Reaktionen werden an der jeweiligen Nachricht angezeigt. Bewege den Zeiger über eine Nachricht oder halte sie gedrückt, um von deinem verbundenen LinkedIn-Konto aus zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen.

## LinkedIn-Begrüßung

Die Voreinstellung **Neue Anmeldungen begrüßen** in **LinkedIn-Sequenzen** begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

Richte sie mit **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** ein. Wenn Sequenzen deaktiviert sind, verwende die eigenständige Begrüßung:

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** den Eintrag **LinkedIn-Begrüßung** und drücke auf **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Füge in eines der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge **Schlüssel hinzufügen** unter **Einstellungen**, **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Danach werden die Nachrichten automatisch während deiner Arbeitszeiten gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder die du bereits eingeladen hast, und stoppt bei einer Person, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut freigibst. Auch eine manuelle Pause pausiert sie. Dasselbe gilt, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt: **LinkedIn-Begrüßung** auf der Karte zeigt dann an, dass sie dich braucht, und warum. Dort findest du auch **Pausieren** und **Stoppen**.

Der Schlüssel startet sie für jemanden mit dem Tool `start_linkedin_welcome` und übergibt dessen `name` und `linkedin_url`.

## LinkedIn-Sequenzen

LinkedIn-Sequenzen sind verfügbar, sobald du LinkedIn verbindest. Jede neue Sequenz bleibt deaktiviert, bis du sie freigibst. Wenn du die Begrüßung bereits eingerichtet hast, bleiben ihre Texte, Personen und Freigabe erhalten.

Öffne auf der LinkedIn-Karte unter **Verbindungen** den Eintrag **LinkedIn-Sequenzen**. Wenn die Liste geschlossen ist, siehst du, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Sie öffnet sich automatisch, wenn eine Sequenz deine Aufmerksamkeit braucht. Andernfalls bleibt sie so, wie du sie verlassen hast.

Drücke auf **Neue Sequenz** und wähle eine von drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Bei einem Schritt **Nachricht oder Einladung** gibt es nur einen Text: Er wird als Nachricht an Personen gesendet, mit denen du verbunden bist, und als Notiz zur Verbindungsanfrage an alle anderen. Der Zähler darunter zeigt deshalb, wie viel Platz für die Notiz bleibt. Welche Variante verwendet wird, entscheidet sich beim Senden. Wer sich während der Wartezeit mit dir verbindet, erhält die Nachricht.

Ein Schritt nach der Annahme folgt direkt auf die vorherige Aktion. Jeder andere Schritt kann an alle Personen gehen, nur an verbundene oder nur an nicht verbundene Personen. Er kann sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Füge `first_name`, `name`, `company` oder `personal_line` in geschweiften Klammern ein, damit diese Werte eingesetzt werden. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke auf **Genehmigen und aktivieren**. Die Sequenz wird zuerst gespeichert. Wenn etwas die Aktivierung verhindert, zeigt das Fenster, was du wo korrigieren musst. Deine Texte bleiben gespeichert. Platzhalter brauchen geschweifte Klammern: `first_name` würde sonst als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut freigibst.

Ein Limit über dem Kontolimit wird nicht akzeptiert. Erhöhe das Kontolimit zuerst mit **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profil-Links ein, einen pro Zeile, oder **CSV-Datei hochladen** mit einem Link, Namen und Unternehmen pro Zeile. Du kannst bis zu 500 Personen auf einmal hinzufügen. In der Liste siehst du für jede Person ihren Schritt und Status. Mit **Stoppen** beendest du die Sequenz einer Person, mit **Entfernen** nimmst du sie aus der Liste.

In der Liste siehst du, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht zutraf, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Es wurde nichts gesendet. Bei Personen, die ohne eine benötigte persönliche Zeile hinzugefügt wurden, wird sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird** angezeigt.

Eine Sequenz für eine Person wird beendet, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du auf **Stoppen** drückst.

Eine Kurzform des Vornamens zählt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn die Sequenz gestoppt wurde, weil das Profil einen anderen Namen hat, füge die Person erneut mit dem Namen aus ihrem Profil hinzu. Die Sequenz wird dort fortgesetzt, wo sie gestoppt wurde, und bereits gesendete Nachrichten werden nicht noch einmal gesendet.

### Eine persönliche Zeile

Füge `personal_line` in geschweiften Klammern in eine Einladungsnotiz oder Nachricht ein, um für jede Person etwas anderes zu schreiben. Unter der Notiz zeigt das Fenster an, wie viele Zeichen noch verfügbar sind.

Wer die Person hinzufügt, schreibt die Zeile: du, in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line`, oder ein Schlüssel, für jede Person einzeln. Du gibst die Texte darum herum einmal frei. Die Zeile selbst wird wie geschrieben gesendet, ohne gesonderte Freigabe.

Unter **Personen** siehst du die Nachrichten jeder Person so, wie sie gesendet werden, mit ihrer Zeile in Fettschrift: zuerst die Person, für die eine Zeile gebraucht wird, dann, wer als Nächstes an der Reihe ist. Weiter unten kannst du auf **Nachrichten anzeigen** drücken. Mit **Zeile bearbeiten** änderst du sie, bis sie gesendet wird. Die Sequenz läuft dabei weiter. Mit **Stoppen** beendest du sie für diese Person. Personen ohne Zeile werden übersprungen. Drücke auf **Zeile schreiben**, damit es weitergeht. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile muss aus einer einzigen Zeile reinen Texts mit höchstens 300 Zeichen bestehen. Platzhalter und Links sind nicht erlaubt. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Begrenzung von 200 Zeichen passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

Die **Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und für alle Sequenzen. Antworten im Posteingang zählen mit:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Es darf nie über dem Kontolimit liegen.

Eine Sequenz verteilt die Nachrichten über ihre Sendezeiten. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere auswählen. Auch ein Schritt, der sofort gesendet werden soll, wartet auf die passenden Sendezeiten und Limits. Für jede Sequenz wird die nächste geplante Nachricht angezeigt.

Unter **Personen** wird „Wird gesendet um“ nur für die Person angezeigt, die als Nächstes an der Reihe ist. Für spätere Personen wird eine Schätzung angezeigt: für heute oder morgen auf fünf Minuten gerundet, für spätere Tage nur mit dem Wochentag. Die Schätzungen können sich ändern, wenn Personen antworten oder Anfragen annehmen oder wenn andere Nachrichten die Kontolimits nutzen. Für Personen, für die noch eine Zeile gebraucht wird, die auf eine Annahme warten oder erst viel später an der Reihe sind, wird keine Schätzung angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Mit einem Schlüssel mit Lese- und Bearbeitungszugriff können Zapier, Make oder dein eigenes Skript Personen hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Es wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist und ein Jahr lang gültig ist. Er wird aktiviert. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Speichere die Änderungen oder gib die Sequenz erneut frei, wenn sie aktiv ist. Ein Schlüssel, den du unter **Einstellungen**, **Apps** erstellt hast, wird ebenfalls in derselben Liste angezeigt. Sende dann pro Person eine Anfrage:

- `POST` an die Adresse `/mcp` deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Inhalt: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn sie es verwenden, wird eine Person ohne diesen Wert übersprungen und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts, auch nicht ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Danach steht in der Antwort, wann es wieder funktioniert.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück und `needs_personal_line` für eine Sequenz, deren Texte diesen Wert verwenden. Eine verbundene KI kann in „Fragen“ dieselben beiden Tools verwenden. KIs mit Lese- und Bearbeitungszugriff, etwa ChatGPT oder Claude, werden ebenfalls unter **Wer Personen hinzufügen kann** angezeigt. Wenn du sie aktivierst, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem Unternehmen) oder **Privat** und drücke auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne **Weitere Quellen**, wähle LinkedIn aus, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

LinkedIn sendet oft beim ersten Anmelden deiner Machine einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Prüfung verlangt, ob du ein Roboter bist, schließe sie im Browser deiner Machine ab.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn aus, dann **Details** und **Trennen**. Deine Machine hört dann auf zu lesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du LinkedIn auch über **Entfernen** neben dem Eintrag auf der Einrichtungsseite entfernen.

## Auf LinkedIn abmelden

Öffne in LinkedIn Einstellungen, Anmeldung und Sicherheit, Wo du angemeldet bist, und melde die Sitzung des Browsers deiner Machine ab.
