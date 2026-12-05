---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: Sieh dir ihren Status an, füge neue hinzu oder trenne die Verbindung.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: f0b908e223714763
---
## So geht’s

Der Tab **Verbindungen** listet deine Quellen nach Kategorie auf. Darunter findest du **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Kategorie, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Kategorie mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle wird als Zeile angezeigt: mit ihrem Status (Verbunden, Erster Abgleich steht aus, Automatische Wiederverbindung oder Deine Hilfe ist nötig) und den zuletzt eingegangenen Inhalten. Tippe darauf, um die Karte und **Details** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Die Zahlen zeigen alles, was die Quelle eingebracht hat, einschließlich des [Verlaufs](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender zählen die Termine.

Jede Quelle ist nach ihrem Konto benannt, so wie der jeweilige Dienst es benennt: nach deiner Adresse, einem X-Profil, einem Slack-Arbeitsbereich oder danach, wem der Signal- oder Telegram-Account gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, dazu die Adresse oder der Handle, falls der Name das nicht bereits verrät. Haben zwei Quellen derselben Kategorie denselben Namen, steht zusätzlich dabei, woran du sie unterscheiden kannst, etwa Slack oder X oder die Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie das erst tut, wenn du auf **Senden** tippst oder es bestätigst.

## Quelle hinzufügen

Öffne eine Kategorie (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine Quelle verbunden ist, findest du sie unter der Liste. Zuletzt kommt eine Sammeloption: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Besprechungen und steht deshalb unter Kalender.

Jede Kategorie bietet nur passende Quellen. Auf einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Am Ende jeder Kategorie steht **Fehlt eine Quelle? Frag danach.** Ist das Formular einer Quelle geöffnet, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** erscheint oben in **Verbindungen**, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund steht in einer Zeile: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine Einrichtung, die nicht abgeschlossen wurde. Die Quelle bleibt auch in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** markiert. Diese Informationen werden auf deiner Machine gezählt und verlassen sie nicht. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Besprechungsnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du eine verbindest, wird also auch die andere verbunden.

Eine bereits verbundene Quelle ist mit ihrem Konto in der Liste gekennzeichnet. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Im Formular steht, dass du eine weitere hinzufügst, und es enthält einen Link zur bereits verbundenen Quelle.

Gib die erforderlichen Angaben ein, etwa einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem Namen des Unternehmens oder **Privat** (bei E-Mail und Kalendern wirst du nur gefragt, wenn die Adresse keine Zuordnung erkennen lässt) und tippe auf **Verbinden**. Bei Diensten wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, geht es automatisch weiter. GitHub, WhatsApp und Codex zeigen einen Code an, den du eingeben musst. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Mit **Abbrechen** wird der Vorgang beendet. Hast du die Einrichtung vorher verlassen? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Der Vorgang wird an derselben Stelle fortgesetzt. Nach dem Verbinden beginnt deine Machine sofort mit dem Lesen und zeigt dir den Status des ersten Abgleichs.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Anmeldeschaltfläche der Quelle, zum Beispiel **Mit Google anmelden**. Du kehrst zu diesem Formular zurück, wo das Ergebnis angezeigt wird. GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy zeigen ihren Code ebenfalls hier an.

Auf deinem eigenen Computer melden sich dieselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Für manche gibt es außerdem eine andere Möglichkeit, etwa eine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** wird dasselbe Formular geöffnet. Auf deinem eigenen Computer führt `assistant connect` im Terminal zum selben Ergebnis.

## Arbeit oder privat?

Jede Quelle wird als Arbeit (für ein Unternehmen, das du angibst) oder privat eingestuft. Ändere die Zuordnung unter **Details**. **Geschätzt** bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit warten auf deine Arbeitstage.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Wenn spätere E-Mails auf die andere Zuordnung hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus**, ob du sie ändern möchtest.

## Funktionen

Eine Quelle kann Signale einbringen (eingehende Inhalte werden zu Aufgaben), Aktionen für deine Aufgaben ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Wenn sie beides kann, findest du unter **Details** für jede Funktion einen Schalter: **Liefert Signale** und **Kann Dinge tun**. Eine Funktion muss eingeschaltet bleiben. Wenn du beide ausschalten möchtest, trenne die Verbindung. Bei einem Chat, Todoist, Microsoft To Do, Google Tasks und Obsidian gibt es nur **Kann Dinge tun**.

Wenn **Liefert Signale** ausgeschaltet ist, wird nichts abgeglichen. Wenn **Kann Dinge tun** ausgeschaltet ist, liest, entwirft oder ändert deine Machine nichts über diese Quelle. Bei Obsidian ist **Kann Dinge tun** ausgeschaltet, bis du es aktivierst.

## Quelle entfernen

Öffne die Quelle und dann **Details** und tippe auf **Trennen**. Die Quelle wird nicht mehr gelesen. Was sie bereits eingebracht hat, bleibt erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung auf deiner Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** findest du Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, sowie den Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto wird unter seiner jeweiligen Kategorie angezeigt: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Aktiviere beim Anmelden bei Websites wie LinkedIn oder X die Option **Für nächstes Mal speichern**. Unter **Anmeldungen** werden sie dann aufgelistet. Wenn dich eine Website bei deiner Machine abmeldet, kannst du dich mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten verwenden, etwa für **Arbeit** und **Privat**. Bei **Speichern unter** wird zuerst die Zuordnung der Aufgabe verwendet. Mit **Anderer Name …** kannst du einen eigenen Namen eingeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, wirst du einmal im Dialog gefragt. Deine Auswahl wird für diese Aufgabe gespeichert.

Unter **Anmeldungen** wird jede Website einmal mit ihren Konten darunter aufgelistet: mit dem Benutzernamen und einem Menü für die Zuordnung. Du kannst die Zuordnung dort jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, steht **Arbeit oder privat?**, bis du eine Zuordnung auswählst. Ändere die Zuordnung einer gespeicherten Anmeldung, wählt eine Aufgabe, die sie bereits verwendet hat, die Anmeldung erneut aus.

Mit **Importieren** kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. In einer Zeile steht, was du noch erledigen musst, etwa dein Masterpasswort eingeben. LastPass sendet dir einen Link, um den Export zu bestätigen. Deine Machine startet den Vorgang einmal, öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eintrifft, und bittet dich andernfalls, den Export erneut zu bestätigen und zu starten. Auf einem Handy wird die Ansicht an die Stelle gezoomt, an der du etwas eingibst. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte angezeigt, mit denen du den Vorgang manuell abschließt. Deine Machine übernimmt die Datei, liest sie einmal und löscht sie.
- **1Password**: Exportiere eine CSV-Datei über die 1Password-App auf einem Computer und wähle dann diese Datei aus. Ist `op` von 1Password auf deiner Machine angemeldet, werden die Daten stattdessen von dort eingelesen (bei `lpass` von LastPass ebenfalls).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Wähle anschließend aus, welche Anmeldungen gespeichert werden sollen. Deine Machine meldet dich nie selbst bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es und zeigt der Assistentin auch nie die Seite. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für ihre eigene Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Inhalte liest: die letzten Prüfungen und die Ergebnisse jeder einzelnen. Siehe [Keine neue Aufgabe](reviews-paused.md).

Zu jeder Verbindung gibt es in diesem Abschnitt einen eigenen Artikel. Darin steht, was sie liest und was sie senden kann.
