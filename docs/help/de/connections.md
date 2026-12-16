---
title: Verbindungen
area: connections
summary: Alle deine Quellen an einem Ort: ihr Status, neue Quellen hinzufügen oder Verbindungen trennen.
covers: tab:health, saved-signins
code: dashboard.html, onboarding.py
order: 1
translated: 1a8df9f5e0d59ba9
---
## So läuft’s

Auf dem Tab **Verbindungen** sind deine Quellen nach Art sortiert. Darunter findest du **Anmeldungen** und **Prüfungen**. Tippe auf dem Handy auf eine Art, um sie zu öffnen, und auf **Verbindungen**, um zurückzugehen. Eine Art mit einer Quelle, die dich braucht, wird zuerst geöffnet. Jede Quelle ist eine Zeile: mit ihrem Status (Verbunden, Erster Abgleich steht noch aus, Automatische erneute Verbindung oder Deine Hilfe wird benötigt) und den zuletzt eingegangenen Inhalten. Tippe darauf, um die Karte und **Details** zu öffnen.

Ein fehlgeschlagener Abgleich, den ein späterer Abgleich aufgeholt hat, wird grau angezeigt. Nur ein Fehler, der noch der letzte ist, wird als Problem angezeigt, zusammen mit dem Zeitpunkt des nächsten Versuchs.

Eine von deiner Machine erstellte Verbindung wartet zwischen gewöhnlichen Abrufen mindestens eine Minute. Wenn mehr Inhalte abzurufen sind, kann sie schneller lesen. Wenn bei mehreren Abrufen nichts Neues eingeht, kehrt sie zu ihrem gewohnten Tempo zurück.

Die Zähler zeigen alles, was sie abgerufen hat, auch den [Verlauf](history.md), was in den letzten 24 Stunden eingegangen ist und was noch nicht geprüft wurde. Bei einem Kalender werden die Termine gezählt.

Der Name jeder Quelle richtet sich nach ihrem Konto und danach, wie der jeweilige Dienst es nennt: deine Adresse, ein X-Profil, ein Slack-Arbeitsbereich oder die Person, der das Signal- oder Telegram-Konto gehört. Unter dem Namen steht zuerst **Arbeit** oder **Privat** sowie die Adresse oder der Handle, falls das nicht schon aus dem Namen hervorgeht. Gibt es zwei Quellen derselben Art mit demselben Namen, steht außerdem dabei, woran du sie unterscheiden kannst, etwa an Slack oder X oder an der Adresse des Arbeitsbereichs.

Jede Quelle erklärt außerdem in einer Zeile, welche Inhalte sie abruft und, falls sie Aktionen ausführen kann, dass sie das nur tut, wenn du auf **Senden** tippst oder die Aktion bestätigst.

## Quelle hinzufügen

Öffne eine Art (**E-Mail**, **Kalender**, **Chat**, **Meetings**, **Dokumente und Dateien**, **Kunden**, **Projekte und Aufgaben**, **Code**, **Andere**) und wähle unter **Weitere hinzufügen** eine Quelle aus. Wenn noch keine verbunden ist, findest du die Auswahl unter der Liste. Zuletzt kommen die Optionen für weitere Quellen: **Andere E-Mail** unter E-Mail sowie **Kalenderlink (ICS)** und **Anderer Kalender** unter Kalender. Exchange Server ruft Meetings ab und ist deshalb unter Kalender zu finden.

Jede Art zeigt nur die passenden Quellen. Auf einer gehosteten Machine findest du unter **E-Mail** außerdem **Google verbinden**, **Microsoft verbinden** und **Andere E-Mail verbinden**. Am Ende jeder Art steht **Quelle nicht dabei? Frag danach.** Wenn das Formular einer Quelle geöffnet ist, werden nur das Formular und **Zurück** angezeigt.

**Für dich vorgeschlagen** erscheint oben auf **Verbindungen**, wenn deine Machine einen Grund für eine Quelle erkennt. Der Grund wird in einer Zeile genannt: E-Mails von Stripe, Zoom-Meetings in deinem Kalender, Nachrichten mit Links zu Google Docs oder eine nicht abgeschlossene Einrichtung. Die Quelle bleibt außerdem in ihrer eigenen Gruppe und ist dort als **Vorgeschlagen** gekennzeichnet. Diese Inhalte werden auf deiner Machine gezählt und verlassen sie nicht. Eine verbundene Quelle wird nie vorgeschlagen.

Microsoft Teams wird zweimal angezeigt: unter **Chat** für Chats und unter **Meetings** als **Teams-Meetings** für Meetingnotizen. Für beide wird dieselbe Microsoft-Anmeldung verwendet. Wenn du eine verbindest, wird deshalb auch die andere verbunden.

In der Liste ist eine bereits verbundene Quelle mit ihrem Konto gekennzeichnet. Wähle sie aus, um eine weitere hinzuzufügen. Das Formular weist darauf hin und verlinkt auf die bereits verbundene Quelle.

Gib die erforderlichen Informationen ein, zum Beispiel einen Schlüssel oder eine Adresse, wähle **Arbeit** mit dem zugehörigen Unternehmen oder **Privat** und tippe auf **Verbinden**. Bei E-Mail und Kalender wird nur dann nachgefragt, wenn die Adresse keine Zuordnung ermöglicht. Bei Websites wie LinkedIn oder X wird die Anmeldung im Browser deiner Machine geöffnet. Danach geht es automatisch weiter. Bei GitHub, WhatsApp und Codex wird ein Code angezeigt, den du eingeben musst. Für Telegram-Chats und Signal-Chats wird ein QR-Code zum Scannen angezeigt.

Mit **Abbrechen** beendest du das Hinzufügen. Hast du den Vorgang abgebrochen, bevor er abgeschlossen war? Öffne **Verbindungen** erneut, auf einem beliebigen Gerät. Der Vorgang wird an derselben Stelle fortgesetzt. Sobald die Quelle verbunden ist, beginnt deine Machine sofort mit dem Abruf und zeigt dir den Status des ersten Abgleichs.

Auf einer gehosteten Machine meldest du dich direkt hier bei Quellen an, die eine eigene Anmeldung haben: Google, Microsoft (Outlook, OneDrive und Teams), Google Meet, Google Docs, Slack, Zoom, Stripe, Intercom, Salesforce und Trello.

Wähle **Arbeit** oder **Privat** und tippe auf die Anmeldeschaltfläche, zum Beispiel **Mit Google anmelden**. Danach kehrst du zu diesem Formular zurück, wo der Status angezeigt wird. Auch der Code für GitHub, WhatsApp, Codex, Telegram-Chats und dein Android-Handy wird hier angezeigt.

Auf deinem eigenen Computer meldest du dich bei denselben Quellen an, sobald deine Machine mit deinem Konto gekoppelt ist. Tippe beim ersten Mal auf **Diese Machine koppeln**. Bei einigen Quellen gibt es noch eine andere Möglichkeit, etwa über deine eigene App oder einen Schlüssel.

Mit **Neu verbinden** bei einer Quelle oder unter **Braucht dich** wird dasselbe Formular geöffnet. Auf deinem eigenen Computer macht `assistant connect` dasselbe in einem Terminal.

## Arbeit oder privat

Jede Quelle wird als Arbeit (für ein Unternehmen, das du angibst) oder privat eingestuft. Ändere die Einstellung unter **Details**: Im Menü stehen deine Unternehmen, **Privat** und **Arbeit, andere Firma…**. **Vermutet** bedeutet, dass deine Machine die Zuordnung anhand der Adresse vorgenommen hat. Aufgaben für die Arbeit werden auf deine Arbeitstage verschoben.

Bei E-Mails und Kalendern von Google und Microsoft wird die Zuordnung anhand der Adresse vorgenommen, sofern sie eindeutig ist: Bei einem E-Mail-Anbieter wie Gmail oder Outlook.com ist sie privat, bei der Domain deines Teams beruflich. Andernfalls wirst du direkt nach der Anmeldung einmal gefragt. Mit **Ändern** legst du die Zuordnung selbst fest. Falls spätere E-Mails auf die andere Zuordnung hindeuten, fragt dich die Aufgabe **Hol mehr aus The Machine heraus**, ob du sie ändern möchtest.

## Was Quellen können

Eine Quelle kann Inhalte abrufen (die dann zu Aufgaben werden), Aufgaben für dich ausführen (ein Dokument lesen oder nach deiner Bestätigung etwas senden, beantworten oder ändern) oder beides. Unter **Details** findest du für jede Funktion einen Schalter, der mit den jeweiligen Begriffen der Quelle beschriftet ist:

- E-Mail: **E-Mails lesen** und **Von dir genehmigte E-Mails senden**.
- Google Calendar: **Termine lesen** und **Von dir genehmigte Termine hinzufügen und ändern**.
- Chats: **Von dir genehmigte Nachrichten senden**. Intercom: **Von dir genehmigte Antworten senden**.
- Docs und Notion: **Kommentare und geteilte Beiträge lesen** (Notion: **Seiten und Kommentare lesen**) und **Dokumente öffnen und von dir genehmigte Änderungen vornehmen** (Notion: **Seiten öffnen und von dir genehmigte Änderungen vornehmen**).
- Linear: **Vorgänge lesen** und **Von dir genehmigte Vorgänge hinzufügen und aktualisieren**.
- Todoist, Microsoft To Do und Google Tasks: **Aufgaben hinzufügen und abschließen**.
- Obsidian: **Von dir genehmigte Notizen bearbeiten**.

Ein Schalter bleibt immer eingeschaltet. Wenn du beide Funktionen stoppen möchtest, trenne die Verbindung. Bei einem Chat, einer Aufgaben-App und Obsidian gibt es nur den zweiten Schalter. Inhalte, die sie abrufen, werden immer abgerufen.

Wenn der erste Schalter ausgeschaltet ist, wird nichts synchronisiert. Wenn der zweite Schalter ausgeschaltet ist, liest, entwirft oder ändert deine Machine nichts mit dieser Quelle. Bei Obsidian ist **Von dir genehmigte Notizen bearbeiten** ausgeschaltet, bis du es einschaltest.

## Quelle entfernen

Öffne die Quelle und dann **Details** und tippe auf **Trennen**. Sie ruft dann keine Inhalte mehr ab. Bereits abgerufene Inhalte bleiben erhalten. Auf einer gehosteten Machine wird bei Quellen, deren Anmeldung auf deiner Einrichtungsseite verwaltet wird (Google, Microsoft, Google Meet, Slack, Zoom, Stripe und Salesforce), **Trennen ↗** angezeigt. Damit öffnest du deine Einrichtungsseite.

Unter **Kürzlich getrennt** werden die Google-, Microsoft-, Zoom-, Slack-, Stripe- und Salesforce-Konten aufgeführt, die du in den letzten 30 Tagen entfernt hast, einschließlich des Zeitpunkts. Bis der Dienst die Trennung bestätigt, steht dort „Ausstehend“, und die Bestätigung wird erneut angefragt. Ein Google-Konto wird nur einmal angezeigt, auch wenn Google Meet oder Docs eine eigene Anmeldung hatte. Jedes Konto erscheint unter seiner eigenen Art: ein Google- oder Microsoft-Konto unter **E-Mail**, Slack unter **Chat**.

## Gespeicherte Anmeldungen

Aktiviere bei der Anmeldung bei Websites wie LinkedIn oder X die Option **Für nächstes Mal speichern**. Unter **Anmeldungen** werden diese dann aufgeführt. Wenn eine Website deine Machine abmeldet, kannst du sie mit einem Tippen wieder anmelden. Die Passwörter bleiben auf deiner Machine verschlüsselt. Mit **Vergessen** entfernst du eine Anmeldung.

Eine Website kann mehrere Konten haben, etwa **Arbeit** und **Privat**. **Speichern unter** verwendet zunächst die Zuordnung der Aufgabe. Mit **Anderer Name …** kannst du einen eigenen Namen vergeben. Eine Aufgabe meldet sich mit dem passenden Konto an. Ist nicht klar, welches Konto passt, fragt der Dialog einmal nach und merkt sich deine Auswahl für diese Aufgabe.

Unter **Anmeldungen** wird jede Website einmal mit ihren Konten darunter aufgeführt: mit dem Benutzernamen und einem Menü für die Zuordnung. Dort kannst du die Zuordnung jederzeit ändern. Bei Anmeldungen, die gespeichert wurden, bevor es Konten gab, wird **Arbeit oder privat?** angezeigt, bis du eine Zuordnung auswählst. Eine Aufgabe, die diese Anmeldung verwendet hat, fragt nach einer Änderung der Zuordnung erneut nach dem Konto.

Mit **Importieren** kannst du Anmeldungen aus einem Passwortmanager übernehmen. Wähle einen aus:

- **LastPass**, **Bitwarden** oder **Google Passwortmanager**: Die Exportseite wird im Browser deiner Machine geöffnet und direkt im Dialog angezeigt, wie bei **Ausführen** für eine Aufgabe. Melde dich dort an. Danach klickt sich deine Machine bis zum Export durch. In einer Zeile steht, was du noch tun musst, zum Beispiel dein Masterpasswort eingeben. LastPass schickt dir einen Link, um den Export zu bestätigen. Deine Machine startet den Export einmal und öffnet den Link selbst, wenn die E-Mail innerhalb von 10 Minuten in einem verbundenen Postfach eintrifft. Andernfalls wirst du gebeten, den Export erneut zu bestätigen und zu starten. Auf dem Handy wird die Ansicht auf die Stelle gezoomt, an der du etwas eingeben musst. Sieht die Seite anders aus als erwartet, werden stattdessen die Schritte zum manuellen Abschluss angezeigt. Deine Machine übernimmt die Datei, liest sie einmal ein und löscht sie.
- **1Password**: Exportiere in der 1Password-App auf einem Computer eine CSV-Datei und wähle sie anschließend aus. Wenn `op` von 1Password auf deiner Machine angemeldet ist, liest sie die Daten stattdessen von dort ein (bei `lpass` von LastPass ebenfalls).
- **Aus einer Exportdatei**: eine CSV-Datei aus 1Password, LastPass, Bitwarden oder Chrome. Lösche sie, wenn du fertig bist.

Wähle anschließend aus, welche Anmeldungen du behalten möchtest. Deine Machine meldet sich nie für dich bei deinem Passwortmanager an, gibt dein Masterpasswort weder ein noch liest sie es und zeigt der Assistentin die Seite nie an. Du gibst das Passwort selbst auf der Seite ein.

Eine gespeicherte Anmeldung wird nur für die dazugehörige Webadresse verwendet: dieselbe Website, `https` und derselbe Port. Nicht für eine ähnlich aussehende Adresse und nicht für eine andere Subdomain.

## Prüfungen

Unter **Prüfungen** siehst du, wie deine Machine die eingehenden Inhalte liest: die letzten Prüfungen und die Ergebnisse jeder Prüfung. Siehe [Keine neue Aufgabe](reviews-paused.md).

Für jede Verbindung gibt es in diesem Abschnitt einen eigenen Artikel, in dem steht, welche Inhalte sie liest und was sie senden kann.
