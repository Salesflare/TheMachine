---
title: Verbindungen
area: connections
summary: Deine Quellen an einem Ort: ihr Status, neue Quellen hinzufügen oder Verbindungen trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: b2b3c51a78abf999
---
## So läuft es

Im Tab **Verbindungen** sind deine Quellen nach Typ sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**, jeweils durch eine Linie getrennt. Auf dem Handy tippst du auf einen Typ, um ihn zu öffnen, und auf **Verbindungen**, um zurückzugehen. Ein Typ mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle wird als Zeile angezeigt: mit ihrem Status (Verbunden, Wartet auf den ersten Sync, Verbindet sich automatisch neu oder Braucht deine Hilfe) und den zuletzt eingegangenen Inhalten. Tippe auf eine Quelle, um ihre Karte und **Details** zu öffnen.

Ein fehlgeschlagener Sync, der durch einen späteren ausgeglichen wurde, wird grau angezeigt. Nur ein Fehler, der noch der letzte ist, erscheint als Problem. Dazu wird angezeigt, wann es erneut versucht wird.

Ein Connector, den deine Machine erstellt hat, wartet zwischen normalen Abrufen mindestens eine Minute. Wenn es mehr abzurufen gibt, kann er schneller lesen. Bringen mehrere Abrufe nichts Neues, kehrt er zu seinem üblichen Tempo zurück. Wenn sein Code nicht mehr funktioniert, zum Beispiel nach einem Update, ist nur dieser Connector betroffen. Auf seiner Karte steht **Der Code muss aktualisiert werden**. Bitte The Machine im Chat, das Problem zu beheben. Danach liest der Connector automatisch wieder.

Die Zähler zeigen alles, was die Quelle eingebracht hat, auch ihren [Verlauf](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender zählen die Termine.

Jede Quelle wird nach ihrem Konto benannt, so wie der Dienst es angibt: deine Adresse, ein X-Profil, ein Slack-Arbeitsbereich oder die Person, zu der Signal oder Telegram gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Handle, falls der Name das nicht schon verrät. Wenn zwei Quellen desselben Typs gleich heißen, wird auch angezeigt, woran du sie unterscheiden kannst, zum Beispiel Slack oder X oder die Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du auf **Senden** tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne einen Typ (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Statistiken**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du die Quellen unter der Liste. Eine allgemeine Option steht jeweils ganz unten: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und steht deshalb unter Kalender.

Jeder Typ enthält nur passende Quellen. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jedem Typ steht ganz unten **Quelle fehlt? Schlage sie vor.** Wenn das Formular für eine Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** wird oben in **Verbindungen** angezeigt, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile, zum Beispiel E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Deine Machine zählt diese Hinweise lokal. Nichts davon wird nach außen übertragen. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meetingnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird daher auch die andere verbunden.

Bereits verbundene Quellen sind in der Liste mit ihrem Konto gekennzeichnet. Wähle eine aus, um eine weitere daneben hinzuzufügen. Das Formular weist darauf hin und verlinkt die bereits verbundene Quelle.

Gib die erforderlichen Angaben ein, zum Beispiel einen Schlüssel oder eine Adresse. Wähle **Arbeit** samt Unternehmen oder **Privat**. Bei E-Mail und Kalender wirst du nur gefragt, wenn sich das nicht aus der Adresse ergibt. Tippe auf **Verbinden**. Bei Websites wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Sobald du angemeldet bist, geht es automatisch weiter. Bei GitHub, WhatsApp und Codex wird ein Code angezeigt, den du eingeben musst. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die Anmeldung bei LinkedIn hängen bleibt, wähle **Nutze den Browser deiner Machine**, um dort weiterzumachen, wo du aufgehört hast.

Mit **Abbrechen** wird das Hinzufügen gestoppt. Hast du den Vorgang vorher verlassen? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Du kannst dann mit demselben Schritt weitermachen. Sobald die Quelle verbunden ist, beginnt deine Machine sofort, sie zu lesen, und zeigt den Status des ersten Syncs an.

Auf einer gehosteten Machine meldest du dich bei Quellen mit eigener Anmeldung direkt hier an: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Schaltfläche für die Anmeldung, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück, in dem das Ergebnis angezeigt wird. Auch für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy wird der Code hier angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr eigenes Ergebnis. Tippe in diesem Formular auf **Zurück**, um mit der wartenden Anmeldung fortzufahren. Wenn du versuchst, eine andere Quelle hinzuzufügen, deren Einrichtung ebenfalls auf deiner Machine läuft, musst du die wartende Einrichtung zuerst abschließen oder abbrechen.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Bei manchen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel eine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle öffnest du dasselbe Formular. Das gilt auch für **Neu verbinden** und **Abschließen** unter **Braucht dich**. Auf deinem eigenen Computer kannst du dafür in einem Terminal auch `assistant connect` verwenden.

## Arbeit oder privat

Jede Quelle wird als Arbeit (für ein Unternehmen, das du angibst) oder privat eingestuft. Ändere die Einstellung unter **Details**: Im Menü stehen alle deine Unternehmen, **Privat** und **Arbeit, andere Firma…**. **Geschätzt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit werden an deinen Arbeitstagen fällig.

Bei Google- und Microsoft-E-Mail-Konten und Kalendern richtet sich die Zuordnung nach der Adresse, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Eine Adresse mit dem Namen eines Unternehmens, das du bereits für die Arbeit verbunden hast, zum Beispiel acme.io neben acme.com, wird diesem Unternehmen zugeordnet.

Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Wenn spätere E-Mails auf das Gegenteil hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus**, ob du die Zuordnung ändern möchtest.

## Berechtigungen

Eine Quelle kann Inhalte einbringen (daraus werden Aufgaben), Aufgaben für dich erledigen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Möglichkeit einen Schalter, der mit den eigenen Worten der Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, TickTick, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Einer der Schalter bleibt immer aktiviert. Um beide Berechtigungen zu beenden, trenne die Verbindung. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Was sie einbringen, kommt immer an.

Ist der erste Schalter deaktiviert, wird nichts synchronisiert. Ist der zweite Schalter deaktiviert, liest, erstellt oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** deaktiviert, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und dann **Details**. Tippe auf **Trennen**. Die Quelle wird nicht mehr gelesen. Bereits eingegangene Inhalte bleiben erhalten.

Auf einer gehosteten Machine dauert das bei Google Meet, Google Tasks, Slack, Zoom, Stripe und Salesforce ein oder zwei Minuten. Bei einem Google- oder Microsoft-Konto, das von mehreren Verbindungen gemeinsam genutzt werden kann, steht dort **Trennen ↗**. Damit öffnest du deine Einrichtungsseite. Bei Google Docs, Microsoft OneDrive, Teams und To Do steht **Entfernen ↗**. Damit öffnest du den jeweiligen Eintrag auf der Einrichtungsseite.

Unter **Kürzlich getrennt** stehen die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, samt Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jeder Eintrag steht unter seinem eigenen Typ: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du bei der Anmeldung **Für nächstes Mal speichern** aktivieren. Danach werden sie unter **Anmeldungen** aufgeführt. Wenn eine Website deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Die Passwörter bleiben verschlüsselt auf deiner Machine. Mit **Vergessen** entfernst du eine gespeicherte Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** beginnt mit der Zuordnung der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, wirst du einmal gefragt und deine Auswahl wird für diese Aufgabe gespeichert.

Unter **Anmeldungen** wird jede Website einmal mit den zugehörigen Konten aufgeführt: mit dem Benutzernamen und einem Menü für die Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, steht **Arbeit oder privat?**, bis du eine Auswahl triffst. Wenn du die Zuordnung änderst, fragt eine Aufgabe, die diese Anmeldung verwendet hat, erneut nach einem Konto.

Mit **Importieren** kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite des Passwortmanagers wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, ähnlich wie bei **Ausführen** einer Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export weiter. In einer Zeile steht, was noch zu tun ist, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du aufgefordert, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht an die Stelle gezoomt, an der du etwas eingeben musst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie dann aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest deine Machine die Daten stattdessen von dort ein. Das gilt auch für `lpass` von LastPass.
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Wähle anschließend aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet dich nie bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest es und zeigt der Assistentin auch nicht die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die dazugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse oder eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was sie jeweils ergeben haben. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin steht, was sie liest und was sie senden kann.
