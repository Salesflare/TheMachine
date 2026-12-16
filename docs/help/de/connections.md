---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihr Status, neue Quellen hinzufügen oder eine Verbindung trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 27c0bd1c6072fdcc
---
## Status

Im Tab „**Verbindungen**“ sind deine Quellen nach Art sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf „**Verbindungen**“, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle ist eine Zeile: mit ihrem Status (Verbunden, Erster Sync steht aus, Automatische Wiederverbindung oder Braucht deine Hilfe) und den zuletzt eingegangenen Daten. Tippe auf eine Quelle, um ihre Karte und **Details** zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein Connector, den deine Machine erstellt hat, wartet zwischen normalen Lesevorgängen mindestens eine Minute. Wenn mehr Daten anstehen, kann er schneller lesen. Bleibt bei mehreren Lesevorgängen alles Neue aus, kehrt er zu seinem üblichen Tempo zurück.

Die Zähler zeigen alles, was eingegangen ist, einschließlich des [Verlaufs](history.md), die Eingänge der letzten 24 Stunden und alles, was noch nicht geprüft wurde. Bei einem Kalender zählen die Termine.

Jede Quelle ist nach ihrem Konto benannt, so wie der jeweilige Dienst es benennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder danach, wem das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Benutzername, falls der Name das nicht schon verrät. Bei zwei Quellen derselben Art mit demselben Namen steht auch dabei, woran du sie unterscheiden kannst, zum Beispiel an Slack oder X oder an der Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, welche Daten sie einliest und, falls sie Aktionen ausführen kann, dass sie das erst tut, wenn du auf „**Senden**“ drückst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine Quelle verbunden ist, findest du die Auswahl unter der Liste. Zuletzt kommt jeweils eine allgemeine Option: **Andere E-Mail** unter „E-Mail“ sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter „Kalender“. Exchange Server liest Meetings ein und ist deshalb unter „Kalender“ zu finden.

Jede Art bietet nur ihre eigenen Quellen an. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jeder Art findest du ganz unten **Quelle fehlt? Frag danach.** Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und „**Zurück**“ angezeigt.

Oben im Tab „**Verbindungen**“ erscheint **Für dich vorgeschlagen**, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Daten werden auf deiner Machine gezählt und verlassen sie nicht. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meeting-Notizen. Für beide wird dieselbe Microsoft-Anmeldung verwendet. Wenn du eine davon verbindest, wird also auch die andere verbunden.

In der Liste steht, wenn du eine Quelle bereits verbunden hast, samt Konto. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Im Formular steht, dass du eine weitere hinzufügst, und es verlinkt auf die vorhandene.

Gib die benötigten Angaben ein (einen Schlüssel, eine Adresse), wähle **Arbeit** mit dem Namen des Unternehmens oder **Privat** (bei E-Mails und Kalendern wirst du nur gefragt, wenn die Adresse keine eindeutige Zuordnung erlaubt) und drücke auf „**Verbinden**“. Bei einer Website wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, läuft die Einrichtung automatisch weiter. Bei GitHub, WhatsApp und Codex wird ein Code angezeigt, den du eingeben musst. Für Telegram- und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die LinkedIn-Anmeldung hängen bleibt, wähle „**Nutze den Browser deiner Machine**“, um dort weiterzumachen, wo du aufgehört hast.

Mit „**Abbrechen**“ brichst du das Hinzufügen ab. Hast du die Einrichtung vor dem Abschluss verlassen? Öffne „**Verbindungen**“ erneut, auf einem beliebigen Gerät. Die Einrichtung wird beim letzten Schritt fortgesetzt. Sobald die Quelle verbunden ist, liest deine Machine sie sofort ein und zeigt den Status des ersten Syncs an.

Auf einer gehosteten Machine kannst du Quellen mit eigener Anmeldung direkt hier verbinden: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und drücke auf die Anmeldeschaltfläche, zum Beispiel „**Mit Google anmelden**“. Du kommst zurück zu diesem Formular, wo das Ergebnis angezeigt wird. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird der Code ebenfalls hier angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Drücke in diesem Formular auf „**Zurück**“, um mit der ausstehenden Anmeldung fortzufahren. Wenn du versuchst, eine andere Quelle hinzuzufügen, deren Einrichtung ebenfalls auf deiner Machine läuft, wirst du gefragt, ob du die ausstehende Einrichtung abschließen oder abbrechen möchtest.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist: Drücke beim ersten Mal auf „**Diese Machine koppeln**“. Für manche Quellen gibt es auch eine andere Möglichkeit, zum Beispiel über eine eigene App oder einen Schlüssel.

„**Neu verbinden**“ bei einer Quelle und unter **Braucht dich** öffnet dasselbe Formular. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe im Terminal.

## Arbeit oder privat

Jede Quelle wird als Arbeit (für ein Unternehmen, das du angibst) oder privat eingestuft. Du kannst das unter **Details** ändern. Im Menü stehen alle deine Unternehmen, **Privat** und **Arbeit, andere Firma…**. **Geschätzt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit werden für deine Arbeitstage zurückgehalten.

Bei E-Mails und Kalendern von Google und Microsoft wird die Zuordnung automatisch anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Ist die Zuordnung nicht eindeutig, wirst du direkt nach der Anmeldung einmal gefragt. Mit „**Ändern**“ legst du die Zuordnung selbst fest. Wenn E-Mails später auf die andere Zuordnung hindeuten, fragt dich die Aufgabe „**Hol mehr aus The Machine heraus**“ einmal, ob du sie ändern möchtest.

## Funktionen

Eine Quelle kann Daten einlesen (aus den eingehenden Daten werden Aufgaben), Aufgaben für dich ausführen (ein Dokument lesen oder etwas senden, beantworten oder ändern, nachdem du es bestätigt hast) oder beides. Unter **Details** gibt es für jede Funktion einen Schalter, jeweils mit der Formulierung der Quelle:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Ein Schalter bleibt immer eingeschaltet. Um beide Funktionen zu beenden, musst du die Verbindung trennen. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Alles, was diese Quellen einlesen, kommt immer an.

Wenn der erste Schalter ausgeschaltet ist, wird nichts synchronisiert. Wenn der zweite Schalter ausgeschaltet ist, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und dann **Details**. Wähle anschließend „**Trennen**“. Die Quelle wird nicht mehr eingelesen. Bereits eingelesene Daten bleiben erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung über deine Einrichtungsseite läuft (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), „**Trennen ↗**“ angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** stehen die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, samt Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto steht unter seiner eigenen Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Wenn du dich bei Websites wie LinkedIn oder X anmeldest, aktiviere **Für nächstes Mal speichern**. Unter **Anmeldungen** werden die gespeicherten Anmeldungen dann aufgelistet. Wenn dich eine Website bei deiner Machine abmeldet, kannst du sie mit einem Fingertipp wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit „**Vergessen**“ entfernst du eine gespeicherte Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel **Arbeit** und **Privat**. „**Speichern unter**“ beginnt mit der Zuordnung der Aufgabe. Mit „**Anderer Name …**“ kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Wenn das nicht eindeutig ist, fragt dich der Dialog einmal, welches Konto verwendet werden soll, und merkt es sich für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal mit ihren Konten darunter angezeigt: dem Benutzernamen und einem Menü mit der jeweiligen Zuordnung. Du kannst die Zuordnung jederzeit dort ändern. Bei gespeicherten Anmeldungen, die angelegt wurden, bevor es Konten gab, steht **Arbeit oder privat?**, bis du eine Zuordnung auswählst. Eine Aufgabe, die eine Anmeldung verwendet hat, fragt erneut nach, wenn du ihre Zuordnung änderst.

Mit „**Importieren**“ kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei „**Ausführen**“ einer Aufgabe. Melde dich dort an. Deine Machine klickt sich anschließend bis zum Export durch. In einer Zeile steht, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass sendet dir zur Bestätigung des Exports einen Link per E-Mail. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach ankommt. Andernfalls wirst du aufgefordert, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht auf die Stelle vergrößert, an der du etwas eingibst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschluss angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie anschließend.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie anschließend aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, werden die Daten stattdessen von dort eingelesen (bei `lpass` von LastPass ebenfalls).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Aktiviere anschließend die Anmeldungen, die du behalten möchtest. Deine Machine meldet dich niemals für dich bei deinem Passwortmanager an, gibt dein Masterpasswort niemals ein oder liest es aus und zeigt die Seite niemals der Assistentin: Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und was bei jeder davon gefunden wurde. Siehe [Keine neue Aufgabe](reviews-paused.md).

Zu jeder Verbindung gibt es in diesem Abschnitt einen eigenen Artikel, in dem steht, welche Daten sie einliest und was sie senden kann.
