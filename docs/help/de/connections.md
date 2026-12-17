---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihren Status sehen, eine neue hinzufügen oder eine Verbindung trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: ffa2cda150d048b3
---
## So läuft’s

Der Tab **Verbindungen** listet deine Quellen nach Art auf. Unter einer Trennlinie findest du **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle erscheint als Zeile: mit ihrem Status (Verbunden, Wartet auf den ersten Abgleich, Verbindet sich automatisch erneut oder Braucht deine Hilfe) und den zuletzt eingegangenen Daten. Tippe darauf, um die Karte und **Details** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der noch der aktuellste ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein Connector, den deine Machine selbst eingerichtet hat, wartet zwischen gewöhnlichen Lesevorgängen mindestens eine Minute. Wenn mehr abzurufen ist, kann er schneller lesen. Bringen mehrere Lesevorgänge hintereinander nichts Neues, kehrt er zu seinem üblichen Tempo zurück.

Die Anzahl zeigt alles, was die Quelle abgerufen hat, einschließlich ihres [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es benennt: mit deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder dem Namen der Person, zu der Signal oder Telegram gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat** und zusätzlich die Adresse oder der Benutzername, falls der Name das nicht bereits erkennen lässt. Haben zwei Quellen derselben Art denselben Namen, steht auch dabei, woran du sie unterscheiden kannst, zum Beispiel an Slack oder X oder an der Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie abruft und, falls sie Aktionen ausführen kann, dass sie das erst tut, wenn du auf **Senden** tippst oder es bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du die Optionen unter der Liste. Die allgemeine Option steht jeweils am Ende: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und steht deshalb unter Kalender.

Jede Art zeigt nur Quellen an, die dazu gehören. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jeder Art findest du am Ende **Quelle fehlt? Frag danach.** Solange das Formular einer Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

Wenn deine Machine einen Grund erkennt, eine Quelle hinzuzufügen, erscheint oben in **Verbindungen** der Bereich **Für dich vorgeschlagen**. Dort wird der Grund in einer Zeile genannt: zum Beispiel E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Angaben werden auf deiner Machine gezählt. Nichts davon verlässt sie. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams erscheint zweimal: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Besprechungsnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du also eine verbindest, wird auch die andere verbunden.

Wenn du eine Quelle bereits verbunden hast, wird das in der Liste samt Konto angezeigt. Wähle sie aus, um eine weitere Quelle desselben Typs hinzuzufügen. Das Formular weist darauf hin und enthält einen Link zur bereits verbundenen Quelle.

Gib die erforderlichen Angaben ein, etwa einen Schlüssel oder eine Adresse. Wähle **Arbeit** mit dem Namen des Unternehmens oder **Privat**. Bei E-Mail und Kalender wirst du nur gefragt, wenn sich der Bereich nicht aus der Adresse ergibt. Tippe dann auf **Verbinden**. Bei Websites wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, wird die Einrichtung automatisch fortgesetzt. GitHub, WhatsApp und Codex zeigen einen Code an, den du eingeben musst. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die LinkedIn-Anmeldung hängen bleibt, wähle **Nutze den Browser deiner Machine**, um dort fortzufahren, wo du aufgehört hast.

Mit **Abbrechen** wird das Hinzufügen beendet. Hast du die Einrichtung vorher verlassen? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Die Einrichtung wird dann an derselben Stelle fortgesetzt. Sobald die Quelle verbunden ist, beginnt deine Machine sofort, sie zu lesen, und zeigt den Status des ersten Abgleichs an.

Auf einer gehosteten Machine kannst du dich direkt hier bei Quellen anmelden, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück, das dir das Ergebnis anzeigt. Auch für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy wird der Code hier angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, wird bei der anderen Verbindung weiterhin ihr eigener Code oder ihr Ergebnis angezeigt. Tippe in diesem Formular auf **Zurück**, um die wartende Anmeldung fortzusetzen. Wenn du versuchst, eine andere Quelle hinzuzufügen, deren Einrichtung ebenfalls auf deiner Machine läuft, wirst du aufgefordert, die wartende Einrichtung abzuschließen oder abzubrechen.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Bei manchen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel deine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** öffnest du dasselbe Formular. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird entweder als Arbeit eingestuft, also für ein von dir angegebenes Unternehmen, oder als privat. Ändere die Einstufung unter **Details**: Im Menü stehen deine Unternehmen, **Privat** und **Arbeit, andere Firma…**. **Geschätzt** bedeutet, dass deine Machine die Einstufung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit warten auf deine Arbeitstage.

Bei E-Mail und Kalender von Google und Microsoft wird die Einstufung automatisch anhand der Adresse festgelegt, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Andernfalls wirst du direkt nach der Anmeldung einmal danach gefragt. Mit **Ändern** legst du die Einstufung selbst fest. Wenn deine E-Mails später auf die andere Einstufung hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Daten abrufen, die dann zu Aufgaben werden, Aktionen für deine Aufgaben ausführen, etwa ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern, oder beides. Unter **Details** gibt es für jede Möglichkeit einen Schalter, der mit den eigenen Worten der Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) sowie **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, TickTick, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Einer der Schalter muss eingeschaltet bleiben. Wenn du beide Möglichkeiten beenden willst, trenne die Verbindung. Bei Chat- und Aufgaben-Apps sowie Obsidian gibt es nur den zweiten Schalter. Was sie abrufen, wird immer übernommen.

Wenn der erste Schalter ausgeschaltet ist, wird nichts abgeglichen. Wenn der zweite ausgeschaltet ist, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und dann **Details**. Tippe anschließend auf **Trennen**. Die Quelle wird nicht mehr gelesen. Bereits abgerufene Daten bleiben erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung über deine Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** werden die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten aufgeführt, die du in den letzten 30 Tagen entfernt hast, samt Zeitpunkt. Bis der Dienst die Trennung bestätigt, wird **Ausstehend** angezeigt und die Bestätigung weiterhin angefragt. Ein Google-Konto wird nur einmal aufgeführt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jede Quelle erscheint unter ihrer eigenen Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Wenn du dich bei Websites wie LinkedIn oder X anmeldest, aktiviere **Für nächstes Mal speichern**. Unter **Anmeldungen** werden sie dann aufgelistet. Wenn eine Website deine Machine abmeldet, kann sie sich mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Bei einer Website können mehrere Konten gespeichert sein, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** übernimmt zunächst die Einstufung der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Wenn nicht klar ist, welches Konto passt, fragt der Dialog einmal danach und merkt sich die Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal mit ihren Konten darunter aufgeführt: mit dem Benutzernamen und einem Menü für die Einstufung. Du kannst die Einstufung dort jederzeit ändern. Bei Anmeldungen, die vor der Einführung von Konten gespeichert wurden, wird **Arbeit oder privat?** angezeigt, bis du eine Einstufung auswählst. Wenn du die Einstufung änderst, wählt eine Aufgabe, die diese Anmeldung verwendet hat, erneut ein Konto aus.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite des Dienstes wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** einer Aufgabe. Melde dich dort an. Deine Machine klickt dann weiter bis zum Export. Eine Zeile zeigt dir, was du noch tun musst, etwa dein Masterpasswort eingeben. LastPass sendet dir einen Link zur Bestätigung des Exports per E-Mail. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eintrifft. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf einem Handy wird die Ansicht so vergrößert, dass die Stelle angezeigt wird, an der du etwas eingeben musst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschluss angezeigt. Deine Machine übernimmt die Datei, liest sie einmal und löscht sie anschließend.
- **1Password**: Exportiere eine CSV-Datei aus der 1Password-App auf einem Computer und wähle dann die Datei aus. Wenn 1Password `op` auf deiner Machine angemeldet ist, liest es die Daten stattdessen von dort. Dasselbe gilt für `lpass` von LastPass.
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche die Datei, sobald du fertig bist.

Wähle anschließend aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet dich nie selbst bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es und zeigt dem Assistenten auch nie die Seite an. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für ihre eigene Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und auch nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und was bei jeder davon gefunden wurde. Siehe [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin erfährst du, was sie liest und was sie senden kann.
