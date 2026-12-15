---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 00be4c664004ad20
---
## Was gelesen wird

Deine LinkedIn-Nachrichten. Deine Machine liest sie hin und wieder während deiner Wachzeiten in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

Im [Posteingang](inbox.md) kennzeichnet **Gelesen** die letzte Nachricht, die LinkedIn als gelesen meldet. The Machine verwendet nur Lesebestätigungen, die LinkedIn bei der üblichen Synchronisierung übermittelt. Wenn LinkedIn keine Lesebestätigung übermittelt, erscheint auch keine Markierung **Gelesen**.

## Titel und Unternehmen

Außerdem hält sie die Titel und Unternehmen deiner LinkedIn-Verbindungen aktuell, die bereits in deinem Graph sind. Dafür nutzt sie deine Verbindungen-Liste. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich der Titel oder das Unternehmen einer Person ändert, steht es in ihrer Zeitleiste, zum Beispiel „Jetzt Head of Sales bei Acme, zuvor Sales Lead bei Acme“.

Der Titel stammt aus der Profilüberschrift, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, niemals aus einem Slogan. Sie findet die Person über den Profillink oder anhand von Name und Unternehmen. Wenn es kein Unternehmen zum Abgleichen gibt, reicht ein vollständiger Name, der in deinem Graph nur einmal vorkommt. Auf der Seite der Person steht außerdem, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit einigen Minuten Abstand, ein paar Dutzend Seiten am Tag und nur tagsüber. Für etwa 3.000 Verbindungen braucht sie ungefähr vier Tage. Wenn LinkedIn widerspricht, wartet sie bis zum nächsten Tag.

## Was gesendet werden kann

Eine Antwort im [Posteingang](inbox.md) oder eine Nachricht, die du bei einer Aufgabe freigibst. Eine Antwort wird gesendet, wenn du auf **Senden** drückst, egal ob im Posteingang oder bei einer Aufgabe. Antworten werden der Reihe nach im angemeldeten Browser deiner Machine gesendet. Während deine Machine ältere Nachrichten liest, können Antworten im Hintergrund einen Tab wiederverwenden. Wenn LinkedIn eine Antwort nicht bestätigt, prüft deine Machine, ob sie angekommen ist, ohne sie erneut zu senden.

Wenn ein Entwurf an ein Profil adressiert ist, führt die Sendevorschau zum öffentlichen Handle des Empfängers. Ist das Handle unbekannt, wird **LinkedIn-Profil** angezeigt.

Die LinkedIn-Begrüßung weiter unten folgt nach Freigabe der Texte ihrem eigenen Zeitplan.

LinkedIn bietet keine offizielle Möglichkeit dafür. Nachrichten zu lesen und gelegentlich eine von dir freigegebene Nachricht zu senden, verursacht sehr wahrscheinlich keine Probleme. Massenhaftes oder automatisiertes Senden kann jedoch zur Sperrung eines Kontos führen.

Reaktionen werden an der Nachricht angezeigt, auf die sie sich beziehen. Reagiere direkt in LinkedIn auf eine Nachricht. Über diese Verbindung können keine Reaktionen gesendet werden.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie ein Anmeldeschritt in Zapier: zuerst eine Verbindungsanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Öffne auf der LinkedIn-Karte unter **Verbindungen** die **LinkedIn-Begrüßung** und drücke auf **Einrichten**.
2. Schreibe die Notiz und die beiden Nachrichten. Füge in eines der drei Felder geschweifte Klammern um `first_name` ein, damit der Vorname der Person eingesetzt wird. Der Zähler für die Notiz schätzt ihre Länge anhand eines langen Vornamens.
3. Lege das tägliche Einladungslimit fest. Wähle unter **Fügt Personen hinzu** den Schlüssel aus, der Personen hinzufügt. Wenn du keinen Read-&-edit-Schlüssel hast, folge **Schlüssel hinzufügen** zu **Einstellungen** und **Apps**.
4. Drücke auf **Genehmigen und aktivieren**.

Danach sendet sie die Nachrichten während deiner Arbeitszeiten automatisch. Personen, mit denen du bereits verbunden bist oder die du schon eingeladen hast, werden übersprungen. Bei einer Person wird der Ablauf angehalten, sobald sie dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird der Ablauf pausiert, bis du ihn erneut freigibst. Bei Problemen wird er ebenfalls pausiert, zum Beispiel wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht dann bei **LinkedIn-Begrüßung**, dass du gebraucht wirst, und warum. **Pausieren** und **Stoppen** sind ebenfalls verfügbar.

Der Schlüssel startet den Ablauf für eine Person mit dem Tool `start_linkedin_welcome` und übergibt ihr `name` und `linkedin_url`.

## LinkedIn-Sequenzen

Noch nicht auf jeder Machine verfügbar. Wo die Funktion verfügbar ist, wird die LinkedIn-Begrüßung oben zu einer deiner Sequenzen. Texte, Personen und Freigabe bleiben dabei erhalten. Eine Sequenz sendet die freigegebenen Schritte automatisch an jede hinzugefügte Person und hält sich dabei an ihre Limits.

Öffne auf der LinkedIn-Karte unter **Verbindungen** die **LinkedIn-Sequenzen**. Im geschlossenen Zustand wird angezeigt, wie viele Sequenzen aktiv oder pausiert sind und wann die nächste Nachricht gesendet wird. Die Ansicht öffnet sich automatisch, wenn eine Sequenz dich braucht. Sonst bleibt sie so, wie du sie verlassen hast.

Drücke auf **Neue Sequenz** und wähle eine der drei Vorlagen:

- **Bestehende Verbindungen anschreiben (2 Nachrichten)**: eine Nachricht und später eine zweite.
- **Verbindungsanfrage oder Nachricht senden, bei Annahme bedanken**: eine Nachricht, wenn ihr bereits verbunden seid. Andernfalls eine Verbindungsanfrage mit einer Notiz und innerhalb einer Stunde nach Annahme eine Dankesnachricht.
- **Neue Anmeldungen begrüßen**: die LinkedIn-Begrüßung.

Jeder Schritt ist eine Einladung, eine Verbindungsanfrage mit optionaler Notiz oder eine Nachricht. Er kann an alle Personen gehen, nur an bereits verbundene oder nur an nicht verbundene. Er wird sofort oder einige Minuten, Stunden oder Tage nach dem vorherigen Schritt oder nach Annahme gesendet. Schritte lassen sich hinzufügen, entfernen und neu anordnen.

Füge `first_name`, `name`, `company` oder `personal_line` in geschweifte Klammern ein, um sie auszufüllen. Personen, für die ein Wert nicht bekannt ist, werden übersprungen. Der Grund wird in der Liste angezeigt.

Drücke auf **Genehmigen und aktivieren**. Die Sequenz wird zuerst gespeichert. Wenn sie nicht aktiviert werden kann, zeigt das Fenster, was du im entsprechenden Feld korrigieren musst. Deine Texte bleiben gespeichert. Ein Platzhalter muss in geschweiften Klammern stehen: Ohne Klammern würde `first_name` als Wort gesendet und wird deshalb nicht akzeptiert. Wenn du das Fenster mit ungespeicherten Änderungen schließt, wirst du zuerst gefragt.

Wenn du einen Text oder Schritt änderst, wird die Sequenz pausiert, bis du sie erneut freigibst.

Ein Limit, das über dem Limit deines Kontos liegt, wird nicht akzeptiert. Erhöhe das Kontolimit zuerst über **Limits** auf der LinkedIn-Karte.

Drücke unter **Personen** auf **Personen hinzufügen** und füge LinkedIn-Profillinks ein, einen pro Zeile. Oder nutze **CSV-Datei hochladen** mit einem Link, Namen und Unternehmen pro Zeile. Bis zu 500 Personen auf einmal. Die Liste zeigt für jede Person ihren Schritt und Status. **Stoppen** beendet die Sequenz für eine Person, mit **Entfernen** wird sie aus der Sequenz genommen.

Der Ablauf für eine Person wird angehalten, wenn sie dir schreibt, bereits eingeladen wurde, ihr Profil nicht gefunden wird, ihr Profil einen anderen Namen hat oder du auf **Stoppen** drückst.

Eine Kurzform des Vornamens gilt als derselbe Name, zum Beispiel Alex für Alexander oder Bob für Robert. In Nachrichten wird der Name verwendet, mit dem die Person hinzugefügt wurde. Wenn der Ablauf angehalten wurde, weil das Profil einen anderen Namen hat, füge die Person mit dem Namen aus ihrem Profil erneut hinzu. Sie macht dort weiter, wo sie aufgehört hat. Bereits gesendete Nachrichten werden nicht erneut gesendet.

### Eine persönliche Zeile

Füge `personal_line` in geschweifte Klammern in eine Einladungsnotiz oder Nachricht ein, um für jede Person einen eigenen Text zu verwenden. Unter der Notiz zeigt das Fenster an, wie viele Zeichen dafür übrig sind.

Wer die Person hinzufügt, schreibt auch die Zeile: du, in einer CSV-Datei mit der Kopfzeile `link,name,company,personal_line`, oder ein Schlüssel, jeweils zusammen mit der Person. Die übrigen Texte gibst du einmal frei. Die Zeile selbst wird so gesendet, wie sie geschrieben wurde, ohne separate Freigabe.

Unter **Personen** werden die Nachrichten jeder Person so angezeigt, wie sie gesendet werden, einschließlich ihrer fett markierten Zeile. Angezeigt wird zuerst, wer eine Zeile benötigt, dann, wer als Nächstes dran ist. Drücke weiter unten auf **Nachrichten anzeigen**. Mit **Zeile bearbeiten** kannst du die Zeile ändern, bis sie gesendet wird. Die Sequenz läuft dabei weiter. **Stoppen** beendet den Ablauf für diese Person. Personen ohne Zeile werden übersprungen. Drücke auf **Zeile schreiben**, damit es weitergeht. Unter „Aktivität“ siehst du, was gesendet wurde.

Eine Zeile besteht aus einfachem Text in einer Zeile und darf höchstens 300 Zeichen lang sein. Platzhalter und Links sind nicht erlaubt. In einer Einladungsnotiz darf sie zusammen mit dem übrigen Text höchstens 200 Zeichen umfassen. Das wird beim Hinzufügen geprüft.

### Limits und Sendezeiten

**Limits** in der Sequenzliste gelten für dein gesamtes LinkedIn-Konto und damit für alle Sequenzen. Antworten im Posteingang zählen ebenfalls dazu:

- Verbindungsanfragen: 20 pro Tag, 5 pro Stunde
- Nachrichten: 50 pro Tag, 10 pro Stunde

Jede Sequenz hat außerdem eigene tägliche und stündliche Limits für neue Personen. Sie dürfen nie über den Kontolimits liegen.

Eine Sequenz sendet während ihrer Sendezeiten. Standardmäßig sind das deine Arbeitszeiten, du kannst aber andere Zeiten festlegen. Die Nachrichten werden gleichmäßig über diesen Zeitraum verteilt, damit nie mehrere auf einmal gesendet werden. Auch ein Schritt, der sofort gesendet werden soll, wartet auf die Sendezeiten. Außerhalb dieser Zeiten wird bei einer Person „Wird um 09:00 gesendet“ angezeigt. Bei überschrittenem Limit steht dort „Wartet auf das Stundenlimit“ oder „Wartet auf das Limit für morgen“. Nichts wird verworfen. Jede Sequenz zeigt den nächsten geplanten Sendezeitpunkt.

### Personen mit deinem API-Schlüssel hinzufügen

Zapier, Make oder dein eigenes Skript kann mit einem Read-&-edit-Schlüssel Personen hinzufügen. Erstelle einen unter **Einstellungen**, **Apps**, aktiviere ihn in der Sequenz unter **Personen mit deinem API-Schlüssel hinzufügen** und gib die Sequenz erneut frei. Sende dann eine Anfrage pro Person:

- `POST` an die `/mcp`-Adresse deiner Machine, mit dem Header `Authorization: Bearer` und deinem Schlüssel sowie `Content-Type: application/json`.
- Der Inhalt: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` und `personal_line` sind optional. Lass `personal_line` weg, wenn die Texte es nicht verwenden. Wenn sie es verwenden, werden Personen ohne entsprechenden Wert übersprungen und die Antwort weist darauf hin.
- Wenn du dieselbe Person zweimal hinzufügst, ändert sich nichts. Das gilt auch für ihre Zeile.
- Ein Schlüssel kann bis zu 500 Personen pro Tag hinzufügen. Personen, die bereits in der Sequenz sind, zählen nicht dazu. Danach steht in der Antwort, wann es wieder funktioniert.

`list_linkedin_sequences` gibt die Namen deiner Sequenzen zurück. `needs_personal_line` gilt für Sequenzen, deren Texte es verwenden. Eine verbundene KI kann dieselben beiden Tools unter „Fragen“ verwenden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn aus.
2. Wähle **Arbeit** (mit dem Unternehmen) oder **Privat** und drücke auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Auf einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Gehe zu **Weitere Quellen**, öffne LinkedIn und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Ein zweites LinkedIn-Konto erhält einen eigenen Browser. Wenn LinkedIn deine Machine abmeldet, findest du Hilfe unter [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Die Seite bleibt geöffnet, während du den Code eingibst.

Wenn LinkedIn zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** LinkedIn, dann **Details** und **Trennen**. Danach werden keine Nachrichten mehr gelesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** drücken.

## Auf LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
