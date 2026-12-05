---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: Sieh, wie es ihnen geht, füge eine neue hinzu oder trenne eine Verbindung.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 4487bbfae48b07fc
---
## So geht es ihnen

Im Tab „**Verbindungen**“ sind deine Quellen nach Art sortiert. Unter einer Trennlinie findest du „**Anmeldungen**“ und „**Prüfungen**“. Tippe auf dem Handy auf eine Art, um sie zu öffnen, und auf „**Verbindungen**“, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle ist eine Zeile: Du siehst, wie es ihr geht (Verbunden, Erster Sync steht aus, Automatische Neuverbindung oder Braucht deine Hilfe) und was zuletzt eingegangen ist. Tippe darauf, um die Karte und „**Details**“ zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der noch immer der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Die Zähler zeigen alles, was die Quelle eingebracht hat, auch den [Verlauf](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es benennt: mit deiner Adresse, einem X-Profil, einem Slack-Workspace oder dem Namen der Person, der das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst „**Arbeit**“ oder „**Privat**“ und außerdem die Adresse oder der Handle, falls der Name das nicht schon verrät. Haben zwei Quellen derselben Art denselben Namen, wird zusätzlich angezeigt, woran du sie unterscheiden kannst, zum Beispiel Slack oder X oder die Adresse des Workspace.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie das erst tut, wenn du auf „**Senden**“ tippst oder es bestätigst.

## Quelle hinzufügen

Öffne eine Art („**E-Mail**“, „**Kalender**“, „**Chat**“, „**Meetings**“, „**Dokumente und Dateien**“, „**Kunden**“, „**Projekte und Aufgaben**“, „**Code**“, „**Andere**“) und wähle unter „**Weitere hinzufügen**“ eine Quelle aus. Wenn noch keine verbunden ist, findest du die Auswahl unter der Liste. Ganz unten stehen die allgemeinen Optionen: „**Andere E-Mail**“ unter E-Mail sowie „**Kalenderlink (ICS)**“ und „**Anderer Kalender**“ unter Kalender. Exchange Server liest Meetings aus und ist deshalb unter Kalender zu finden.

Jede Art bietet nur die passenden Quellen an. Auf einer gehosteten Machine gibt es unter „**E-Mail**“ außerdem „**Google verbinden**“, „**Microsoft verbinden**“ und „**Andere E-Mail verbinden**“. Am Ende jeder Art steht „**Quelle fehlt? Frag danach.**“. Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und „**Zurück**“ angezeigt.

„**Für dich vorgeschlagen**“ steht oben im Tab „**Verbindungen**“, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund wird in einer Zeile angezeigt, zum Beispiel Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als „**Vorgeschlagen**“ markiert. Diese Hinweise werden auf deiner Machine gezählt. Nichts wird nach außen gesendet. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams erscheint an zwei Stellen: unter „**Chat**“ für Chats und unter „**Meetings**“ als „**Teams-Meetings**“ für Meeting-Notizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird deshalb auch die andere verbunden.

In der Liste ist zu sehen, wenn du eine Quelle bereits verbunden hast, einschließlich des Kontos. Wähle sie aus, um eine weitere daneben hinzuzufügen. Im Formular steht, dass du ein weiteres Konto hinzufügst, und es enthält einen Link zur bereits verbundenen Quelle.

Gib die benötigten Daten ein, zum Beispiel einen Schlüssel oder eine Adresse. Wähle „**Arbeit**“ mit dem passenden Unternehmen oder „**Privat**“. Bei E-Mail und Kalender wirst du nur gefragt, wenn sich die Auswahl nicht aus der Adresse ergibt. Tippe dann auf „**Verbinden**“. Bei Websites wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Sobald du angemeldet bist, geht es automatisch weiter. GitHub, WhatsApp und Codex zeigen einen Code zum Eingeben an. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Mit „**Abbrechen**“ beendest du das Hinzufügen. Hast du den Vorgang vorher verlassen? Öffne „**Verbindungen**“ erneut, auf einem beliebigen Gerät, und du machst mit demselben Schritt weiter. Nach dem Verbinden beginnt deine Machine sofort, die Quelle auszulesen. Dabei wird angezeigt, wie der erste Sync läuft.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle „**Arbeit**“ oder „**Privat**“ und tippe auf die Anmeldeschaltfläche, zum Beispiel „**Mit Google anmelden**“. Du kehrst zu diesem Formular zurück, wo du das Ergebnis siehst. GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy zeigen ihren Code ebenfalls hier an.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf „**Diese Machine koppeln**“. Bei einigen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel eine eigene App oder einen Schlüssel.

„**Neu verbinden**“ bei einer Quelle und unter „**Braucht dich**“ öffnet dasselbe Formular. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle ist entweder Arbeit (für ein Unternehmen, das du angibst) oder privat. Ändere die Auswahl unter „**Details**“: Im Menü findest du jedes deiner Unternehmen, „**Privat**“ und „**Arbeit, andere Firma…**“. „**Geschätzt**“ bedeutet, dass deine Machine die Auswahl anhand der Adresse getroffen hat. Aufgaben für die Arbeit warten auf deine Arbeitstage.

Bei Google- und Microsoft-E-Mail-Konten und -Kalendern wird die Auswahl anhand der Adresse getroffen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit „**Ändern**“ kannst du die Auswahl selbst festlegen. Wenn deine Mails später auf das jeweils andere hindeuten, fragt dich die Aufgabe „**Hol mehr aus The Machine heraus**“ einmal, ob du die Auswahl ändern möchtest.

## Funktionen

Eine Quelle kann Signale einbringen, aus denen Aufgaben werden, Aktionen für deine Aufgaben ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Wenn beides möglich ist, gibt es unter „**Details**“ je einen Schalter: „**Liefert Signale**“ und „**Kann Dinge tun**“. Einer davon bleibt immer eingeschaltet. Wenn du beides stoppen möchtest, trenne die Verbindung. Bei einem Chat, Todoist, Microsoft To Do, Google Tasks und Obsidian gibt es nur „**Kann Dinge tun**“.

Wenn „**Liefert Signale**“ ausgeschaltet ist, wird nichts synchronisiert. Wenn „**Kann Dinge tun**“ ausgeschaltet ist, liest, entwirft oder ändert deine Machine damit nichts. Bei Obsidian ist „**Kann Dinge tun**“ zunächst ausgeschaltet.

## Quelle entfernen

Öffne die Quelle und dann „**Details**“ und tippe auf „**Trennen**“. Sie wird nicht mehr ausgelesen. Was sie bereits eingebracht hat, bleibt erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung über deine Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), „**Trennen ↗**“ angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter „**Kürzlich getrennt**“ findest du Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, sowie den Zeitpunkt der Entfernung. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto erscheint unter seiner jeweiligen Art: ein Google- oder Microsoft-Konto unter „**E-Mail**“, Slack unter „**Chat**“.

## Gespeicherte Anmeldungen

Setze bei der Anmeldung auf Websites wie LinkedIn oder X das Häkchen bei „**Für nächstes Mal speichern**“. Die Website erscheint dann unter „**Anmeldungen**“. Wenn sie deine Machine abmeldet, meldet sich deine Machine mit einem Tippen wieder an. Passwörter bleiben auf deiner Machine verschlüsselt. Mit „**Vergessen**“ entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel „**Arbeit**“ und „**Privat**“. „**Speichern unter**“ beginnt mit der Auswahl auf der Seite der Aufgabe. Über „**Anderer Name …**“ kannst du einen eigenen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter „**Anmeldungen**“ wird jede Website einmal mit ihren Konten darunter aufgeführt: mit dem Benutzernamen und einem Menü für die Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, wird „**Arbeit oder privat?**“ angezeigt, bis du eine Auswahl triffst. Wenn du die Zuordnung änderst, fragt eine Aufgabe, die diese Anmeldung verwendet hat, noch einmal nach.

Mit „**Importieren**“ übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- „**LastPass**“, „**Bitwarden**“ oder „**Google Passwortmanager**“: Die Exportseite des Passwortmanagers wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei „**Ausführen**“ für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export weiter. In einer Zeile steht, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die Mail innerhalb von 10 Minuten in einem verbundenen Postfach eintrifft. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf einem Handy wird die Ansicht an die Stelle vergrößert, an der du etwas eingeben musst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte angezeigt, mit denen du den Vorgang manuell abschließt. Deine Machine übernimmt die Datei, liest sie einmal aus und löscht sie.
- „**1Password**“: Exportiere eine CSV-Datei aus der 1Password-App auf einem Computer und wähle dann diese Datei aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort aus. Das gilt auch für `lpass` von LastPass.
- „**Aus einer Exportdatei**“: Verwende eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Wähle anschließend durch Antippen aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Masterpasswort nie ein und liest es nie aus. Außerdem zeigt sie der Assistentin die Seite nie an. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die passende Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter „**Prüfungen**“ siehst du, wie deine Machine eingehende Daten ausliest: die letzten Prüfungen und was sie jeweils gefunden haben. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin steht, was sie ausliest und was sie senden kann.
