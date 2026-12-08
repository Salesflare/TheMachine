---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihr Status, neue Quellen hinzufügen und Verbindungen trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b7398ec52b046278
---
## So steht es um deine Quellen

Im Tab „**Verbindungen**“ sind deine Quellen nach Art sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**. Tippe auf dem Handy auf eine Quellenart, um sie zu öffnen, und auf „**Verbindungen**“, um zurückzugehen. Eine Quellenart mit einer Quelle, die dich braucht, wird zuerst angezeigt. Jede Quelle erscheint als Zeile: mit ihrem Status (Verbunden, Wartet auf die erste Synchronisierung, Verbindet sich automatisch neu oder Braucht deine Hilfe) und den zuletzt eingegangenen Inhalten. Tippe darauf, um die Karte und **Details** zu öffnen.

Eine fehlgeschlagene Synchronisierung, die durch eine spätere ausgeglichen wurde, wird grau angezeigt. Nur ein Fehler, der weiterhin der neueste ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Die Zähler zeigen alles, was die Quelle eingebracht hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender zählen sie die Termine.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es benennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder der Person, zu der Signal oder Telegram gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, außerdem die Adresse oder der Benutzername, falls der Name das noch nicht erkennen lässt. Haben zwei Quellen derselben Art denselben Namen, wird auch angezeigt, woran du sie unterscheiden kannst, zum Beispiel Slack oder X oder die Adresse des Arbeitsbereichs.

Jede Quelle beschreibt in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie erst aktiv wird, wenn du auf „**Senden**“ tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Quellenart (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter „**Weitere hinzufügen**“ eine Quelle aus. Wenn noch keine Quelle verbunden ist, findest du die Auswahl unter der Liste. Zuletzt folgen die Sammeloptionen: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und ist deshalb unter Kalender zu finden.

Jede Quellenart bietet nur die dazugehörigen Quellen. Auf einer gehosteten Machine findest du unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Jede Quellenart endet mit **Quelle fehlt? Frag danach.** Ist das Formular einer Quelle geöffnet, werden nur das Formular und „**Zurück**“ angezeigt.

„**Für dich vorgeschlagen**“ erscheint oben auf der Seite „**Verbindungen**“, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund wird in einer Zeile genannt: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Inhalte werden auf deiner Machine gezählt. Nichts davon wird nach außen übertragen. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meeting-Notizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird daher auch die andere verbunden.

In der Liste steht, wenn du eine Quelle bereits verbunden hast, samt zugehörigem Konto. Wähle sie aus, um eine weitere daneben hinzuzufügen. Das Formular weist darauf hin und verlinkt die bereits verbundene Quelle.

Gib die benötigten Angaben ein, zum Beispiel einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem Namen deiner Firma oder **Privat** (bei E-Mails und Kalendern wirst du nur gefragt, wenn die Adresse keine Zuordnung erkennen lässt) und tippe auf „**Verbinden**“. Bei einer Website wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Sobald du angemeldet bist, wird automatisch fortgefahren. Bei GitHub, WhatsApp und Codex wird ein Code zum Eingeben angezeigt, bei Telegram-Chats und Signal-Chats ein QR-Code zum Scannen.

Mit „**Abbrechen**“ wird das Hinzufügen beendet. Hast du die Einrichtung vorher verlassen? Öffne „**Verbindungen**“ einfach auf einem beliebigen Gerät wieder. Du kannst dann beim selben Schritt weitermachen. Nach dem Verbinden beginnt deine Machine sofort mit dem Lesen und zeigt dir den Status der ersten Synchronisierung.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück, das dir den Status anzeigt. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird der Code ebenfalls hier angezeigt.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf „**Diese Machine koppeln**“. Bei manchen Quellen gibt es auch eine andere Möglichkeit, etwa eine eigene App oder einen Schlüssel.

„**Neu verbinden**“ bei einer Quelle oder unter „**Braucht dich**“ öffnet dasselbe Formular. Auf deinem eigenen Computer erledigt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle ist entweder beruflich (für eine Firma, die du benennst) oder privat. Ändere das unter **Details**: Im Menü findest du deine Firmen, **Privat** und **Arbeit, andere Firma…**. **Geschätzt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse ermittelt hat. Aufgaben für die Arbeit warten bis zu deinen Arbeitstagen.

Bei E-Mails und Kalendern von Google und Microsoft wird die Zuordnung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als beruflich. Ist die Zuordnung nicht eindeutig, wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Weisen spätere E-Mails auf die andere Zuordnung hin, fragt dich die Aufgabe „**Hol mehr aus The Machine heraus**“ einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Inhalte einbringen (daraus werden Aufgaben), Aufgaben für dich ausführen (ein Dokument lesen oder nach deiner Zustimmung etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Möglichkeit einen Schalter, der mit den jeweiligen Begriffen der Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) sowie **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Ein Schalter bleibt immer eingeschaltet. Um beide Funktionen zu stoppen, musst du die Verbindung trennen. Bei Chats, Aufgaben-Apps und Obsidian gibt es nur den zweiten Schalter. Alles, was sie einbringen, wird immer übernommen.

Ist der erste Schalter ausgeschaltet, wird nichts synchronisiert. Ist der zweite ausgeschaltet, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und dann **Details**. Tippe anschließend auf „**Trennen**“. Die Quelle wird nicht mehr gelesen. Bereits eingebrachte Inhalte bleiben erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung auf deiner Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** siehst du die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, samt Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto wird unter seiner jeweiligen Quellenart aufgeführt: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Aktiviere bei der Anmeldung auf Websites wie LinkedIn oder X das Kontrollkästchen **Für nächstes Mal speichern**. Unter **Anmeldungen** werden die Anmeldungen dann aufgelistet. Wenn eine Website deine Machine abmeldet, meldet sie sich mit einem Tipp wieder an. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Bei einer Website können mehrere Konten gespeichert sein, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** beginnt mit der Seite der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal mit ihren Konten darunter aufgeführt: mit dem Benutzernamen und einem Menü für die jeweilige Zuordnung. Du kannst die Zuordnung jederzeit dort ändern. Bei Anmeldungen, die vor der Einführung von Konten gespeichert wurden, steht **Arbeit oder privat?**, bis du eine Zuordnung auswählst. Ändere die Zuordnung einer Anmeldung, und eine Aufgabe, die sie verwendet hat, fragt erneut nach.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. Eine Zeile zeigt, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir eine E-Mail mit einem Link zur Bestätigung des Exports. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht auf die Eingabestelle vergrößert. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte angezeigt, mit denen du den Vorgang selbst abschließt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie anschließend aus. Ist `op` von 1Password auf deiner Machine angemeldet, werden die Daten stattdessen von dort gelesen (bei `lpass` von LastPass ebenso).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche die Datei, sobald du fertig bist.

Wähle anschließend die Anmeldungen aus, die du behalten möchtest. Deine Machine meldet sich niemals für dich bei deinem Passwortmanager an, gibt dessen Masterpasswort weder ein noch liest sie es und zeigt der Assistentin auch nicht die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die dazugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was dabei gefunden wurde. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Zu jeder Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin erfährst du, was sie liest und was sie senden kann.
