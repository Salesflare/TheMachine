---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihr Status, neue Quellen hinzufügen oder Verbindungen trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: e7a2e62a69051081
---
## So geht es ihnen

Der Tab **Verbindungen** listet deine Quellen nach Art auf. Darunter stehen **Anmeldungen** und **Prüfungen**. Auf dem Handy tippst du auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle erscheint als Zeile: mit ihrem Status (Verbunden, Wartet auf den ersten Sync, Verbindet automatisch erneut oder Braucht deine Hilfe) und den zuletzt eingegangenen Daten. Tippe auf eine Quelle, um ihre Karte und **Details** zu öffnen.

Ein fehlgeschlagener Sync, den ein späterer ausgeglichen hat, wird grau angezeigt. Nur ein Fehler, der weiterhin der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Die Zähler zeigen alles, was die Quelle eingebracht hat, auch den [Verlauf](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Jede Quelle ist nach ihrem Konto benannt, so wie der jeweilige Dienst es benennt: deine Adresse, ein X-Profil, ein Slack-Arbeitsbereich oder die Person, zu der das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat**, außerdem die Adresse oder der Handle, falls der Name das nicht bereits erkennen lässt. Bei zwei Quellen derselben Art mit gleichem Namen wird auch angegeben, woran du sie unterscheiden kannst, etwa an Slack oder X oder an der Adresse des Arbeitsbereichs.

Bei jeder Quelle steht außerdem in einer Zeile, was sie einbringt und, falls sie Aktionen ausführen kann, dass sie erst nach deinem Klick auf **Senden** oder deiner Bestätigung handelt.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du die Quellen unter der Liste. Zuletzt kommt jeweils eine allgemeine Option: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server liest Meetings, deshalb findest du es unter Kalender.

Jede Art bietet nur die dazugehörigen Quellen. Bei einer gehosteten Machine gibt es unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Jede Art endet mit **Quelle fehlt? Sag uns Bescheid.** Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** steht oben in **Verbindungen**, wenn deine Machine einen Grund für eine Quelle sieht. Der Grund wird in einer Zeile angezeigt: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine Einrichtung, die nicht abgeschlossen wurde. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** gekennzeichnet. Deine Machine zählt diese Signale, ohne dass etwas davon sie verlässt. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meetingnotizen. Beide verwenden dieselbe Microsoft-Anmeldung. Wenn du also eine verbindest, wird auch die andere verbunden.

In der Liste ist zu sehen, wenn du eine Quelle bereits verbunden hast, einschließlich ihres Kontos. Wähle sie aus, um eine weitere Quelle daneben hinzuzufügen. Im Formular steht, dass du eine weitere hinzufügst, und ein Link führt zu der bereits verbundenen Quelle.

Gib die erforderlichen Angaben ein, etwa einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem Namen deines Unternehmens oder **Privat** (bei E-Mail und Kalendern wirst du nur gefragt, wenn die Adresse keine Zuordnung ermöglicht) und tippe auf **Verbinden**. Bei Diensten wie LinkedIn oder X öffnet sich die Anmeldung im Browser deiner Machine. Sobald du angemeldet bist, geht es automatisch weiter. Bei GitHub, WhatsApp und Codex wird ein Code angezeigt, den du eingeben musst. Für Telegram-Chats und Signal-Chats erscheint ein QR-Code zum Scannen.

Mit **Abbrechen** brichst du das Hinzufügen ab. Hast du die Ansicht verlassen, bevor es abgeschlossen war? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Der Vorgang wird beim selben Schritt fortgesetzt. Sobald die Verbindung besteht, beginnt deine Machine sofort, die Quelle zu lesen, und zeigt dir den Status des ersten Syncs.

Bei einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Danach kehrst du zu diesem Formular zurück, das dir das Ergebnis anzeigt. Bei GitHub, WhatsApp, Codex, Telegram-Chats und deinem Android-Handy wird der Code ebenfalls hier angezeigt.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Bei manchen Quellen gibt es auch eine andere Anmeldemethode, etwa eine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** öffnest du dasselbe Formular. Auf deinem eigenen Computer erledigt `assistant connect` dasselbe im Terminal.

## Arbeit oder privat

Jede Quelle gilt als beruflich (für ein Unternehmen, das du angibst) oder privat. Du kannst das unter **Details** ändern. **Vermutet** bedeutet, dass deine Machine die Zuordnung anhand der Adresse gewählt hat. Aufgaben für die Arbeit werden erst an deinen Arbeitstagen bearbeitet.

Bei Google- und Microsoft-E-Mails und -Kalendern wird die Zuordnung anhand der Adresse vorgenommen, wenn sie eindeutig ist: Ein E-Mail-Anbieter wie Gmail oder Outlook.com gilt als privat, die Domain deines Teams als Arbeit. Andernfalls wirst du einmal direkt nach der Anmeldung gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Wenn deine E-Mails später auf die andere Zuordnung hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus** einmal, ob du sie ändern möchtest.

## Funktionen

Eine Quelle kann Signale einbringen (aus dem Eingangenen werden Aufgaben), Aktionen für deine Aufgaben ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Wenn sie beides kann, gibt es unter **Details** jeweils einen Schalter: **Liefert Signale** und **Kann Dinge tun**. Mindestens einer bleibt eingeschaltet. Wenn du beide ausschalten möchtest, trenne die Verbindung. Bei einem Chat gibt es nur **Kann Dinge tun**.

Wenn **Liefert Signale** ausgeschaltet ist, wird die Quelle nicht synchronisiert. Wenn **Kann Dinge tun** ausgeschaltet ist, liest, entwirft oder ändert deine Machine dort nie etwas.

## Quelle entfernen

Öffne die Quelle und dann **Details** und tippe auf **Trennen**. Sie wird nicht mehr gelesen. Bereits eingegangene Daten bleiben erhalten. Bei einer gehosteten Machine wird für Quellen, deren Anmeldung auf deiner Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** stehen die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten, die du in den letzten 30 Tagen entfernt hast, mit dem jeweiligen Zeitpunkt. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“ und es wird weiter versucht. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jede Quelle wird unter ihrer eigenen Art angezeigt: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Bei Websites wie LinkedIn oder X kannst du bei der Anmeldung **Für nächstes Mal speichern** aktivieren. Danach werden sie unter **Anmeldungen** aufgelistet. Wenn eine Website deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, etwa **Arbeit** und **Privat**. **Speichern unter** übernimmt standardmäßig die Zuordnung der jeweiligen Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen festlegen. Eine Aufgabe meldet sich mit dem passenden Konto an. Wenn das nicht eindeutig ist, fragt der Dialog einmal, welches Konto du verwenden möchtest, und merkt sich deine Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal aufgeführt, mit den zugehörigen Konten darunter: dem Benutzernamen und einem Menü mit der jeweiligen Zuordnung. Du kannst sie dort jederzeit ändern. Bei gespeicherten Anmeldungen, die angelegt wurden, bevor es Konten gab, steht **Arbeit oder privat?**, bis du eine Zuordnung auswählst. Wenn du die Zuordnung änderst, wählt eine Aufgabe, die diese Anmeldung verwendet hat, erneut ein Konto aus.

Mit **Importieren** übernimmst du Anmeldungen aus einem Passwortmanager. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite des jeweiligen Dienstes wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Deine Machine klickt sich dann bis zum Export durch. In einer Zeile steht, was du noch tun musst, etwa dein Masterpasswort eingeben. LastPass sendet dir einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eingeht. Andernfalls wirst du gebeten, die Bestätigung und den Export erneut durchzuführen. Auf dem Handy wird die Ansicht auf die Stelle vergrößert, an der du etwas eingeben musst. Wenn die Seite anders aussieht als erwartet, werden stattdessen die Schritte zum manuellen Abschluss angezeigt. Deine Machine übernimmt die Datei, liest sie einmal und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie dann aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, wird die Datei stattdessen von dort gelesen (bei `lpass` von LastPass ebenso).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, sobald du fertig bist.

Wähle anschließend die Anmeldungen aus, die du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dessen Masterpasswort nie ein und liest es nie. Auch der Assistentin wird die Seite nie angezeigt. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die zugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse oder eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine eingehende Daten liest: die letzten Prüfungen und die Ergebnisse der einzelnen Prüfungen. Weitere Informationen findest du unter [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel mit Angaben dazu, was sie liest und was sie senden kann.
