---
title: Verbindungen
area: connections
summary: Alle Quellen an einem Ort: Status prüfen, neue hinzufügen oder trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: aa0ea9a16d7dbaf9
---
## Status

Der Tab „**Verbindungen**“ zeigt deine Quellen nach Art sortiert an. Darunter findest du „**Anmeldungen**“ und „**Prüfungen**“. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf „**Verbindungen**“, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle erscheint als Zeile mit ihrem Status (Verbunden, Wartet auf ersten Sync, Verbindet sich automatisch neu oder Deine Hilfe ist erforderlich) und den zuletzt eingegangenen Daten. Tippe darauf, um die Karte und „**Details**“ zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein Connector, den deine Machine eingerichtet hat, wartet zwischen normalen Lesevorgängen mindestens eine Minute. Wenn es mehr einzulesen gibt, kann er schneller lesen. Wenn mehrere Lesevorgänge nichts Neues ergeben, kehrt er zu seinem gewohnten Tempo zurück.

Die Zähler zeigen alles, was eingelesen wurde, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender zählen die Termine.

Jede Quelle ist nach ihrem Konto benannt, so wie der jeweilige Dienst es angibt: mit deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder dem Namen der Person, zu der das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst „**Arbeit**“ oder „**Privat**“ und außerdem die Adresse oder der Nutzername, sofern sie nicht schon aus dem Namen hervorgehen. Wenn zwei Quellen derselben Art denselben Namen haben, wird auch angegeben, woran du sie unterscheiden kannst, zum Beispiel an Slack oder X oder an der Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einliest und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du auf „**Senden**“ tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art („**E-Mail**“, „Kalender“, „**Chat**“, „**Meetings**“, „**Dokumente und Dateien**“, „**Kunden**“, „**Projekte und Aufgaben**“, „**Code**“, „**Andere**“) und wähle unter „**Weitere hinzufügen**“ eine Quelle aus. Wenn noch keine verbunden ist, findest du die Quellen auch unter der Liste. Zuletzt kommt jeweils eine allgemeine Option: „**Andere E-Mail**“ unter E-Mail sowie „**Kalenderlink (ICS)**“ und „**Anderer Kalender**“ unter Kalender. Exchange Server liest Meetings ein und ist deshalb unter Kalender zu finden.

Jede Art bietet nur die Quellen, die zu ihr gehören. Auf einer gehosteten Machine findest du unter „**E-Mail**“ außerdem „**Google verbinden**“, „**Microsoft verbinden**“ und „**Andere E-Mail verbinden**“. Jede Art endet mit „Quelle fehlt? Sag uns Bescheid.“ Solange das Formular einer Quelle geöffnet ist, werden nur das Formular und „**Zurück**“ angezeigt.

„**Für dich vorgeschlagen**“ erscheint oben unter „**Verbindungen**“, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund wird in einer Zeile genannt: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als „**Vorgeschlagen**“ markiert. Diese Daten werden auf deiner Machine gezählt und verlassen sie nicht. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter „**Chat**“ für Chats und unter „**Meetings**“ als „**Teams-Meetings**“ für Besprechungsnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird deshalb auch die andere verbunden.

Wenn du eine Quelle bereits verbunden hast, wird sie mit ihrem Konto in der Liste angezeigt. Wähle sie aus, um eine weitere daneben hinzuzufügen. Das Formular weist darauf hin und verlinkt auf die bereits verbundene Quelle.

Gib die erforderlichen Angaben ein, zum Beispiel einen Schlüssel oder eine Adresse. Wähle „**Arbeit**“ mit dem Namen des Unternehmens oder „**Privat**“. Bei E-Mail-Konten und Kalendern wirst du nur gefragt, wenn sich die Zuordnung nicht aus der Adresse ergibt. Tippe dann auf „**Verbinden**“. Bei Websites wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Sobald du angemeldet bist, läuft die Einrichtung automatisch weiter. Bei GitHub, WhatsApp und Codex wird ein Code zum Eingeben angezeigt. Für Telegram- und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die LinkedIn-Anmeldung hängen bleibt, wähle „**Nutze den Browser deiner Machine**“, um dort weiterzumachen, wo du aufgehört hast.

Mit „**Abbrechen**“ wird der Vorgang beendet. Hast du die Einrichtung vorher verlassen? Öffne „**Verbindungen**“ erneut, auf einem beliebigen Gerät, und der Vorgang wird an derselben Stelle fortgesetzt. Nach dem Verbinden beginnt deine Machine sofort mit dem Einlesen und zeigt dir den Status des ersten Syncs.

Auf einer gehosteten Machine meldest du dich Quellen mit eigener Anmeldung direkt hier an: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle „**Arbeit**“ oder „**Privat**“ und tippe auf die Anmeldeschaltfläche, zum Beispiel „Mit Google anmelden“. Du kehrst zu diesem Formular zurück, in dem das Ergebnis angezeigt wird. Auch für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy wird der Code hier angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Tippe in diesem Formular auf „**Zurück**“, um mit der ausstehenden Anmeldung fortzufahren. Wenn du versuchst, eine andere Quelle hinzuzufügen, deren Einrichtung ebenfalls auf deiner Machine läuft, wirst du aufgefordert, die ausstehende Einrichtung abzuschließen oder zu beenden.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf „**Diese Machine koppeln**“. Für manche Quellen gibt es auch eine andere Möglichkeit, zum Beispiel eine eigene App oder einen Schlüssel.

„**Neu verbinden**“ bei einer Quelle und unter „**Braucht dich**“ öffnet dasselbe Formular. Auf deinem eigenen Computer führt `assistant connect` im Terminal zum selben Ergebnis.

## Arbeit oder privat

Jede Quelle wird als beruflich (für ein Unternehmen, das du angibst) oder privat eingestuft. Ändere die Zuordnung unter „**Details**“: Das Menü enthält deine Unternehmen, „**Privat**“ und „**Arbeit, andere Firma…**“. „Geschätzt“ bedeutet, dass deine Machine die Zuordnung anhand der Adresse bestimmt hat. Aufgaben für die Arbeit warten auf deine Arbeitstage.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse bestimmt, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als beruflich. Eine Adresse mit dem Namen eines Unternehmens, das du bereits für die Arbeit verbunden hast, zum Beispiel acme.io neben acme.com, wird diesem Unternehmen zugeordnet.

Ist die Zuordnung nicht eindeutig, wirst du direkt nach der Anmeldung einmal gefragt. Mit „**Ändern**“ legst du sie selbst fest. Wenn aus späteren E-Mails hervorgeht, dass die andere Zuordnung passt, fragt dich die Aufgabe „**Hol mehr aus The Machine heraus**“ einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Daten einlesen, die dann zu Aufgaben werden, Aktionen für deine Aufgaben ausführen, zum Beispiel ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern, oder beides. Unter „**Details**“ gibt es für jede dieser Möglichkeiten einen Schalter, der mit den eigenen Begriffen der Quelle beschriftet ist:

- E-Mail: „**E-Mails lesen**“ und „**Von dir genehmigte E-Mails senden**“.
- Google Calendar: „**Termine lesen**“ und „**Von dir genehmigte Termine hinzufügen und ändern**“.
- Chats: „**Von dir genehmigte Nachrichten senden**“. Intercom: „**Von dir genehmigte Antworten senden**“.
- Docs und Notion: „**Kommentare und geteilte Beiträge lesen**“ (Notion: „**Seiten und Kommentare lesen**“) und „**Dokumente öffnen und von dir genehmigte Änderungen vornehmen**“ (Notion: „**Seiten öffnen und von dir genehmigte Änderungen vornehmen**“).
- Linear: „**Vorgänge lesen**“ und „**Von dir genehmigte Vorgänge hinzufügen und aktualisieren**“.
- Todoist, TickTick, Microsoft To Do und Google Tasks: „**Aufgaben hinzufügen und abschließen**“.
- Obsidian: „**Von dir genehmigte Notizen bearbeiten**“.

Einer der Schalter bleibt immer eingeschaltet. Wenn du beide Berechtigungen entziehen möchtest, trenne die Verbindung. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Alles, was diese Quellen einlesen, wird immer eingelesen.

Ist der erste Schalter ausgeschaltet, wird nicht synchronisiert. Ist der zweite ausgeschaltet, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist „**Von dir genehmigte Notizen bearbeiten**“ ausgeschaltet, bis du den Schalter aktivierst.

## Quelle entfernen

Öffne die Quelle und wähle „**Details**“ und dann „**Trennen**“. Die Quelle wird nicht mehr eingelesen. Bereits eingelesene Daten bleiben erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung auf der Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), „**Trennen ↗**“ angezeigt. Damit öffnest du die Einrichtungsseite.

Unter „**Kürzlich getrennt**“ werden Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten aufgeführt, die du in den letzten 30 Tagen entfernt hast, samt Zeitpunkt. Bis der Dienst die Trennung bestätigt, wird „Ausstehend“ angezeigt und der Vorgang weiter versucht. Ein Google-Konto wird nur einmal aufgeführt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto erscheint unter seiner eigenen Art: ein Google- oder Microsoft-Konto unter „**E-Mail**“, Slack unter „**Chat**“.

## Gespeicherte Anmeldungen

Aktiviere bei der Anmeldung auf Websites wie LinkedIn oder X die Option „**Für nächstes Mal speichern**“. Danach werden die Anmeldungen unter „**Anmeldungen**“ aufgeführt. Wenn eine Website deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit „**Vergessen**“ entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel „**Arbeit**“ und „**Privat**“. „**Speichern unter**“ übernimmt zunächst die Zuordnung der Aufgabe. Mit „**Anderer Name …**“ kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, fragt ein Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter „**Anmeldungen**“ wird jede Website einmal aufgeführt, mit den Konten darunter: dem Nutzernamen und einem Menü mit der jeweiligen Zuordnung. Dort kannst du die Zuordnung jederzeit ändern. Bei Anmeldungen, die du gespeichert hast, bevor Konten unterstützt wurden, wird „**Arbeit oder privat?**“ angezeigt, bis du eine Zuordnung auswählst. Eine Aufgabe, die diese Anmeldung verwendet hat, fragt erneut nach, wenn du die Zuordnung änderst.

Mit „**Importieren**“ kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- „**LastPass**“, „**Bitwarden**“ oder „**Google Passwortmanager**“: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei „**Ausführen**“ einer Aufgabe. Melde dich dort an. Deine Machine führt dann den Export durch. Eine Zeile zeigt, was du noch erledigen musst, zum Beispiel dein Masterpasswort eingeben. LastPass sendet dir per E-Mail einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du aufgefordert, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht auf die Stelle vergrößert, an der du etwas eingeben musst. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte angezeigt, mit denen du den Export selbst abschließen kannst. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- „**1Password**“: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie anschließend aus. Wenn 1Password mit `op` auf deiner Machine angemeldet ist, werden die Daten stattdessen von dort eingelesen (bei LastPass auch mit `lpass`).
- „**Aus einer Exportdatei**“: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche die Datei, sobald du fertig bist.

Wähle anschließend die Anmeldungen aus, die du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Masterpasswort nie ein oder liest es aus und zeigt der Assistentin nie die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die dazugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter „**Prüfungen**“ siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und was sie jeweils ergeben haben. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel, in dem steht, was sie einliest und was sie senden kann.
