---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: Sieh, wie es ihnen geht, füge eine neue hinzu oder trenne eine Verbindung.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b647e26b49b1ff89
---
## So geht es ihnen

Der Tab **Verbindungen** listet deine Quellen nach Art auf. Darunter findest du **Anmeldungen** und **Prüfungen**. Tippe auf dem Handy auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle steht in einer Zeile: mit ihrem Status (Verbunden, Erster Abgleich steht aus, Automatische Wiederverbindung oder Braucht deine Hilfe) und den zuletzt eingegangenen Daten. Tippe auf die Quelle, um ihre Karte und **Details** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein Connector, den deine Machine erstellt hat, wartet zwischen normalen Lesevorgängen mindestens eine Minute. Wenn er mehr Daten abzurufen hat, kann er schneller lesen. Bringen mehrere Lesevorgänge hintereinander nichts Neues, kehrt er zu seinem üblichen Tempo zurück. Wenn sein Code nicht mehr funktioniert, zum Beispiel nach einem Update, wird nur dieser Connector angehalten. Auf seiner Karte steht **Der Code muss aktualisiert werden**. Bitte The Machine im Chat, den Fehler zu beheben. Danach liest der Connector wieder von selbst.

Die Anzahl zeigt alles, was der Connector abgerufen hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender wird die Anzahl der Termine angezeigt.

Jede Quelle ist nach dem Konto benannt, so wie der jeweilige Dienst es benennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder dem Namen der Person, zu der Signal oder Telegram gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Handle, falls der Name das nicht schon erkennen lässt. Haben zwei Quellen derselben Art denselben Namen, steht außerdem dabei, woran du sie unterscheiden kannst, zum Beispiel an Slack oder X oder an der Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, welche Daten sie abruft und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du auf **Senden** tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du die Auswahl unter der Liste. Die allgemeine Option steht am Ende: **Andere E-Mail** unter E-Mail, **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und steht deshalb unter Kalender.

Jede Art zeigt nur die dazugehörigen Quellen. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jeder Art steht ganz unten **Quelle fehlt? Frag danach.** Solange das Formular für eine Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

Wenn deine Machine einen Grund für eine Quelle erkennt, wird oben in **Verbindungen** der Bereich **Für dich vorgeschlagen** angezeigt. Dazu steht der Grund in einer Zeile: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Daten werden auf deiner Machine gezählt und verlassen sie nicht. Eine bereits verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meetingnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird also auch die andere verbunden.

Bereits verbundene Quellen sind in der Liste mit ihrem Konto gekennzeichnet. Wähle eine aus, um eine weitere Quelle daneben hinzuzufügen. Das Formular weist darauf hin und enthält einen Link zur bereits verbundenen Quelle.

Gib die erforderlichen Angaben ein, zum Beispiel einen Schlüssel oder eine Adresse. Wähle **Arbeit** und das zugehörige Unternehmen oder **Privat**. Bei E-Mails und Kalendern wird diese Auswahl nur abgefragt, wenn die Adresse keinen Hinweis gibt. Tippe dann auf **Verbinden**. Bei Websites wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, wird die Einrichtung automatisch fortgesetzt. GitHub, WhatsApp und Codex zeigen einen Code an, den du eingeben musst. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die LinkedIn-Anmeldung hängen bleibt, wähle **Nutze den Browser deiner Machine**, um dort weiterzumachen, wo du aufgehört hast.

Mit **Abbrechen** wird das Hinzufügen beendet. Hast du den Vorgang vorher verlassen? Öffne **Verbindungen** wieder, egal auf welchem Gerät, um beim selben Schritt fortzufahren. Sobald die Quelle verbunden ist, beginnt deine Machine sofort mit dem Lesen und zeigt dir den Status des ersten Abgleichs.

Auf einer gehosteten Machine meldest du dich für Quellen mit eigener Anmeldung direkt hier an: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück, das dir das Ergebnis anzeigt. Für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy wird der Code ebenfalls hier angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Tippe in diesem Formular auf **Zurück**, um die ausstehende Anmeldung fortzusetzen. Wenn du eine andere Quelle hinzufügen möchtest, deren Einrichtung ebenfalls auf deiner Machine läuft, musst du zuerst die ausstehende Einrichtung abschließen oder beenden.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Bei manchen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel mit deiner eigenen App oder einem Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** wird dasselbe Formular geöffnet. Auf deinem eigenen Computer macht `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird als Arbeit (für ein von dir angegebenes Unternehmen) oder privat eingestuft. Ändere die Einstellung unter **Details**: Das Menü zeigt deine Unternehmen, **Privat** und **Arbeit, andere Firma…** an. **Geschätzt** bedeutet, dass deine Machine die Einstufung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit werden nur an deinen Arbeitstagen angezeigt.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Einstufung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com wird als privat eingestuft, die Domain deines Teams als Arbeit. Eine Adresse mit dem Namen eines Unternehmens, das du bereits für die Arbeit verbunden hast, zum Beispiel acme.io neben acme.com, wird diesem Unternehmen zugeordnet.

Wenn die Einstufung nicht eindeutig ist, wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** kannst du sie selbst festlegen. Wenn spätere E-Mails auf die andere Einstufung hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Daten abrufen, aus denen Aufgaben entstehen, Aktionen für deine Aufgaben ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Möglichkeit einen Schalter, der mit den eigenen Worten der Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, TickTick, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Einer der Schalter bleibt immer eingeschaltet. Wenn du beide Möglichkeiten beenden möchtest, trenne die Verbindung. Bei Chats, Aufgaben-Apps und Obsidian gibt es nur den zweiten Schalter. Alle dort eingehenden Daten werden immer abgerufen.

Ist der erste Schalter ausgeschaltet, wird nichts abgeglichen. Ist der zweite ausgeschaltet, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und dann **Details**. Tippe auf **Trennen**. Die Quelle wird nicht mehr gelesen. Bereits abgerufene Daten bleiben erhalten. Auf einer gehosteten Machine dauert das bei Google Meet, Google Tasks, Slack, Zoom, Stripe und Salesforce ein bis zwei Minuten. Bei einem Google- oder Microsoft-Konto, das von mehreren Verbindungen gemeinsam genutzt werden kann, wird dort **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** werden Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten angezeigt, die du in den letzten 30 Tagen entfernt hast, zusammen mit dem jeweiligen Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jede Verbindung steht unter ihrer eigenen Art: Ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du beim Anmelden **Für nächstes Mal speichern** auswählen. Unter **Anmeldungen** werden diese Anmeldungen dann aufgelistet. Wenn dich eine Website von deiner Machine abmeldet, kannst du dich mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** übernimmt zunächst die Auswahl aus der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto gemeint ist, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal mit ihren Konten darunter aufgelistet: mit dem Benutzernamen und einem Menü für die Einstufung. Du kannst die Einstufung jederzeit dort ändern. Bei Anmeldungen, die du gespeichert hast, bevor es Konten gab, wird **Arbeit oder privat?** angezeigt, bis du eine Auswahl triffst. Wenn du die Einstufung änderst, wählt eine Aufgabe, die diese Anmeldung verwendet hat, erneut aus.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. Eine Zeile zeigt dir, was du noch tun musst, zum Beispiel dein Master-Passwort eingeben. LastPass schickt dir einen Link, mit dem du den Export bestätigen kannst. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du aufgefordert, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht an die Stelle vergrößert, an der du etwas eingeben musst. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie anschließend aus. Wenn 1Password mit `op` auf deiner Machine angemeldet ist, werden die Daten stattdessen von dort gelesen (bei LastPass auch mit `lpass`).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Wähle dann aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Master-Passwort weder ein noch liest sie es und zeigt der Assistentin auch nie die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und was dabei gefunden wurde. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

In diesem Abschnitt gibt es einen eigenen Artikel für jede Verbindung. Darin erfährst du, welche Daten sie liest und was sie senden kann.
