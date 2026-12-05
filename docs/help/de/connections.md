---
title: Verbindungen
area: connections
summary: Deine Quellen an einem Ort: Sieh, wie es um sie steht, füge eine neue hinzu oder trenne eine Verbindung.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f500a88455b30ef0
---
## So steht es um deine Verbindungen

Auf dem Tab **Verbindungen** sind deine Quellen nach Art sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle ist eine Zeile: Sie zeigt, wie es um sie steht (Verbunden, Erster Abgleich steht noch aus, Automatische erneute Verbindung läuft oder Braucht deine Hilfe) und was zuletzt eingegangen ist. Tippe darauf, um die Karte und **Details** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, mit dem Zeitpunkt des nächsten Versuchs.

Die Zahlen zeigen alles, was die Quelle eingebracht hat, auch den Inhalt aus dem [Verlauf](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender wird die Zahl der Termine angezeigt.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es nennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder danach, wem das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Nutzername, falls der Name das nicht schon erkennen lässt. Haben zwei Quellen derselben Art denselben Namen, wird zusätzlich angezeigt, woran du sie unterscheiden kannst, zum Beispiel an Slack oder X oder an der Adresse des Arbeitsbereichs.

In einer Zeile steht auch, was die Quelle einbringt und, falls sie etwas ausführen kann, dass sie erst tätig wird, wenn du auf **Senden** drückst oder etwas bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du die Auswahl unter der Liste. Am Ende stehen Sammeloptionen: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und ist deshalb unter Kalender zu finden.

Jede Art zeigt nur die passenden Quellen an. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jeder Art steht am Ende **Quelle fehlt? Frag danach.** Solange das Formular einer Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** erscheint oben auf der Seite **Verbindungen**, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine Einrichtung, die nicht abgeschlossen wurde. Die Quelle bleibt außerdem in ihrer Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Informationen werden auf deiner Machine gezählt und verlassen sie nicht. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams erscheint zweimal: unter **Chat** für die Chats und unter **Meetings** als **Teams-Meetings** für die Meetingnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird also auch die andere verbunden.

In der Liste steht, wenn du eine Quelle schon verbunden hast, und welches Konto du verwendest. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Das Formular weist darauf hin und verlinkt auf die bereits verbundene Quelle.

Gib die erforderlichen Angaben ein, etwa einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem Namen des Unternehmens oder **Privat** (bei E-Mail und Kalender wirst du nur gefragt, wenn sich das nicht aus der Adresse ergibt) und drücke auf **Verbinden**. Bei Websites wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Sobald du angemeldet bist, geht es automatisch weiter. GitHub, WhatsApp und Codex zeigen einen Code zur Eingabe an, Telegram- und Signal-Chats einen QR-Code zum Scannen.

Mit **Abbrechen** wird das Hinzufügen beendet. Hast du den Vorgang verlassen, bevor er abgeschlossen war? Öffne **Verbindungen** auf einem beliebigen Gerät erneut. Der Vorgang wird an derselben Stelle fortgesetzt. Sobald die Quelle verbunden ist, beginnt deine Machine sofort, sie zu lesen, und zeigt dir den Fortschritt des ersten Abgleichs.

Auf einer gehosteten Machine kannst du dich direkt hier bei Quellen anmelden, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und drücke auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück, wo du siehst, wie es gelaufen ist. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird der Code ebenfalls hier angezeigt.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Drücke beim ersten Mal auf **Diese Machine koppeln**. Manche Quellen bieten auch eine andere Möglichkeit, etwa deine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** wird dasselbe Formular geöffnet. Auf deinem eigenen Computer kannst du dafür auch `assistant connect` in einem Terminal ausführen.

## Arbeit oder privat

Jede Quelle wird als beruflich (für ein Unternehmen, das du angibst) oder privat geführt. Ändere das unter **Details**: Das Menü enthält jedes deiner Unternehmen, **Privat** und **Arbeit, andere Firma…**. **Geschätzt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse ermittelt hat. Aufgaben für die Arbeit warten bis zu deinen Arbeitstagen.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse festgelegt, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als beruflich. Andernfalls wirst du einmal direkt nach der Anmeldung gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Wenn in späteren E-Mails eine andere Zuordnung erkennbar ist, fragt dich die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Funktionen

Eine Quelle kann Inhalte einbringen (daraus werden Aufgaben), Aufgaben für dich erledigen (ein Dokument lesen oder nach deiner Freigabe etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Funktion einen Schalter, der mit den eigenen Worten der Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Kalender: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Kommentare und Erwähnungen lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Ein Schalter bleibt immer an. Wenn du beides stoppen möchtest, trenne die Verbindung. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Alles, was diese Quellen einbringen, kommt immer an.

Ist der erste Schalter aus, wird nichts abgeglichen. Ist der zweite Schalter aus, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und wähle **Details** und dann **Trennen**. Sie wird nicht mehr gelesen. Was sie bereits eingebracht hat, bleibt erhalten. Auf einer gehosteten Machine steht bei einer Quelle, deren Anmeldung auf deiner Einrichtungsseite gespeichert ist (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗**. Damit wird deine Einrichtungsseite geöffnet.

Unter **Kürzlich getrennt** stehen die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, mit dem jeweiligen Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto erscheint unter seiner Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du bei der Anmeldung **Für nächstes Mal speichern** auswählen. Die Website erscheint dann unter **Anmeldungen**. Wenn sie deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** übernimmt zunächst die Zuordnung der Aufgabe. Mit **Anderer Name …** kannst du selbst einen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches das ist, wirst du einmal im Dialog gefragt und die Auswahl für diese Aufgabe gespeichert.

Unter **Anmeldungen** wird jede Website einmal aufgeführt, darunter die zugehörigen Konten mit Nutzernamen und einem Menü für die Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, steht **Arbeit oder privat?**, bis du eine Auswahl triffst. Eine Aufgabe, die eine Anmeldung verwendet hat, fragt erneut nach, wenn du ihre Zuordnung änderst.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an, und deine Machine klickt sich bis zum Export durch. In einer Zeile steht, was du noch tun musst, etwa dein Masterpasswort eingeben. LastPass schickt dir per E-Mail einen Link zur Bestätigung des Exports. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eintrifft. Andernfalls wirst du gebeten, den Export erneut zu bestätigen. Auf einem Handy wird die Ansicht auf das Eingabefeld vergrößert. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte angezeigt, mit denen du den Vorgang manuell abschließt. Deine Machine übernimmt die Datei, liest sie einmal und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie dann aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, werden die Daten stattdessen von dort gelesen (bei LastPass auch über `lpass`).
- **Aus einer Exportdatei**: Wähle eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, wenn du fertig bist.

Wähle dann aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet dich nie bei deinem Passwortmanager an, gibt dein Masterpasswort nie ein, liest es nie und zeigt die Seite auch der Assistentin nicht. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was dabei gefunden wurde. Siehe [Keine neue Aufgabe](reviews-paused.md).

Zu jeder Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin steht, was sie liest und was sie senden kann.
