---
title: LinkedIn
area: connections
summary: Deine LinkedIn-Nachrichten, gelesen im eigenen angemeldeten Browser deiner Machine. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 39e672638573ec11
---
## Was sie liest

Deine LinkedIn-Nachrichten. Deine Machine liest sie gelegentlich während deiner Wachzeit in ihrem eigenen Browser, in dem du angemeldet bist. Sie markiert nichts als gelesen. Auch Antworten in archivierten Unterhaltungen und Nachrichtenanfragen werden erfasst. Spam bleibt außen vor.

## Positionen und Unternehmen

Außerdem hält sie die Positionen und Unternehmen deiner LinkedIn-Kontakte aus deiner Kontaktliste auf dem neuesten Stand, sofern sie bereits in deinem Graph sind. Sie öffnet keine Profile und fügt keine neuen Personen hinzu. Wenn sich die Position oder das Unternehmen einer Person ändert, wird das in ihrer Chronik angezeigt, zum Beispiel: „Jetzt Head of Sales bei Acme, vorher Sales Lead bei Acme“.

Die Position stammt aus der Überschrift im Profil, zum Beispiel „Head of Sales bei Acme“ oder „VP Sales and Strategy“, und ist nie ein Slogan. Die Person wird über den Profillink oder anhand des Namens und Unternehmens gefunden. Wenn kein Unternehmen zum Abgleichen vorhanden ist, reicht ein vollständiger Name, den nur eine Person in deinem Graph hat. Auf ihrer Seite wird auch angezeigt, seit wann ihr verbunden seid.

Sie liest sehr langsam: eine Seite nach der anderen, mit mehreren Minuten Abstand, ein paar Dutzend Seiten am Tag und nur tagsüber. Für etwa 3.000 Kontakte braucht sie ungefähr vier Tage. Wenn LinkedIn sie ausbremst, wartet sie bis zum nächsten Tag.

## Was sie senden kann

Eine Antwort auf eine Nachricht oder eine neue Nachricht an ein Profil, das du angibst, und erst, nachdem du sie bei der Aufgabe freigegeben hast. Bis dahin erstellt sie nur Entwürfe. Die einzige Ausnahme ist die folgende LinkedIn-Begrüßung, sobald du ihre Texte freigegeben hast.

LinkedIn bietet keine offizielle Möglichkeit dafür. Das Lesen und gelegentliche Senden einer von dir freigegebenen Nachricht führen sehr wahrscheinlich zu keinen Problemen. Massenhaftes oder automatisiertes Senden kann dazu führen, dass ein Konto gesperrt wird.

## LinkedIn-Begrüßung

Noch nicht auf jeder Machine verfügbar. Sie begrüßt Personen, die eine deiner Verbindungen hinzufügt, ähnlich wie bei einem Anmeldeschritt in Zapier: zuerst eine Kontaktanfrage mit einer Notiz, dann zwei Stunden nach der Annahme eine Nachricht und drei Tage später eine weitere.

1. Drücke auf der LinkedIn-Karte unter **Verbindungen** auf **Einrichten**.
2. Verfasse die Notiz und die beiden Nachrichten. Setze first_name in geschweifte Klammern an die Stelle des Vornamens. Sonst ändert sich nichts.
3. Lege fest, wie viele Einladungen pro Tag gesendet werden sollen, und wähle den Schlüssel, mit dem Personen hinzugefügt werden (**Einstellungen**, **Apps**, **Schlüssel hinzufügen**, mit „Lesen und Bearbeiten“).
4. Drücke auf **Genehmigen und aktivieren**.

Danach sendet sie diese Nachrichten selbstständig während deiner Arbeitszeiten. Sie überspringt Personen, mit denen du bereits verbunden bist oder denen du schon eine Einladung geschickt hast. Außerdem hört sie bei einer Person auf, wenn diese dir schreibt oder ihr Profil einen anderen Namen hat. Jede Einladung und Nachricht wird unter „Aktivität“ angezeigt.

Wenn du einen Text änderst, wird die Funktion pausiert, bis du ihn erneut freigibst. Auch „Vorsicht“ pausiert sie. Dasselbe passiert, wenn LinkedIn deine Machine abmeldet oder eine Sicherheitsprüfung verlangt. Auf der Karte steht der Grund. Dort findest du auch **Pausieren** und **Stoppen**.

Der Schlüssel startet die Funktion für jemanden mit dem Tool `start_linkedin_welcome` und übergibt `name` und `linkedin_url`.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle LinkedIn.
2. Wähle **Arbeit** (mit dem zugehörigen Unternehmen) oder **Privat** und drücke dann auf **Verbinden**.
3. Drücke auf **Bei LinkedIn anmelden** und melde dich im Browser deiner Machine an. Sobald du angemeldet bist, wird die Verbindung automatisch hergestellt.

Bei einer gehosteten Machine funktioniert auch deine Einrichtungsseite unter app.themachine.computer/setup: Öffne **Weitere Quellen**, wähle LinkedIn und melde dich an, wenn du dazu aufgefordert wirst. Drücke dann auf **Verbinden**. Auf deinem eigenen Computer erledigt `assistant connect linkedin` dasselbe im Terminal.

Für ein zweites LinkedIn-Konto wird ein eigener Browser verwendet. Wenn LinkedIn deine Machine abmeldet, lies den Artikel [Von einer Website abgemeldet](signed-out.md).

## Wenn LinkedIn einen Code verlangt

Wenn sich deine Machine zum ersten Mal anmeldet, schickt LinkedIn oft einen Code per E-Mail. Gib ihn im Anmeldedialog unter **Code** ein und drücke auf **Anmelden**. Die Seite bleibt während der Eingabe geöffnet.

Wenn LinkedIn wieder zum Anfang zurückkehrt oder zwei Minuten lang nichts passiert, warte eine Minute und drücke auf **Erneut versuchen**. Wenn LinkedIn eine Roboterprüfung anzeigt, schließe sie im Browser deiner Machine ab.

## Verbindung trennen

- Im Dashboard: Öffne **Verbindungen**, wähle LinkedIn und dann **Details** und drücke auf **Trennen**. Die Nachrichten werden nicht mehr gelesen. Bereits übernommene Inhalte bleiben erhalten.
- Bei einer gehosteten Machine kannst du LinkedIn auch über **Entfernen** neben dem Eintrag auf deiner Einrichtungsseite entfernen.

## Bei LinkedIn abmelden

Öffne in LinkedIn „Einstellungen“, „Anmelden und Sicherheit“ und „Wo du angemeldet bist“. Melde dort die Sitzung des Browsers deiner Machine ab.
