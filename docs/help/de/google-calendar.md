---
title: Google Kalender
area: connections
summary: Deine Termine, damit du vorbereitet bist und anschließend nachfassen kannst. Es ändert sich nichts, solange du nicht tippst.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1f6790b2877df070
---
## Was gelesen wird

Deine Termine der letzten 7 Tage und der kommenden 30 Tage. Wiederkehrende Termine werden einzeln angezeigt. Sie erscheinen im Tab [Kalender](calendar.md) und helfen dir bei Aufgaben zu Meetings. Dateien, die an einer Einladung hängen, werden nur mit Titel und Link gespeichert.

## Was möglich ist

Von allein passiert nichts. Die Machine beantwortet keine Einladungen und lädt Personen erst ein, wenn du sie anhand ihres Namens und ihrer Adresse bestätigst.

Wenn die Anmeldung Schreibzugriff auf Kalender erlaubt, kannst du Termine ohne Gäste in deinem eigenen Kalender oder in einem freigegebenen Kalender, den du bearbeiten darfst, hinzufügen, ändern oder löschen. Jede Änderung muss von dir bestätigt werden: im [Kalender](calendar.md) oder bei einer Aufgabe, die diese Möglichkeit anbietet. Eine Anmeldung über **Google verbinden** erlaubt nur das Lesen.

Auf deinem eigenen Computer kann eine Aufgabe auch eine Änderung in einem anderen Kalender dieses Google-Kontos anbieten, der nicht unter **Verbindungen** steht. Dabei werden Kalender und Konto genannt. Es ändert sich nichts, bis du tippst. Wenn du selbst um die Änderung bittest, kann deine Machine sie auch direkt vornehmen.

In deinem eigenen Kalender kannst du auch über das Formular im [Kalender](calendar.md) Personen einladen. Die Schaltfläche zeigt an, wie viele Personen eine Einladung erhalten. Google verschickt die Einladungen, sobald du tippst.

### Personen über eine Aufgabe einladen

Bitte in einer Aufgabe darum, zum Beispiel: „Trag das für Donnerstag um 15 Uhr ein und lade Sam ein.“ Die Aufgabe zeigt alle Gäste mit Namen und Adresse an. Die Schaltfläche nennt die Anzahl: **„2 hinzufügen und einladen“**. Google mailt ihnen die Einladung erst, nachdem du sie bestätigt hast. Wenn sich die Gäste, die Uhrzeit oder der Titel des Termins inzwischen geändert haben, wird nichts verschickt. Die Aufgabe weist dich darauf hin, und du musst erneut darum bitten.

- Du kannst auch Gäste zu einem Termin hinzufügen, den du organisierst, oder sie daraus entfernen. Bei einem Termin, zu dem bereits Gäste eingeladen sind, ändert eine Aufgabe sonst nichts.
- Gäste können Personen aus den Nachrichten der Aufgabe sein oder Personen, die du nennst oder deren Adresse du eingibst. Wenn jemand zwei Adressen hat oder zwei Personen denselben Namen tragen, wirst du gefragt, welche Person du meinst.
- Wenn der Termin bereits mit einigen dieser Gäste in deinem Kalender steht, kannst du die anderen hinzufügen lassen, damit niemand doppelt eingeladen wird.
- In [Talk](talk-live.md) nennt die Frage die Gäste. Du antwortest mit Ja. Bei mehr als fünf Gästen musst du die Bestätigung auf dem Bildschirm abgeben.
- Das funktioniert in deinem eigenen Kalender, wenn die Anmeldung Schreibzugriff erlaubt. In einem Kalender, der für dich freigegeben wurde, bietet die Machine den Termin ohne Gäste an und weist dich darauf hin. Outlook-Kalender lassen sich nicht über The Machine ändern.

## Verbinden

Bei einer gehosteten Machine wird Google zusammen mit Gmail verbunden: Drücke auf deiner Einrichtungsseite unter **Mail und Kalender** auf **Google verbinden**.

Auf deinem eigenen Computer: Sobald die Machine [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer), öffne **Verbindungen**, dann **Kalender**, wähle Google Kalender aus und drücke auf **„Mit Google anmelden“**. Google wird zusammen mit Gmail verbunden.

Mit deiner eigenen App: Führe `assistant connect calendar` aus oder öffne dort **Eigene App nutzen**. Du wirst gefragt, welcher Kalender gelesen werden soll.

## Entfernen

- Bei einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Kalender für diese Adresse entfernt.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann den Kalender und **„Details“**, und drücke anschließend auf **„Trennen“**.

## In Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“ und dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort die App. Weitere Informationen findest du unter [Gmail](gmail.md).
