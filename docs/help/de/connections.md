---
title: Verbindungen
area: connections
summary: Deine Quellen an einem Ort: Status prüfen, neue hinzufügen oder trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 264081b7f0c6074e
---
## So läuft es

Der Tab **Verbindungen** führt deine Quellen nach Art auf. Darunter stehen **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle steht in einer Zeile: mit ihrem Status (Verbunden, wartet auf den ersten Sync, stellt die Verbindung automatisch wieder her oder braucht deine Hilfe) und den zuletzt eingegangenen Inhalten. Tippe auf die Quelle, um ihre Karte und **Details** zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer Sync ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der beim letzten Sync noch besteht, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Die Zahlen zeigen alles, was die Quelle eingebracht hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch ungeprüft ist. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der jeweilige Dienst es benennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder danach, wem das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Benutzername, falls der Name das nicht schon erkennen lässt. Bei zwei Quellen derselben Art mit demselben Namen steht auch dabei, woran du sie unterscheiden kannst, zum Beispiel an Slack oder X oder an der Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie erst handelt, wenn du **Senden** drückst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du sie unter der Liste. Am Ende stehen allgemeine Optionen: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings und steht deshalb unter Kalender.

Jede Art bietet nur die passenden Quellen. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Bei jeder Art steht am Ende **Quelle fehlt? Frag danach.** Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** erscheint oben in **Verbindungen**, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist mit **Vorgeschlagen** markiert. Diese Informationen werden auf deiner Machine gezählt und verlassen sie nicht. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams erscheint zweimal: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meeting-Notizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird deshalb auch die andere verbunden.

Eine Quelle, die du bereits verbunden hast, ist in der Liste mit ihrem Konto gekennzeichnet. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Das Formular weist darauf hin und enthält einen Link zur bereits verbundenen Quelle.

Gib die benötigten Angaben ein, etwa einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem Namen deiner Firma oder **Privat** aus und drücke **Verbinden**. Bei E-Mail und Kalender wirst du nur gefragt, wenn die Adresse keine eindeutige Zuordnung erlaubt. Bei einer Website wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, geht es automatisch weiter. Bei GitHub, WhatsApp und Codex wird ein Code angezeigt, den du eingeben musst. Bei Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Mit **Abbrechen** brichst du das Hinzufügen ab. Hast du den Vorgang vor dem Abschluss verlassen? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät, und du kannst beim selben Schritt weitermachen. Nach dem Verbinden beginnt deine Machine sofort, die Quelle zu lesen, und zeigt den Status des ersten Syncs an.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung benötigen: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und drücke auf die Schaltfläche zur Anmeldung, zum Beispiel **Mit Google anmelden**. Danach kehrst du zu diesem Formular zurück, das dir den Status anzeigt. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird der Code ebenfalls hier angezeigt.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Drücke beim ersten Mal auf **Diese Machine koppeln**. Bei einigen Quellen gibt es auch eine andere Möglichkeit, zum Beispiel über eine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** öffnest du dasselbe Formular. Auf deinem eigenen Computer macht `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird als Arbeit (für eine Firma, die du angibst) oder privat geführt. Ändere die Zuordnung unter **Details**. **Automatisch erkannt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit warten auf deine Arbeitstage.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com bedeutet privat, die Domain deines Teams bedeutet Arbeit. Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Wenn spätere E-Mails auf die andere Zuordnung hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Funktionen

Eine Quelle kann Signale einbringen (eingehende Inhalte werden zu Aufgaben), Aktionen für deine Aufgaben ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Wenn sie beides kann, findest du unter **Details** einen Schalter für jede Funktion: **Liefert Signale** und **Kann Dinge tun**. Mindestens eine Funktion bleibt eingeschaltet. Um beide zu beenden, musst du die Quelle trennen. Bei einem Chat, Todoist und Microsoft To Do gibt es nur **Kann Dinge tun**.

Wenn **Liefert Signale** ausgeschaltet ist, wird die Quelle nicht synchronisiert. Wenn **Kann Dinge tun** ausgeschaltet ist, liest, entwirft oder ändert deine Machine dort nichts.

## Quelle entfernen

Öffne die Quelle und dann **Details**. Wähle **Trennen**. Die Quelle wird nicht mehr gelesen. Was sie bereits eingebracht hat, bleibt erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung auf deiner Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** findest du Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, sowie den Zeitpunkt der Entfernung. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto steht unter seiner eigenen Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du beim Anmelden **Für nächstes Mal speichern** aktivieren. Die Website erscheint dann unter **Anmeldungen**. Wenn sie deine Machine abmeldet, meldet sich deine Machine mit einem Tippen wieder an. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, zum Beispiel **Arbeit** und **Privat**. **Speichern unter** verwendet zunächst die Zuordnung der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Wenn nicht klar ist, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal aufgeführt, mit den jeweiligen Konten darunter: dem Benutzernamen und einem Menü mit der Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei gespeicherten Anmeldungen, die vor der Unterstützung mehrerer Konten hinzugefügt wurden, steht **Arbeit oder privat?**, bis du eine Zuordnung auswählst. Eine Aufgabe, die eine Anmeldung verwendet hat, fragt nach einer Änderung der Zuordnung erneut nach dem passenden Konto.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite des Passwortmanagers öffnet sich im Browser deiner Machine und wird direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. Eine Zeile zeigt, was du noch tun musst, zum Beispiel dein Master-Passwort eingeben. LastPass schickt dir einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eintrifft. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht an die Stelle gezoomt, an der du etwas eingeben musst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschließen angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie anschließend.
- **1Password**: Exportiere über die 1Password-App auf einem Computer eine CSV-Datei und wähle sie dann aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort ein. Das gilt auch für `lpass` von LastPass.
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche die Datei, sobald du fertig bist.

Wähle anschließend aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Master-Passwort weder ein noch liest sie es und zeigt der Assistentin auch nie die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und was dabei gefunden wurde. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Zu jeder Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin steht, was die Verbindung liest und was sie senden kann.
