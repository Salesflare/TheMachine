---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: Status prüfen, neue hinzufügen oder trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 7c198b338b3d385a
---
## So geht es ihnen

Im Tab **„Verbindungen“** sind deine Quellen nach Art sortiert. **„Anmeldungen“** und **„Prüfungen“** findest du darunter, durch eine Linie getrennt. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf **„Verbindungen“**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle erscheint in einer Zeile: mit ihrem Status (Verbunden, Wartet auf ersten Abgleich, Verbindet sich automatisch neu oder Deine Hilfe ist nötig) und den zuletzt eingegangenen Inhalten. Tippe auf die Quelle, um ihre Karte und **„Details“** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer Abgleich nachgeholt hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der neueste ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein von deiner Machine erstellter Connector wartet zwischen normalen Lesevorgängen mindestens eine Minute. Wenn mehr Inhalte abzurufen sind, kann er schneller lesen. Bringen mehrere Lesevorgänge nichts Neues, kehrt er zu seinem üblichen Tempo zurück. Wenn sein Code nicht mehr funktioniert, zum Beispiel nach einem Update, ist nur dieser Connector betroffen. Auf seiner Karte steht **Der Code muss aktualisiert werden**. Bitte The Machine im Chat, das Problem zu beheben. Danach liest der Connector automatisch wieder.

Die Zähler zeigen alles, was der Connector eingelesen hat, einschließlich seines [Verlaufs](history.md), die Inhalte der letzten 24 Stunden und alles, was noch nicht geprüft wurde. Bei einem Kalender zählen die Termine.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es angibt: deine Adresse, ein X-Profil, ein Slack-Workspace oder die Person, zu der Signal oder Telegram gehört. Unter dem Namen steht zuerst **„Arbeit“** oder **„Privat“**, dazu die Adresse oder der Benutzername, falls der Name das nicht schon erkennen lässt. Haben zwei Quellen derselben Art denselben Namen, steht auch dabei, woran du sie unterscheiden kannst, zum Beispiel Slack oder X oder die Adresse des Workspace.

Jede Quelle beschreibt außerdem in einer Zeile, welche Inhalte sie einliest und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du **Senden** drückst oder die Aktion bestätigst.

## Eine Quelle hinzufügen

Öffne eine Art (**„E-Mail“**, **„Kalender“**, **„Chat“**, **„Meetings“**, **„Dokumente und Dateien“**, **„Kunden“**, **„Projekte und Aufgaben“**, **„Code“**, **„Andere“**) und wähle unter **„Weitere hinzufügen“** eine Quelle aus. Wenn noch keine Quelle verbunden ist, kannst du sie auch unter der Liste auswählen. Am Ende findest du eine Auffangoption: **„Andere E-Mail“** unter E-Mail sowie **„Kalenderlink (ICS)“** und **„Anderer Kalender“** unter Kalender. Exchange Server liest Meetings ein und steht deshalb unter Kalender.

Jede Art zeigt nur die passenden Quellen an. Bei einer gehosteten Machine findest du unter **„E-Mail“** außerdem **„Google verbinden“**, **„Microsoft verbinden“** und **„Andere E-Mail verbinden“**. Jede Art endet mit **„Quelle fehlt? Bitte schlag sie vor.“** Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und **„Zurück“** angezeigt.

Wenn deine Machine einen Grund für eine Quelle erkennt, erscheint oben in **„Verbindungen“** der Bereich **„Für dich vorgeschlagen“**. Der Grund steht in einer Zeile: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als **„Vorgeschlagen“** gekennzeichnet. Die Zähler beziehen sich auf deine Machine. Es werden keine Daten nach außen übertragen. Eine bereits verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams erscheint zweimal: unter **„Chat“** für Chats und unter **„Meetings“** als **„Teams-Meetings“** für Meeting-Notizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird also auch die andere verbunden.

Bei einer bereits verbundenen Quelle steht das in der Liste, zusammen mit dem Konto. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Im Formular steht, dass du eine weitere hinzufügst, und es enthält einen Link zur bereits verbundenen Quelle.

Gib die erforderlichen Angaben ein, zum Beispiel einen Schlüssel oder eine Adresse. Wähle **„Arbeit“** mit dem Namen deiner Firma oder **„Privat“** aus. Bei E-Mails und Kalendern wirst du nur gefragt, wenn sich das nicht aus der Adresse ergibt. Drücke dann **„Verbinden“**. Bei Websites wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Sobald du angemeldet bist, geht es automatisch weiter. GitHub, WhatsApp und Codex zeigen einen Code an, den du eingeben musst. Bei Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die Anmeldung bei LinkedIn hängen bleibt, wähle **Nutze den Browser deiner Machine**, um dort weiterzumachen, wo du aufgehört hast.

Mit **Abbrechen** beendest du das Hinzufügen. Hast du den Vorgang vor dem Abschluss verlassen? Öffne **„Verbindungen“** erneut, egal auf welchem Gerät. Der Vorgang wird dann an derselben Stelle fortgesetzt. Sobald die Quelle verbunden ist, beginnt deine Machine sofort, sie einzulesen, und zeigt den Status des ersten Abgleichs an.

Bei einer gehosteten Machine erfolgt die Anmeldung für Quellen, die ein eigenes Anmeldeverfahren haben, direkt hier: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **„Arbeit“** oder **„Privat“** und drücke auf die Anmeldeschaltfläche, zum Beispiel **„Mit Google anmelden“**. Danach kehrst du zu diesem Formular zurück, wo du das Ergebnis siehst. Auch die Codes für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy werden hier angezeigt.

Wenn LinkedIn oder X noch darauf wartet, dass du dich anmeldest, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Drücke in diesem Formular auf **Zurück**, um mit der ausstehenden Anmeldung fortzufahren. Wenn du versuchst, eine andere Quelle hinzuzufügen, deren Einrichtung ebenfalls auf deiner Machine läuft, wirst du aufgefordert, die ausstehende Einrichtung abzuschließen oder abzubrechen.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Drücke beim ersten Mal auf **Diese Machine koppeln**. Bei manchen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel über deine eigene App oder einen Schlüssel.

**„Neu verbinden“** bei einer Quelle und unter **„Braucht dich“** öffnet dasselbe Formular. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird als Arbeit (für eine Firma, die du angibst) oder privat eingestuft. Du kannst die Einstellung unter **„Details“** ändern. Das Menü enthält jede deiner Firmen, **„Privat“** und **„Arbeit, andere Firma…“**. **„Geschätzt“** bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit werden an deinen Arbeitstagen fällig.

Bei Google- und Microsoft-E-Mails und -Kalendern richtet sich die Zuordnung nach der Adresse, wenn sie eindeutig ist: Eine Adresse bei einem E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Eine Adresse, die den Namen einer Firma enthält, die du bereits für die Arbeit verbunden hast, zum Beispiel acme.io neben acme.com, wird dieser Firma zugeordnet.

Ist die Zuordnung nicht eindeutig, wirst du direkt nach der Anmeldung einmal gefragt. Mit **„Ändern“** legst du sie selbst fest. Wenn sich später aus den E-Mails ergibt, dass die andere Zuordnung passt, fragt dich die Aufgabe **„Hol mehr aus The Machine heraus“** einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Inhalte einlesen (daraus werden Aufgaben), Aufgaben für dich erledigen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Möglichkeit einen Schalter, jeweils mit der passenden Bezeichnung für die Quelle:

- E-Mails: **„E-Mails lesen“** und **„Von dir genehmigte E-Mails senden“**.
- Google Kalender: **„Termine lesen“** und **„Von dir genehmigte Termine hinzufügen und ändern“**.
- Chats: **„Von dir genehmigte Nachrichten senden“**. Intercom: **„Von dir genehmigte Antworten senden“**.
- Dokumente und Notion: **„Kommentare und geteilte Beiträge lesen“** (Notion: **„Seiten und Kommentare lesen“**) und **„Dokumente öffnen und von dir genehmigte Änderungen vornehmen“** (Notion: **„Seiten öffnen und von dir genehmigte Änderungen vornehmen“**).
- Linear: **„Vorgänge lesen“** und **„Von dir genehmigte Vorgänge hinzufügen und aktualisieren“**.
- Todoist, TickTick, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Ein Schalter bleibt immer eingeschaltet. Wenn du beide Möglichkeiten beenden möchtest, trenne die Quelle. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Eingehende Inhalte werden dort immer eingelesen.

Wenn der erste Schalter ausgeschaltet ist, findet kein Abgleich statt. Ist der zweite ausgeschaltet, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du den Schalter aktivierst.

## Eine Quelle entfernen

Öffne die Quelle und dann **„Details“**. Wähle anschließend **„Trennen“**. Die Quelle wird nicht mehr eingelesen. Bereits eingelesene Inhalte bleiben erhalten. Bei einer gehosteten Machine steht bei Quellen, deren Anmeldung über deine Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **„Trennen ↗“**. Damit öffnest du deine Einrichtungsseite.

Unter **„Kürzlich getrennt“** siehst du die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, sowie den Zeitpunkt. Solange der Dienst die Trennung noch nicht bestätigt hat, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Google Docs eine eigene Anmeldung hatte. Jedes Konto erscheint unter seiner eigenen Art: ein Google- oder Microsoft-Konto unter **„E-Mail“**, Slack unter **„Chat“**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du bei der Anmeldung **„Für nächstes Mal speichern“** aktivieren. Die Anmeldung wird dann unter **„Anmeldungen“** aufgeführt. Wenn eine Website deine Machine abmeldet, meldet sie sich mit einem Tippen wieder an. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **„Vergessen“** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel **„Arbeit“** und **„Privat“**. **„Speichern unter“** übernimmt zunächst die Zuordnung der Aufgabe. Mit **„Anderer Name …“** kannst du einen eigenen Namen eingeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter **„Anmeldungen“** wird jede Website einmal aufgeführt, mit ihren Konten darunter: dem Benutzernamen und einem Menü mit der jeweiligen Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die vor der Einführung von Konten gespeichert wurden, steht **„Arbeit oder privat?“**, bis du eine Auswahl triffst. Eine Aufgabe, die eine Anmeldung verwendet hat, fragt nach der Änderung der Zuordnung erneut nach.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **„LastPass“**, **„Bitwarden“** oder **„Google Passwortmanager“**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, so wie bei **„Ausführen“** einer Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export weiter. Eine Zeile zeigt, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir einen Link, um den Export zu bestätigen. Deine Machine startet den Vorgang einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls fordert sie dich auf, die Bestätigung und den Export erneut auszuführen. Auf dem Handy wird die Ansicht an die Stelle gezoomt, an der du etwas eingibst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **„1Password“**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle anschließend diese Datei aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort ein, ebenso `lpass` von LastPass.
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Wähle anschließend die Anmeldungen aus, die du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es und zeigt der Assistentin auch nicht die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was sie jeweils gefunden haben. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel mit den eingelesenen Inhalten und den möglichen Aktionen.
