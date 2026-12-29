---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihr Status, wie du eine neue hinzufügst oder eine Verbindung trennst.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f100e11c54c5b6e7
---
## So läuft es

Der Tab **Verbindungen** listet deine Quellen nach Art auf. Darunter findest du **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle wird als Zeile angezeigt: mit ihrem Status (Verbunden, Wartet auf die erste Synchronisierung, Verbindet automatisch erneut oder Braucht deine Hilfe) und den zuletzt eingegangenen Daten. Tippe darauf, um die Karte und **Details** zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Wenn du dich bei einer Quelle erneut anmelden musst, sagt deine Machine einmal während deiner Arbeitszeiten Bescheid: „Gmail (sam@acme.com) braucht eine erneute Anmeldung. Seit Di., 22. Dez., 14:10 Uhr sind keine neuen E-Mails eingegangen.“ Öffne die Meldung, um zu **Neu verbinden** zu gelangen. Wenn die Anmeldung nach 3 Tagen noch aussteht, erhältst du eine Erinnerung. Gmail und Google Calendar verwenden dieselbe Anmeldung und lösen deshalb nur eine Meldung aus.

Probleme, die du nicht selbst beheben kannst, etwa ein ausgefallener Dienst oder ein Limit, werden automatisch erneut versucht. Nach einem Tag wird das unter **Braucht dich** angezeigt. Eine Quelle, von der seit 60 Tagen nichts eingegangen ist, oder die du pausiert hast, wird nur hier angezeigt.

Ein Connector, den deine Machine erstellt hat, wartet zwischen normalen Lesevorgängen mindestens eine Minute. Wenn es mehr zu lesen gibt, kann er schneller lesen. Wenn bei mehreren Lesevorgängen nichts Neues eingeht, kehrt er zu seinem normalen Tempo zurück. Funktioniert sein Code nicht mehr, zum Beispiel nach einem Update, wird nur dieser Connector angehalten. Auf seiner Karte steht **Der Code muss aktualisiert werden**. Bitte The Machine im Chat, das Problem zu beheben. Danach liest er automatisch weiter.

Die Zähler zeigen alles, was die Quelle eingelesen hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es angibt: nach deiner Adresse, einem X-Profil, einem Slack-Workspace oder danach, wem das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**. Wenn der Name das nicht schon erkennen lässt, steht auch die Adresse oder der Handle dabei. Haben zwei Quellen derselben Art denselben Namen, steht zusätzlich dabei, woran du sie unterscheiden kannst, etwa Slack oder X oder die Adresse des Workspaces.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einliest und, wenn sie Aktionen ausführen kann, dass sie das nur tut, nachdem du auf **Senden** gedrückt oder die Aktion bestätigt hast.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Statistiken**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine Quelle verbunden ist, kannst du sie unter der Liste auswählen. Die allgemeine Option steht ganz unten: **Andere E-Mail** unter „E-Mail“ sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter „Kalender“. Exchange Server liest Meetings ein und ist deshalb unter „Kalender“ zu finden.

Jede Art zeigt nur die passenden Quellen an. Auf einer gehosteten Machine findest du unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Anderes E-Mail-Konto verbinden**. Jede Art endet mit **Quelle fehlt? Schlag sie vor.** Während das Formular für eine Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** wird oben in **Verbindungen** angezeigt, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile: etwa E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine Einrichtung, die nicht abgeschlossen wurde. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Angaben werden auf deiner Machine gezählt. Nichts davon wird weitergegeben. Eine bereits verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meetingnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du also eine verbindest, wird auch die andere verbunden.

Eine bereits verbundene Quelle ist in der Liste mit ihrem Konto gekennzeichnet. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Im Formular steht das und es enthält einen Link zu deiner bestehenden Quelle.

Gib die erforderlichen Angaben ein, etwa einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem passenden Unternehmen oder **Privat** (bei E-Mails und Kalendern wirst du nur gefragt, wenn die Adresse die Zuordnung nicht erkennen lässt) und drücke **Verbinden**. Bei einer Website wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, wird die Einrichtung automatisch fortgesetzt. Bei GitHub, WhatsApp und Codex wird ein Code zum Eingeben angezeigt, bei Telegram-Chats und Signal-Chats ein QR-Code zum Scannen.

Wenn die Anmeldung bei LinkedIn hängen bleibt, wähle **Nutze den Browser deiner Machine**, um dort weiterzumachen, wo du aufgehört hast.

Mit **Abbrechen** wird das Hinzufügen beendet. Hast du die Einrichtung vorher verlassen? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Die Einrichtung wird an derselben Stelle fortgesetzt. Sobald die Quelle verbunden ist, beginnt deine Machine sofort, sie einzulesen, und zeigt den Status des ersten Syncs an.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Drücke auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Anhand der Adresse oder des Workspaces, mit dem du dich anmeldest, wird festgelegt, ob es **Arbeit** oder **Privat** ist. Im Formular steht, welche Zuordnung gilt. Daneben kannst du auf **Ändern** drücken.

Wenn bei der Anmeldung nicht klar ist, wem das Konto gehört, etwa bei WhatsApp oder GitHub, wählst du **Arbeit** mit dem Namen deines Unternehmens oder **Privat**. Bei WhatsApp ist zunächst **Privat** ausgewählt. Wenn die Anmeldung nicht abgeschlossen wird, behält **Erneut versuchen** deine Auswahl bei und meldet dich beim selben Konto an.

Nach der Anmeldung zeigt dieses Formular, wie sie verlaufen ist. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird hier auch der jeweilige Code angezeigt.

Wenn LinkedIn oder X noch auf deine Anmeldung wartet, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Drücke in diesem Formular auf **Zurück**, um mit der ausstehenden Anmeldung weiterzumachen. Wenn du versuchst, eine andere Quelle hinzuzufügen, deren Einrichtung ebenfalls auf deiner Machine läuft, wirst du gefragt, ob du die ausstehende Einrichtung abschließen oder beenden möchtest.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Drücke beim ersten Mal auf **Diese Machine koppeln**. Bei einigen Quellen gibt es auch eine andere Möglichkeit, etwa deine eigene App oder einen Schlüssel.

**Neu verbinden** auf einer Quelle öffnet dasselbe Formular. Das gilt auch für **Neu verbinden** und **Abschließen** unter **Braucht dich**. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird als **Arbeit** für ein Unternehmen, das du angibst, oder als **Privat** eingestuft. Unter **Details** kannst du die Zuordnung ändern. Das Menü enthält jedes deiner Unternehmen, **Privat** und **Arbeit, andere Firma…**. **Geschätzt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse ermittelt hat. Arbeitsaufgaben warten auf deine Arbeitstage. In einer Work Fleet sieht dein Team die [Kundenarbeit, die du teilst](team-graph.md). Privates bleibt bei dir.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com zählt als privat, die Domain deines Teams als Arbeit. Eine Adresse, die den Namen eines Unternehmens enthält, das du bereits für die Arbeit verbunden hast, etwa acme.io neben acme.com, wird diesem Unternehmen zugeordnet.

Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Wenn eine spätere E-Mail auf die andere Zuordnung hinweist, fragt die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Daten einlesen (die dann zu Aufgaben werden), Aufgaben für dich ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Unter **Details** gibt es für jede Berechtigung einen Schalter, der in den Worten der jeweiligen Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**. Die zweite Berechtigung funktioniert nur, wenn die [Anmeldung Schreibzugriff erlaubt](google-calendar.md#what-it-can-do).
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und Freigaben lesen** (Notion: **Seiten und Kommentare lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Issues lesen** und **Von dir genehmigte Issues hinzufügen und aktualisieren**.
- Todoist, TickTick, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Einer der Schalter bleibt immer eingeschaltet. Um beide Berechtigungen zu beenden, trenne die Verbindung. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Die eingehenden Daten werden immer eingelesen.

Ist der erste Schalter ausgeschaltet, wird nichts synchronisiert. Ist der zweite ausgeschaltet, liest, entwirft oder ändert deine Machine damit nichts. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle, wähle **Details** und dann **Trennen**. Sie wird nicht mehr eingelesen. Bereits eingelesene Daten bleiben erhalten. Zwei Ausnahmen, die auch im Fenster genannt werden: Die Notizen aus einem Obsidian-Vault werden von deiner Machine entfernt, ebenso ihre eigene Kopie deiner Telegram- oder Signal-Chats.

Damit auch diese Daten gelöscht werden, wähle **Verbindung trennen und Daten löschen** oder später unter **Kürzlich getrennt** die Option **Daten löschen**. Zuerst wird angezeigt, wie viele Nachrichten und Aufgaben gelöscht werden. Eine Aufgabe, die auch auf einer anderen Verbindung beruht oder die du selbst geschrieben hast, behält ihren Titel und die Dateien, die du hinzugefügt hast. Ihr Text, Entwurf und ihre Ergebnisse werden gelöscht. Einen Entwurf, den du geändert oder freigegeben hast, behältst du.

Was deine Machine gelernt hat, bleibt erhalten, wenn du es auch anderswo gesagt hast: in einer anderen Aufgabe, einem Chat oder einer Nachricht, die bestehen bleibt. Google Docs, die über ein Gmail-Konto eingelesen wurden, werden ebenfalls getrennt. Die bereits eingelesenen Daten bleiben aber erhalten, bis du auch für sie **Daten löschen** auswählst.

Am Konto selbst und an den Inhalten, die du mit einer Work Fleet geteilt hast, ändert sich nichts. Eine Sicherung bleibt 7 Tage auf deiner Machine und wird danach ebenfalls gelöscht.

Frühere Sicherungen enthalten die Daten weiterhin. Wenn du eine davon wiederherstellst, werden die Daten erneut eingespielt. Erst mit der nächsten nächtlichen Sicherung sind sie wieder entfernt. Verbindest du das Konto erneut, werden auch die Daten der letzten Tage wieder eingelesen.

Bei vielen Nachrichten kann es eine Stunde dauern. Deine Machine arbeitet weiter und macht nach einem Neustart weiter.

Auf einer gehosteten Machine dauert das Trennen bei Google Meet, Google Tasks, Slack, Zoom, Stripe und Salesforce ein bis zwei Minuten. Ein Google- oder Microsoft-Konto, das mehrere Verbindungen gemeinsam nutzen, zeigt dort **Trennen ↗** an. Damit öffnest du die Einrichtungsseite. Bei Google Docs, Microsoft OneDrive, Teams und To Do steht **Entfernen ↗**. Damit öffnest du den jeweiligen Eintrag dort.

Unter **Kürzlich getrennt** findest du Verbindungen, deren Daten noch hier sind, sowie Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast.

Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und deine Machine versucht es weiter. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatten. Jede Verbindung steht unter ihrer jeweiligen Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du beim Anmelden **Für nächstes Mal speichern** aktivieren. Unter **Anmeldungen** werden sie dann aufgelistet. Wenn eine Website deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, etwa **Arbeit** und **Privat**. **Speichern unter** beginnt mit der Zuordnung der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem dazu passenden Konto an. Ist nicht klar, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal aufgeführt, mit ihren Konten darunter: dem Benutzernamen und einem Menü mit der jeweiligen Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, steht **Arbeit oder privat?**, bis du eine Zuordnung auswählst. Eine Aufgabe, die diese Anmeldung verwendet hat, fragt nach einer Änderung der Zuordnung erneut nach.

Mit **Importieren** kannst du Anmeldungen aus einem Passwortmanager importieren. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite öffnet sich im Browser deiner Machine und wird wie bei **Ausführen** für eine Aufgabe direkt im Dialog angezeigt. Melde dich dort an. Deine Machine klickt dann weiter, bis der Export startet. In einer Zeile steht, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir eine E-Mail mit einem Link zur Bestätigung des Exports. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht auf die Eingabestelle vergrößert. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle dann diese Datei aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort ein (bei `lpass` von LastPass ebenfalls).
- **Aus einer Exportdatei**: eine CSV-Datei von 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, wenn du fertig bist.

Wähle anschließend aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet dich nie bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es und zeigt die Seite auch nicht der Assistentin. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und auch nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und was dabei gefunden wurde. Siehe [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es einen eigenen Artikel in diesem Abschnitt, in dem steht, was sie einliest und was sie senden kann.
