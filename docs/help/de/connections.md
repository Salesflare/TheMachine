---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: Sieh, wie es ihnen geht, füge neue hinzu oder trenne eine Verbindung.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 8e318965ad361eb8
---
## So geht es ihnen

Im Tab „**Verbindungen**“ sind deine Quellen nach Art sortiert. Darunter findest du „**Anmeldungen**“ und „**Prüfungen**“. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf „**Verbindungen**“, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst angezeigt. Jede Quelle erscheint als Zeile: mit ihrem Status (Verbunden, Wartet auf den ersten Abgleich, Wird automatisch neu verbunden oder Braucht deine Hilfe) und den zuletzt eingegangenen Inhalten. Tippe darauf, um die Karte mit „**Details**“ zu öffnen.

Ein fehlgeschlagener Abgleich wird grau angezeigt, wenn ein späterer Abgleich ihn wieder ausgeglichen hat. Nur ein Fehler, der weiterhin der neueste ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Ein Connector, den deine Machine erstellt hat, wartet zwischen normalen Lesevorgängen mindestens eine Minute. Wenn mehr abzurufen ist, kann er schneller lesen. Bringen mehrere Lesevorgänge nichts Neues ein, kehrt er zu seinem üblichen Tempo zurück. Funktioniert sein Code nicht mehr, zum Beispiel nach einem Update, wird nur dieser Connector angehalten. Auf seiner Karte steht „**Der Code muss aktualisiert werden**“: Bitte The Machine im Chat, ihn zu reparieren. Danach liest er von selbst wieder weiter.

Die Zähler zeigen alles, was die Quelle eingebracht hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es nennt: nach deiner Adresse, einem X-Profil, einem Slack-Workspace oder danach, wem das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst „**Arbeit**“ oder „**Privat**“, außerdem die Adresse oder der Handle, falls der Name das nicht bereits erkennen lässt. Gibt es zwei Quellen derselben Art mit demselben Namen, steht zusätzlich dabei, woran du sie unterscheiden kannst, zum Beispiel Slack oder X, oder die Adresse des Workspaces.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du auf „**Senden**“ tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art („**E-Mail**“, „**Kalenderlink (ICS)**“, „**Chat**“, „**Meetings**“, „**Dokumente und Dateien**“, „**Kunden**“, „**Projekte und Aufgaben**“, „**Code**“ oder „**Andere**“) und wähle unter „**Weitere hinzufügen**“ eine Quelle aus. Wenn noch keine verbunden ist, kannst du sie auch unter der Liste auswählen. Eine allgemeine Option steht jeweils ganz unten: „**Andere E-Mail**“ unter E-Mail sowie „**Kalenderlink (ICS)**“ und „**Anderer Kalender**“ unter Kalender. Exchange Server liest Meetings und ist deshalb unter Kalender zu finden.

Jede Art bietet nur Quellen an, die dazu passen. Bei einer gehosteten Machine gibt es unter „**E-Mail**“ auch „**Google verbinden**“, „**Microsoft verbinden**“ und „**Andere E-Mail verbinden**“. Am Ende jeder Art steht „**Quelle fehlt? Frag danach.**“ Solange das Formular einer Quelle geöffnet ist, werden nur das Formular und „**Zurück**“ angezeigt.

„**Für dich vorgeschlagen**“ erscheint oben unter „**Verbindungen**“, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile, zum Beispiel E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als „**Vorgeschlagen**“ markiert. Deine Machine zählt diese Inhalte auf deiner Machine. Nichts wird von ihr übertragen. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter „**Chat**“ für Chats und unter „**Meetings**“ als „**Teams-Meetings**“ für Meetingnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine davon verbindest, wird die andere ebenfalls verbunden.

Eine bereits verbundene Quelle ist in der Liste mit ihrem Konto gekennzeichnet. Wähle sie aus, um eine weitere daneben hinzuzufügen. Im Formular steht, dass es um eine zusätzliche Quelle geht, und es gibt einen Link zur bereits verbundenen.

Gib die benötigten Angaben ein, etwa einen Schlüssel oder eine Adresse. Wähle „**Arbeit**“ mit dem passenden Unternehmen oder „**Privat**“. Bei E-Mails und Kalendern wirst du nur gefragt, wenn sich das nicht aus der Adresse ergibt. Tippe dann auf „**Verbinden**“. Bei Websites wie LinkedIn oder X wird die Anmeldeseite im Browser deiner Machine geöffnet. Sobald du angemeldet bist, geht es automatisch weiter. GitHub, WhatsApp und Codex zeigen einen Code zum Eingeben an. Für Telegram- und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Wenn die LinkedIn-Anmeldung nicht weitergeht, wähle „**Nutze den Browser deiner Machine**“, um dort fortzufahren, wo du aufgehört hast.

Mit „**Abbrechen**“ beendest du das Hinzufügen. Hast du den Vorgang vorher verlassen? Öffne „**Verbindungen**“ erneut, auf einem beliebigen Gerät. Der Vorgang wird an derselben Stelle fortgesetzt. Sobald die Quelle verbunden ist, beginnt deine Machine sofort, sie zu lesen, und zeigt dir den Status des ersten Abgleichs.

Bei einer gehosteten Machine meldest du dich für Quellen mit eigener Anmeldung direkt hier an: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle „**Arbeit**“ oder „**Privat**“ und tippe auf die Anmeldeschaltfläche, zum Beispiel „**Mit Google anmelden**“. Du kehrst zu diesem Formular zurück und siehst, wie die Anmeldung gelaufen ist. Auch für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy wird der Code hier angezeigt.

Wenn du dich bei LinkedIn oder X noch anmelden musst, zeigt die andere Verbindung weiterhin ihren eigenen Code oder ihr Ergebnis an. Tippe in diesem Formular auf „**Zurück**“, um mit der ausstehenden Anmeldung fortzufahren. Wenn du eine andere Quelle hinzufügen möchtest, deren Einrichtung ebenfalls auf deiner Machine läuft, musst du zuerst die ausstehende Einrichtung abschließen oder beenden.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf „**Diese Machine koppeln**“. Für manche Quellen gibt es auch eine andere Möglichkeit, etwa eine eigene App oder einen Schlüssel.

„**Neu verbinden**“ bei einer Quelle öffnet dasselbe Formular. Auch „**Neu verbinden**“ und „**Abschließen**“ unter „**Braucht dich**“ öffnen es. Auf deinem eigenen Computer macht `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle ist entweder beruflich, also für ein Unternehmen, das du angibst, oder privat. Ändere die Einstellung unter „**Details**“: Das Menü zeigt deine Unternehmen, „**Privat**“ und „**Arbeit, andere Firma…**“. „**Geschätzt**“ bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Arbeitsaufgaben warten bis zu deinen Arbeitstagen.

Bei E-Mails und Kalendern von Google und Microsoft ergibt sich die Zuordnung meist aus der Adresse: Ein E-Mail-Anbieter wie Gmail oder Outlook.com ist privat, die Domain deines Teams beruflich. Eine Adresse mit dem Namen eines Unternehmens, das du bereits als beruflich verbunden hast, zum Beispiel acme.io neben acme.com, wird diesem Unternehmen zugeordnet.

Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit „**Ändern**“ legst du die Zuordnung selbst fest. Wenn deine E-Mails später auf die andere Zuordnung hindeuten, fragt dich die Aufgabe „**Hol mehr aus The Machine heraus**“ einmal, ob du sie ändern möchtest.

## Berechtigungen

Eine Quelle kann Inhalte einbringen, aus denen Aufgaben werden, Aktionen für deine Aufgaben ausführen, etwa ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern, oder beides. Unter „**Details**“ gibt es für jede Möglichkeit einen Schalter, der mit den eigenen Worten der Quelle beschriftet ist:

- E-Mail: „**E-Mails lesen**“ und „**Von dir genehmigte E-Mails senden**“.
- Google Calendar: „**Termine lesen**“ und „**Von dir genehmigte Termine hinzufügen und ändern**“.
- Chats: „**Von dir genehmigte Nachrichten senden**“. Intercom: „**Von dir genehmigte Antworten senden**“.
- Dokumente und Notion: „**Kommentare und geteilte Beiträge lesen**“ (Notion: „**Seiten und Kommentare lesen**“) und „**Dokumente öffnen und von dir genehmigte Änderungen vornehmen**“ (Notion: „**Seiten öffnen und von dir genehmigte Änderungen vornehmen**“).
- Linear: „**Vorgänge lesen**“ und „**Von dir genehmigte Vorgänge hinzufügen und aktualisieren**“.
- Todoist, TickTick, Microsoft To Do und Google Tasks: „**Aufgaben hinzufügen und abschließen**“.
- Obsidian: „**Von dir genehmigte Notizen bearbeiten**“.

Ein Schalter bleibt immer eingeschaltet. Wenn du beides beenden möchtest, trenne die Verbindung. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Die eingehenden Inhalte werden immer abgerufen.

Ist der erste Schalter ausgeschaltet, wird nichts abgeglichen. Ist der zweite ausgeschaltet, liest, entwirft oder ändert deine Machine nichts mit dieser Quelle. Bei Obsidian ist „**Von dir genehmigte Notizen bearbeiten**“ ausgeschaltet, bis du den Schalter einschaltest.

## Quelle entfernen

Öffne die Quelle und dann „**Details**“ und tippe auf „**Trennen**“. Die Quelle wird nicht mehr gelesen. Bereits eingelesene Inhalte bleiben erhalten.

Bei einer gehosteten Machine dauert das für Google Meet, Google Tasks, Slack, Zoom, Stripe und Salesforce ein bis zwei Minuten. Für ein Google- oder Microsoft-Konto, das mehrere Verbindungen gemeinsam nutzen können, wird dort „**Trennen ↗**“ angezeigt. Damit öffnest du deine Einrichtungsseite. Bei Google Docs, Microsoft OneDrive, Teams und To Do wird „**Entfernen ↗**“ angezeigt. Damit öffnest du den jeweiligen Eintrag auf dieser Seite.

Unter „**Kürzlich getrennt**“ stehen die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, samt Zeitpunkt. Solange der Dienst die Trennung noch nicht bestätigt hat, steht dort „Ausstehend“ und es werden weitere Versuche unternommen. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jede Verbindung erscheint unter ihrer eigenen Art: ein Google- oder Microsoft-Konto unter „**E-Mail**“, Slack unter „**Chat**“.

## Gespeicherte Anmeldungen

Aktiviere bei der Anmeldung auf Websites wie LinkedIn oder X die Option „**Für nächstes Mal speichern**“. Unter „**Anmeldungen**“ werden diese dann aufgelistet. Wenn eine Website deine Machine abmeldet, kann sie sich mit einem Tippen wieder anmelden. Die Passwörter bleiben auf deiner Machine verschlüsselt. Mit „**Vergessen**“ entfernst du eine gespeicherte Anmeldung.

Eine Website kann mehrere Konten haben, etwa „**Arbeit**“ und „**Privat**“. „**Speichern unter**“ übernimmt zunächst die Zuordnung der Aufgabe. Mit „**Anderer Name …**“ kannst du einen eigenen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter „**Anmeldungen**“ wird jede Website einmal mit ihren Konten darunter angezeigt: mit dem Benutzernamen und einem Menü für die jeweilige Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die vor der Unterstützung mehrerer Konten gespeichert wurden, steht „**Arbeit oder privat?**“, bis du eine Zuordnung auswählst. Eine Aufgabe, die diese Anmeldung verwendet hat, fragt nach der Änderung der Zuordnung erneut nach.

Mit „**Importieren**“ übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei „**Ausführen**“ für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. In einer Zeile steht, was noch zu tun ist, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir eine E-Mail mit einem Bestätigungslink für den Export. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf einem Handy wird die Ansicht an die Stelle gezoomt, an der du etwas eingeben musst. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **1Password**: Exportiere auf einem Computer eine CSV-Datei aus der 1Password-App und wähle dann diese Datei aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort ein (bei `lpass` von LastPass ebenso).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, wenn du fertig bist.

Wähle danach aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es. Auch die Assistentin sieht die Seite nicht. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für ihre eigene Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter „**Prüfungen**“ siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was sie jeweils gefunden hat. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin steht, was sie liest und was sie senden kann.
