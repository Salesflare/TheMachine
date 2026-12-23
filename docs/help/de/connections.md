---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihr Status, neue Quellen hinzufügen oder Verbindungen trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: cff69004be616078
---
## Status deiner Quellen

Im Tab **Verbindungen** sind deine Quellen nach Typ sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**, abgetrennt durch eine Linie. Auf dem Handy tippst du auf einen Typ, um ihn zu öffnen, und auf **Verbindungen**, um zurückzugehen. Ein Typ mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle hat eine eigene Zeile: mit ihrem Status (Verbunden, Wartet auf den ersten Abgleich, Verbindet sich automatisch erneut oder Braucht deine Hilfe) und den zuletzt eingegangenen Inhalten. Tippe auf eine Quelle, um ihre Karte und **Details** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer Abgleich nachgeholt hat, wird grau angezeigt. Nur ein Fehler beim letzten Abgleich wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein von deiner Machine entwickelter Connector wartet zwischen gewöhnlichen Lesevorgängen mindestens eine Minute. Wenn mehr Inhalte abzurufen sind, kann er schneller lesen. Bringen mehrere Lesevorgänge nichts Neues, kehrt er zu seinem üblichen Tempo zurück. Wenn sein Code nicht mehr funktioniert, zum Beispiel nach einem Update, ist nur dieser Connector betroffen. Auf seiner Karte steht **Der Code muss aktualisiert werden**. Bitte The Machine im Chat, das Problem zu beheben. Der Connector liest dann von selbst wieder.

Die Zähler zeigen alles, was die Quelle eingelesen hat, einschließlich ihres [Verlaufs](history.md), die Inhalte der letzten 24 Stunden und die noch nicht geprüften Inhalte. Bei einem Kalender zählen die Termine.

Jede Quelle ist nach dem zugehörigen Konto benannt, so wie der Dienst es benennt: mit deiner Adresse, einem X-Profil, einem Slack-Workspace oder dem Namen der Person, der Signal oder Telegram gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, außerdem die Adresse oder der Benutzername, falls der Name das nicht schon erkennen lässt. Haben zwei Quellen desselben Typs denselben Namen, steht auch dabei, woran du sie unterscheiden kannst, zum Beispiel Slack oder X oder die Adresse des Workspaces.

Bei jeder Quelle steht außerdem in einer Zeile, welche Inhalte sie einliest und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du auf **Senden** tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne einen Typ (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine Quelle verbunden ist, findest du die Auswahl unter der Liste. Zuletzt kommt jeweils eine allgemeine Option: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Termine ein und ist deshalb unter Kalender zu finden.

Jeder Typ zeigt nur die passenden Quellen an. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jedem Typ findest du ganz unten **Quelle fehlt? Frag danach.** Solange das Formular einer Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** erscheint oben in **Verbindungen**, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile, zum Beispiel E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Die Anzahl wird auf deiner Machine gezählt. Nichts davon wird nach außen gesendet. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams erscheint zweimal: unter **Chat** für die Chats und unter **Meetings** als **Teams-Meetings** für die Meeting-Notizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird deshalb auch die andere verbunden.

Eine bereits verbundene Quelle ist mit ihrem Konto in der Liste gekennzeichnet. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Das Formular weist darauf hin und verlinkt auf die vorhandene Quelle.

Gib die benötigten Angaben ein, zum Beispiel einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem Namen der Firma oder **Privat** (bei E-Mail und Kalender wirst du nur gefragt, wenn die Adresse die Auswahl nicht erkennen lässt) und tippe auf **Verbinden**. Bei Diensten wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Danach wird die Einrichtung automatisch fortgesetzt. Bei GitHub, WhatsApp und Codex wird ein Code angezeigt, den du eingeben musst. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die LinkedIn-Anmeldung nicht weitergeht, wähle **Nutze den Browser deiner Machine**, um dort fortzufahren, wo du aufgehört hast.

Mit **Abbrechen** wird das Hinzufügen beendet. Hast du den Vorgang vorher verlassen? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Die Einrichtung wird an derselben Stelle fortgesetzt. Nach dem Verbinden beginnt deine Machine sofort mit dem Einlesen und zeigt den Status des ersten Abgleichs an.

Auf einer gehosteten Machine meldest du dich bei Quellen mit eigener Anmeldung direkt hier an: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Schaltfläche zur Anmeldung, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück und siehst, ob die Anmeldung geklappt hat. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird hier ebenfalls ein Code angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Tippe in diesem Formular auf **Zurück**, um mit der ausstehenden Anmeldung fortzufahren. Wenn du eine andere Quelle hinzufügen möchtest, deren Einrichtung ebenfalls auf deiner Machine läuft, wirst du gefragt, ob du die laufende Einrichtung abschließen oder beenden möchtest.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Für manche Quellen gibt es auch eine andere Möglichkeit, zum Beispiel deine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle wird dasselbe Formular geöffnet. Dasselbe gilt für **Neu verbinden** und **Abschließen** unter **Braucht dich**. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird als beruflich (für eine Firma, die du angibst) oder privat eingestuft. Ändere die Einstellung unter **Details**: Das Menü zeigt jede deiner Firmen, **Privat** und **Arbeit, andere Firma…** an. **Geschätzt** bedeutet, dass deine Machine die Einstufung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit werden an deinen Arbeitstagen fällig.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Einstufung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als beruflich. Eine Adresse mit dem Namen einer Firma, die du bereits für die Arbeit verbunden hast, zum Beispiel acme.io neben acme.com, wird dieser Firma zugeordnet.

Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Einstufung selbst fest. Wenn spätere E-Mails darauf hindeuten, dass die andere Einstufung passt, fragt dich die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Inhalte einlesen (daraus werden Aufgaben), Aktionen für deine Aufgaben ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Berechtigung einen Schalter, der jeweils anders benannt ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, TickTick, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Ein Schalter bleibt immer eingeschaltet. Wenn du beide Funktionen stoppen möchtest, musst du die Verbindung trennen. Bei Chat- und Aufgaben-Apps sowie Obsidian gibt es nur den zweiten Schalter. Eingehende Inhalte werden immer eingelesen.

Wenn der erste Schalter ausgeschaltet ist, wird nichts synchronisiert. Wenn der zweite ausgeschaltet ist, liest, entwirft oder ändert deine Machine dort nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** standardmäßig ausgeschaltet.

## Quelle entfernen

Öffne die Quelle und dann **Details** und tippe auf **Trennen**. Die Quelle wird nicht mehr eingelesen. Bereits eingelesene Inhalte bleiben erhalten. Auf einer gehosteten Machine dauert das bei Google Meet, Google Tasks, Slack, Zoom, Stripe und Salesforce ein bis zwei Minuten. Bei einem Google- oder Microsoft-Konto, das von mehreren Verbindungen genutzt werden kann, steht dort **Trennen ↗**. Damit wird deine Einrichtungsseite geöffnet.

Unter **Kürzlich getrennt** werden die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten angezeigt, die du in den letzten 30 Tagen entfernt hast, sowie der Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jede Verbindung erscheint unter ihrem eigenen Typ: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Aktiviere bei der Anmeldung bei Websites wie LinkedIn oder X **Für nächstes Mal speichern**. Unter **Anmeldungen** werden sie dann aufgelistet. Wenn eine Website deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Passwörter bleiben verschlüsselt auf deiner Machine. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten verwenden, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** beginnt mit der Kategorie der Aufgabe. Unter **Anderer Name …** kannst du einen eigenen Namen eingeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, wirst du einmal im Dialog gefragt. Deine Auswahl wird für diese Aufgabe gespeichert.

Unter **Anmeldungen** wird jede Website einmal mit den dazugehörigen Konten aufgeführt: mit dem Benutzernamen und einem Menü für die jeweilige Kategorie. Du kannst die Kategorie dort jederzeit ändern. Bei Anmeldungen, die vor der Einführung von Konten gespeichert wurden, steht **Arbeit oder privat?**, bis du eine Kategorie auswählst. Eine Aufgabe, die diese Anmeldung verwendet hat, fragt nach einer Änderung der Kategorie erneut nach dem passenden Konto.

Mit **Importieren** kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite des jeweiligen Dienstes wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. Eine Zeile erklärt, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir einen Link zur Bestätigung des Exports per E-Mail. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht an die Stelle vergrößert, an der du etwas eingeben musst. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie dann aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort ein. Das gilt auch für `lpass` von LastPass.
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie nach dem Import.

Wähle dann aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an. Sie gibt dein Masterpasswort weder ein noch liest sie es und zeigt der Assistentin auch nicht die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was dabei gefunden wurde. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es einen eigenen Artikel in diesem Abschnitt. Darin steht, was die Verbindung einliest und was sie senden kann.
