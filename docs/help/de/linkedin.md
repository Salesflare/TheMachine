---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen, angemeldeten Browser deiner Machine. Antworten werden erst gesendet, wenn du sie genehmigst.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0bc5fd26d15bee23
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie von Zeit zu Zeit während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Dateien, Fotos, GIFs, Videos und Sprachnachrichten erscheinen unter der Nachricht im [Posteingang](inbox.md) und bei Aufgaben. Tippe auf einen Anhang, um die Unterhaltung in LinkedIn zu öffnen. Bei Prüfungen und für verbundene KIs ist sichtbar, was angehängt wurde. Deine Machine lädt die Anhänge nicht herunter.

Wenn LinkedIn Dateinamen und Dateigrößen bereitstellt, werden sie angezeigt. Geteilte Beiträge, Profile und weitergeleitete Nachrichten werden mit ihrem Titel gekennzeichnet, sofern LinkedIn ihn angibt.

Wenn deine Machine eine LinkedIn-Nachricht zuerst über [Android-Benachrichtigungen](android.md) erhält, kann sie LinkedIn während deiner Wachzeiten früher prüfen. Pro Verbindung führt sie höchstens alle fünf Minuten eine zusätzliche Prüfung durch. Wenn der Browser gerade beschäftigt ist, versucht sie es kurz darauf erneut. Die vollständige Nachricht ersetzt die Vorschau im [Posteingang](inbox.md).

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. Deine Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung bereitstellt. Gibt LinkedIn keine Lesebestätigung weiter, wird **Gelesen** nicht angezeigt.

## Titel und Unternehmen

Deine Machine hält außerdem die Titel und Unternehmen deiner LinkedIn-Verbindungen für Personen aktuell, die bereits in deinem Graph sind. Dafür nutzt sie deine Liste „Verbindungen“. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, wird das in ihrer Chronik angezeigt, zum Beispiel: „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“. Beim ersten Lesen einer Person ergänzt deine Machine nur deren Angaben.

Der Titel stammt aus der Profilüberschrift, etwa „Head of Sales at Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Deine Machine findet Personen anhand ihres Profil-Links oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, genügt ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf der jeweiligen Seite siehst du auch, seit wann ihr verbunden seid.

Deine Machine liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, einige Dutzend Seiten pro Tag und nur tagsüber. Für etwa 3.000 Verbindungen braucht sie ungefähr vier Tage. Wenn LinkedIn sie ausbremst, wartet sie bis zum nächsten Tag.

## Jobwechsel und Geburtstage

Das wird noch getestet und ist deaktiviert. Auf einer Machine, die du selbst betreibst, aktivierst du es mit `linkedin_catch_up` in `config.json`.

Einmal täglich liest sie dann auch LinkedIns Seite „Catch up“: wer den Job gewechselt hat und wer Geburtstag hat. Diese Informationen werden bei Personen ergänzt, die bereits in deinem Graph sind. Jobjubiläen bleiben außen vor.

Aus einem Jobwechsel wird nur dann eine Aufgabe, wenn jemand, mit dem du wirklich in Kontakt bist, zu einem anderen Unternehmen gewechselt ist und ihr seitdem nicht gesprochen habt. Dazu gibt es einen kurzen Entwurf für den Ort, an dem du der Person normalerweise schreibst. Gesendet wird er erst, wenn du auf Senden drückst. Das passiert höchstens einmal am Tag und zweimal pro Woche, in den meisten Wochen gar nicht.

Wohin die Person gewechselt ist, geht aus ihrer Profilüberschrift hervor. Deshalb kann eine Aufgabe noch bis zu einer Woche später erstellt werden. Beim ersten Lesen der Seite wird daraus keine Aufgabe erstellt.

Wenn LinkedIn an drei Tagen hintereinander nicht erreichbar ist, hört deine Machine auf, diese Seite zu lesen. Die LinkedIn-Karte unter **Verbindungen** zeigt dann **Wieder aktivieren** an. Wenn LinkedIn dich auffordert, dich anzumelden, wartet deine Machine, bis du das getan hast.

Ein Geburtstag zählt für die Routine **Geburtstage** unter [Routinen](routines.md), genauso wie ein Geburtstag aus deinem Kalender. Ein Datum, das du selbst eingetragen hast, wird dadurch nie ersetzt.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe genehmigst. Eine Antwort wird gestartet, wenn du **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach im angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten im Hintergrund einen Tab wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie gesendet wurde, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, verlinkt die Sendevorschau den öffentlichen Handle des Empfängers oder zeigt **LinkedIn-Profil**, wenn der Handle unbekannt ist.

Die LinkedIn-Begrüßung unten folgt ihrem eigenen Zeitplan, nachdem du die Texte genehmigt hast.

LinkedIn bietet keine offizielle Möglichkeit dafür. Lesen und gelegentliche, von dir genehmigte Nachrichten verursachen sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann zur Sperrung eines Kontos führen.

Reaktionen werden an der Nachricht angezeigt, zu der sie gehören. Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um von deinem verbundenen LinkedIn-Konto aus darauf zu reagieren. Drücke dort **Reaktion entfernen**, um die Reaktion zurückzunehmen.

## LinkedIn-Begrüßung

Die Voreinstellung **Neue Anmeldungen begrüßen** in **LinkedIn-Sequenzen** begrüßt Personen, die von einer deiner Verbindungen hinzugefügt werden, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

Richte die Voreinstellung **Neue Anmeldungen begrüßen** unter **LinkedIn-Sequenzen** ein. Wenn Sequenzen deaktiviert sind, kannst du die eigenständige Begrüßung verwenden:

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Begrüßung** und drücke **Einrichten**.
2. Verfasse die Notiz und die beiden Nachrichten. Füge in einem der drei Felder `first_name` in geschweiften Klammern ein, um den Vornamen der Person einzusetzen. Der Zähler für die Notiz schätzt die Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Schlüssel mit Lese- und Bearbeitungszugriff hast, folge unter **Einstellungen** zu **Apps** dem Eintrag **Schlüssel hinzufügen**.
4. Drücke **Genehmigen und aktivieren**.

Ab dann werden die Nachrichten während deiner Arbeitszeiten automatisch gesendet. Deine Machine überspringt Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast, und stoppt bei einer Person, wenn sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Begrüßung pausiert, bis du sie erneut genehmigst. Auch „Vorsicht“ pausiert sie. Dasselbe passiert, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht dann bei **LinkedIn-Begrüßung**, dass deine Aufmerksamkeit nötig ist, und warum. **Pausieren** und **Stoppen** sind ebenfalls verfügbar.

Der Schlüssel startet die Begrüßung für eine Person mithilfe des Tools `start_linkedin_welcome` und übergibt dabei `name` und `linkedin_url`.

## LinkedIn-Sequenzen

LinkedIn-Sequenzen sind verfügbar, sobald du LinkedIn verbindest. Jede neue Sequenz bleibt ausgeschaltet, bis du sie genehmigst. Wenn du die Begrüßung bereits eingerichtet hast, bleiben ihre Texte, Personen und Genehmigung erhalten.

Öffne auf der LinkedIn-Karte unter **Verbindungen** den Bereich **LinkedIn-Sequenzen**. Im geschlossenen Zustand wird angezeigt, wie viele Sequenzen aktiviert oder pausiert sind und wann die nächste Nachricht gesendet wird. Der Bereich öffnet sich automatisch, wenn eine Sequenz deine Aufmerksamkeit braucht. Sonst bleibt er so, wie du ihn verlassen hast.

Wenn der Browser deiner Machine beschäftigt ist oder LinkedIn nicht erreichbar ist, versucht eine Sequenz es automatisch erneut: nach einer halben Stunde, nach zwei Stunden und am nächsten Arbeitstag. Erst danach wird sie pausiert. Nichts wird doppelt gesendet. Wenn unklar ist, ob etwas gesendet wurde, wird es nicht erneut gesendet.

### Wenn eine Sequenz automatisch stoppt

An einem Arbeitstag fragt deine Machine dich einmal per Aufgabe und Benachrichtigung: um welche Sequenz es geht, warum sie pausiert wurde, wie viele Personen warten und welche Schaltfläche das Problem behebt. Nach drei Arbeitstagen erinnert sie dich einmal. Sobald die Sequenz wieder läuft, wird die Aufgabe automatisch geschlossen. Auch in der LinkedIn-Zeile unter **Verbindungen** wird der Status angezeigt, zum Beispiel „2 Sequenzen pausiert“.

- LinkedIn war einen Arbeitstag lang nicht erreichbar: Deine Machine versucht es danach einmal täglich erneut und macht weiter, sobald es klappt. **Fortsetzen** startet sofort einen neuen Versuch.
- Du wurdest bei LinkedIn abgemeldet: Drücke **Bei LinkedIn anmelden**. Innerhalb weniger Stunden nach deiner Anmeldung wird die Sequenz automatisch fortgesetzt.
- Das Limit von LinkedIn wurde erreicht: Nach einer Woche wird die Sequenz automatisch fortgesetzt. Zuerst wird das tägliche Kontolimit halbiert. Erhöhe es anschließend wieder unter **Limits**.
- LinkedIn verlangt eine Sicherheitsprüfung: Drücke **LinkedIn öffnen**, schließe die Prüfung ab und drücke dann **Fortsetzen**. Ohne dich wird die Sequenz nicht fortgesetzt. Alle Sequenzen für dieses LinkedIn-Konto warten, ebenso das Lesen von Jobwechseln und Geburtstagen, bis LinkedIn wieder normal funktioniert.
- Bei einer Sequenz, die automatisch weiterläuft, wird angezeigt, wann es weitergeht. Wenn sie ausgeschaltet bleiben soll, bis du **Fortsetzen** drückst, öffne sie mit **Bearbeiten** und drücke **Pausiert lassen**.
- **Von dir genehmigte Nachrichten senden** wurde für LinkedIn unter **Details** ausgeschaltet. Es wird wieder aktiviert, sobald diese Option eingeschaltet ist.
- Das LinkedIn-Konto ist nicht mehr verbunden: Verbinde LinkedIn erneut und genehmige die Sequenz anschließend unter **Bearbeiten** wieder.

Eine Sequenz, die du selbst pausiert hast, bleibt pausiert, bis du sie fortsetzt.

Wenn das Profil nur bei einer Person wiederholt nicht erreichbar ist, läuft die Sequenz ohne sie weiter. Unter **Personen** steht bei ihr „Nicht erreichbar, 2 Versuche“. Füge ihren Link erneut hinzu, um es noch einmal zu versuchen.

Drücke **Neue Sequenz** und wähle eine der drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Kontaktanfrage oder Nachricht senden, bei Annahme bedanken**: ein Schritt **Nachricht oder Einladung** und eine Dankesnachricht innerhalb einer Stunde nach der Annahme.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Ein Schritt **Nachricht oder Einladung** enthält einen Text: An Personen, mit denen du verbunden bist, wird er als Nachricht gesendet. An alle anderen wird er als Notiz zur Verbindungsanfrage gesendet. Der Zähler darunter zeigt deshalb den verfügbaren Platz für die Notiz an. Welche Variante verwendet wird, entscheidet sich beim Senden. Wer sich während des Wartens mit dir verbunden hat, erhält die Nachricht.

Ein Schritt nach der Annahme folgt ganz natürlich auf den vorherigen. Jeder andere Schritt kann an alle Personen gehen, nur an verbundene oder nur an nicht verbundene Personen. Er kann sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach der Annahme gesendet werden. Du kannst Schritte hinzufügen, entfernen und neu anordnen.

Füge `first_name`, `name`, `company` oder `personal_line` in geschweiften Klammern ein, um diese Werte einzusetzen. Personen, für die ein Wert nicht bekannt ist, werden mit dem entsprechenden Grund in der Liste übersprungen.

Drücke **Genehmigen und aktivieren**. Zuerst wird die Sequenz gespeichert. Wenn etwas die Aktivierung verhindert, zeigt das Fenster an der betreffenden Stelle, was du korrigieren musst. Deine Texte bleiben gespeichert. Ein Platzhalter muss in geschweiften Klammern stehen: `first_name` würde ohne Klammern als dieses Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du vorher gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut genehmigst.

Ein Limit über dem Limit deines Kontos wird nicht akzeptiert. Erhöhe das Limit zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profil-Links ein, einen pro Zeile. Oder drücke **CSV-Datei hochladen** und lade eine Datei mit einem Link, Namen und Unternehmen pro Zeile hoch. Bis zu 500 Personen auf einmal. In der Liste siehst du für jede Person den Schritt und Status. Mit **Stoppen** beendest du die Sequenz für eine Person, mit **Entfernen** nimmst du sie aus der Liste.

In der Liste steht, wenn ein Schritt übersprungen wurde, weil seine Bedingung nicht erfüllt war, zum Beispiel „Schritt 1 übersprungen: nicht verbunden“. Es wurde nichts gesendet. Bei Personen, die ohne eine für ihre Nachrichten erforderliche persönliche Zeile hinzugefügt wurden, wird sofort **Keine persönliche Zeile: Füge eine hinzu, damit es gesendet wird** angezeigt.

Eine Sequenz für eine Person wird beendet, wenn sie dir schreibt, bereits eingeladen wurde, das Profil nicht gefunden wird, das Profil einen anderen Namen hat oder du **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In den Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn die Sequenz gestoppt wurde, weil das Profil einen anderen Namen hat, füge die Person erneut mit dem Namen aus dem Profil hinzu. Die Sequenz wird an der Stelle fortgesetzt, an der sie gestoppt wurde. Bereits gesendete Nachrichten werden nicht erneut gesendet.

### Eine persönliche Zeile

Füge `personal_line` in geschweiften Klammern in eine Einladungsnotiz oder Nachricht ein, um jeder Person etwas anderes zu schreiben. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür übrig sind.

Wer die Person hinzufügt, schreibt die Zeile: du, in einer CSV-Datei mit der Überschrift `link,name,company,personal_line`, oder ein Schlüssel, jeweils für jede Person. Du genehmigst die Texte darum herum einmal. Die Zeile selbst wird ohne separate Genehmigung so gesendet, wie sie geschrieben wurde.

Unter **Personen** werden die Nachrichten jeder Person so angezeigt, wie sie gesendet werden, einschließlich ihrer fettgedruckten Zeile. Zuerst siehst du, wer eine Zeile benötigt, danach, wer als Nächstes an der Reihe ist. Scrolle weiter nach unten und drücke **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du die Zeile bis zum Versand ändern, während die Sequenz weiterläuft. Mit **Stoppen** beendest du die Sequenz für diese Person. Personen ohne Zeile werden übersprungen. Drücke **Zeile schreiben**, damit es weitergeht. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile besteht aus einfachem Text in einer Zeile, mit höchstens 300 Zeichen und ohne Platzhalter oder Links. In einer Einladungsnotiz muss sie zusammen mit dem restlichen Text in LinkedIns Limit von 200 Zeichen passen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

Die **Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und alle Sequenzen. Antworten im Posteingang zählen ebenfalls dazu:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem ein eigenes tägliches und stündliches Limit für neue Personen. Es liegt nie über dem Limit des Kontos.

Eine Sequenz verteilt den Versand über ihre Sendezeiten. Standardmäßig sind das deine Arbeitszeiten, du kannst aber auch andere Zeiten auswählen. Auch ein Schritt, der sofort gesendet werden soll, wartet auf die Sendezeiten und die verfügbaren Limits. Für jede Sequenz wird der nächste geplante Versand angezeigt.

Unter **Personen** wird „Wird gesendet um“ nur bei der Person angezeigt, die als Nächstes an der Reihe ist. Bei später eingeplanten Personen wird eine Schätzung angezeigt: für heute oder morgen auf fünf Minuten gerundet, für spätere Tage nur mit dem Wochentag. Die Schätzungen können sich ändern, wenn Personen antworten oder Einladungen annehmen oder andere Nachrichten die Kontolimits beanspruchen. Für Personen, die noch eine Zeile benötigen, auf eine Annahme warten oder erst viel später an der Reihe sind, wird keine Schätzung angezeigt.

### Personen mit deinem API-Schlüssel hinzufügen

Mit einem Schlüssel mit Lese- und Bearbeitungszugriff können Zapier, Make oder dein eigenes Skript Personen hinzufügen. Drücke in der Sequenz unter **Wer Personen hinzufügen kann** auf **Neuer Schlüssel**. Dadurch wird ein Schlüssel mit Lese- und Bearbeitungszugriff erstellt, der nach der Sequenz benannt ist und ein Jahr gültig ist. Er wird automatisch ausgewählt. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Speichere die Änderungen oder genehmige die Sequenz erneut, falls sie aktiviert ist. Ein Schlüssel, den du unter **Einstellungen**, **Apps** erstellt hast, wird ebenfalls in derselben Liste angezeigt. Sende dann eine Anfrage pro Person:

- `POST` an die `/mcp`-Adresse deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Text der Anfrage: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn sie es verwenden, wird eine Person ohne diesen Wert übersprungen und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts, auch nicht ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Danach steht in der Antwort, wann es wieder funktioniert.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. Für eine Sequenz, deren Texte den Wert verwenden, gibt `needs_personal_line` ihn zurück. Eine verbundene KI kann in „Fragen“ dieselben beiden Tools verwenden. KIs mit Lese- und Bearbeitungszugriff, etwa ChatGPT oder Claude, werden ebenfalls unter **Wer Personen hinzufügen kann** angezeigt. Wenn sie ausgewählt sind, können sie auf dieselbe Weise Personen hinzufügen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann **Verbinden**.
3. Drücke **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Gehe zu **Weitere Quellen**, öffne LinkedIn, melde dich an, wenn du dazu aufgefordert wirst, und drücke dann **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke **Anmelden**. Während du den Code eingibst, bleibt die Seite geöffnet.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, führe sie im Browser deiner Machine durch.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, dann LinkedIn, **Details** und anschließend **Trennen**. Das Lesen wird beendet. Bereits übertragene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite neben LinkedIn auf **Entfernen** drücken.

## Bei LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmeldung und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung im Browser deiner Machine ab.
