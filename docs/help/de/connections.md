---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: Sieh, wie es um jede steht, füge eine neue hinzu oder trenne eine Verbindung.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 528a0ac84b79a4f4
---
## Wie es läuft

Im Tab „**Verbindungen**“ sind deine Quellen nach Art sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf „**Verbindungen**“, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle steht in einer Zeile: mit ihrem Status (Verbunden, Erster Sync steht aus, Verbindet sich automatisch neu oder Braucht deine Hilfe) und den zuletzt eingegangenen Daten. Tippe darauf, um ihre Karte und „**Details**“ zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Die Zähler zeigen alles, was die Quelle eingebracht hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der Dienst es benennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder danach, wem das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Handle, falls sie nicht bereits im Namen stehen. Haben zwei Quellen derselben Art denselben Namen, wird auch angezeigt, woran du sie unterscheiden kannst, zum Beispiel Slack oder X oder die Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie erst handelt, wenn du auf „**Senden**“ tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter „**Weitere hinzufügen**“ eine Quelle aus. Wenn noch keine Quelle verbunden ist, findest du sie unter der Liste. Zuletzt kommen die allgemeinen Optionen: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und ist deshalb unter Kalender zu finden.

Jede Art bietet nur die dazugehörigen Quellen. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jeder Art findest du ganz unten **Quelle fehlt? Frag danach.** Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und „**Zurück**“ angezeigt.

„**Für dich vorgeschlagen**“ wird oben auf der Seite „**Verbindungen**“ angezeigt, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile: etwa E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Informationen werden auf deiner Machine gezählt, es wird nichts davon übertragen. Eine bereits verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für seine Chats und unter **Meetings** als **Teams-Meetings** für seine Meetingnotizen. Beide nutzen dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird also auch die andere verbunden.

Eine bereits verbundene Quelle ist in der Liste mit ihrem Konto gekennzeichnet. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Das Formular weist darauf hin und verlinkt auf die bereits verbundene Quelle.

Gib die erforderlichen Angaben ein, etwa einen Schlüssel oder eine Adresse. Wähle **Arbeit** und das Unternehmen oder **Privat** aus. Bei E-Mail und Kalender wirst du nur gefragt, wenn die Adresse keine Zuordnung erkennen lässt. Tippe dann auf „**Verbinden**“. Bei Websites wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, geht es automatisch weiter. GitHub, WhatsApp und Codex zeigen einen Code zum Eingeben an. Bei Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Mit „**Abbrechen**“ wird der Vorgang beendet. Hast du die Einrichtung vor dem Abschluss verlassen? Öffne „**Verbindungen**“ erneut, auf einem beliebigen Gerät, und der Vorgang wird an derselben Stelle fortgesetzt. Sobald die Verbindung steht, beginnt deine Machine sofort mit dem Lesen und zeigt dir den Status des ersten Syncs.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die entsprechende Anmeldeschaltfläche, zum Beispiel „**Mit Google anmelden**“. Du kehrst zu diesem Formular zurück, wo du siehst, ob die Anmeldung geklappt hat. Auch GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy zeigen ihren Code hier an.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf „**Diese Machine koppeln**“. Bei einigen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel deine eigene App oder einen Schlüssel.

„**Neu verbinden**“ bei einer Quelle und in „**Braucht dich**“ öffnet dasselbe Formular. Auf deinem eigenen Computer bewirkt `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle zählt entweder als Arbeit, für ein Unternehmen, das du angibst, oder als privat. Ändere die Zuordnung unter „**Details**“. **Geschätzt** bedeutet, dass deine Machine sie anhand der Adresse festgelegt hat. Arbeitsaufgaben warten auf deine Arbeitstage.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse festgelegt, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com zählt als privat, die Domain deines Teams als Arbeit. Ist die Zuordnung nicht klar, wirst du direkt nach der Anmeldung einmal gefragt. Mit „**Ändern**“ legst du sie selbst fest. Wenn deine E-Mails später auf die andere Zuordnung hindeuten, fragt dich die Aufgabe „**Hol mehr aus The Machine heraus**“ einmal, ob du sie ändern möchtest.

## Funktionen

Eine Quelle kann Signale einbringen, aus denen Aufgaben werden, Aktionen für deine Aufgaben ausführen, etwa ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern, oder beides. Bei Quellen mit beiden Funktionen findest du unter „**Details**“ für jede einen Schalter: **Liefert Signale** und **Kann Dinge tun**. Eine Funktion muss eingeschaltet bleiben. Um beide auszuschalten, trenne die Verbindung. Bei einem Chat, Todoist, Microsoft To Do und Google Tasks gibt es nur **Kann Dinge tun**.

Wenn **Liefert Signale** ausgeschaltet ist, wird nichts synchronisiert. Wenn **Kann Dinge tun** ausgeschaltet ist, liest, entwirft oder ändert deine Machine damit nichts.

## Quelle entfernen

Öffne die Quelle, dann „**Details**“ und anschließend „**Trennen**“. Sie wird dann nicht mehr gelesen. Bereits eingegangene Daten bleiben erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung auf deiner Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter „**Kürzlich getrennt**“ werden die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten aufgeführt, die du in den letzten 30 Tagen entfernt hast, sowie der Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es werden weitere Versuche unternommen. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto steht unter seiner eigenen Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Aktiviere bei der Anmeldung bei Websites wie LinkedIn oder X das Kästchen „**Für nächstes Mal speichern**“. Unter „**Anmeldungen**“ werden die gespeicherten Anmeldungen dann aufgelistet. Wenn eine Website deine Machine abmeldet, meldet sie sich mit einem Tippen wieder an. Passwörter bleiben auf deiner Machine verschlüsselt. Mit „**Vergessen**“ entfernst du eine Anmeldung.

Eine Website kann mehrere Konten verwenden, zum Beispiel **Arbeit** und **Privat**. „**Speichern unter**“ verwendet zunächst die Zuordnung der Aufgabe. Mit „**Anderer Name …**“ kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto gemeint ist, wirst du einmal im Dialog gefragt und deine Auswahl für diese Aufgabe gespeichert.

Unter „**Anmeldungen**“ wird jede Website einmal aufgeführt, darunter ihre Konten: mit dem Benutzernamen und einem Menü, in dem die Zuordnung steht. Du kannst sie dort jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, wird „**Arbeit oder privat?**“ angezeigt, bis du eine Zuordnung auswählst. Wenn du die Zuordnung änderst, wählt eine Aufgabe, die diese Anmeldung verwendet hat, erneut ein Konto aus.

Mit „**Importieren**“ kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei „**Ausführen**“ einer Aufgabe. Melde dich dort an und deine Machine klickt weiter zum Export. Eine Zeile zeigt, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach ankommt. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht auf die Stelle vergrößert, an der du etwas eingeben musst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschluss angezeigt. Deine Machine übernimmt die Datei, liest sie einmal und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie dann aus. Wenn 1Passwords `op` auf deiner Machine angemeldet ist, werden die Daten stattdessen von dort gelesen. Das gilt auch für `lpass` von LastPass.
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, wenn du fertig bist.

Wähle dann die Anmeldungen aus, die du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es und zeigt der Assistentin auch nicht die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse oder eine andere Subdomain.

## Prüfungen

Unter „**Prüfungen**“ siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und was dabei gefunden wurde. Siehe [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin erfährst du, was die Verbindung liest und was sie senden kann.
