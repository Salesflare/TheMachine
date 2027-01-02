---
title: Google Kalender
area: connections
summary: Deine Meetings, damit du gut vorbereitet bist und nachfassen kannst. Es ändert sich nichts, bis du tippst.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1d93cbc487508308
---
## Was gelesen wird

Deine Termine von 7 Tagen zurück bis 30 Tage voraus, einschließlich wiederkehrender Termine. Spätere Termine werden gelesen, wenn du sie öffnest oder danach fragst. Termine, die die Machine hinzufügt, sind sofort verfügbar. Sie werden im Tab [Kalender](calendar.md) angezeigt und helfen bei Aufgaben zu Meetings. An Einladungen angehängte Dateien werden nur mit ihrem Titel und Link gespeichert.

## Was du damit tun kannst

Von selbst passiert nichts. Die Machine beantwortet Einladungen nie und lädt Personen erst ein, wenn du sie mit Namen und Adresse bestätigst.

Wenn die Anmeldung Schreibzugriff auf Kalender hat, kannst du auf deinem eigenen oder einem geteilten Kalender, den du bearbeiten darfst, Termine ohne Gäste hinzufügen, ändern oder löschen. Jede Änderung bestätigst du durch Tippen: im [Kalender](calendar.md) oder bei einer Aufgabe, die diese Option anbietet.

**Google verbinden**, **Mit Google anmelden** und `assistant connect calendar` bitten Google nur um Lesezugriff. Auf deinem eigenen Computer kann eine Anmeldung mit `gog`, der du selbst Schreibzugriff auf den Kalender gewährt hast, Änderungen vornehmen.

Auf deinem eigenen Computer kann eine Aufgabe auch eine Änderung in einem anderen Kalender dieses Google-Kontos anbieten, der nicht unter **Verbindungen** aufgeführt ist. Sie nennt den Kalender und das Konto und ändert nichts, bis du tippst. Wenn du die Änderung selbst anfragst, kann deine Machine sie auch direkt vornehmen.

Mit einer Anmeldung, die Schreibzugriff hat, kannst du über das Formular im [Kalender](calendar.md) auch Personen einladen. Auf der Schaltfläche steht, wie viele eine Einladung erhalten. Google verschickt die Einladungen, sobald du tippst.

### Personen über eine Aufgabe einladen

Dafür brauchst du eine Anmeldung mit Schreibzugriff. Bitte in einer Aufgabe darum, zum Beispiel: „Trag das für Donnerstag um 3 ein und lade Sam ein.“ Die Aufgabe zeigt alle Gäste mit Namen und Adresse. Auf der Schaltfläche steht die Anzahl: **Hinzufügen und 2 einladen**. Google schickt ihnen die Einladung per E-Mail, sobald du sie bestätigst, nicht vorher. Wenn sich die Gäste, die Uhrzeit oder der Titel des Termins inzwischen geändert haben, wird nichts verschickt. Die Aufgabe weist dich darauf hin, und du musst die Änderung erneut anfragen.

- Du kannst auch Gäste zu einem Termin hinzufügen, den du organisierst, oder sie daraus entfernen. Hat ein Termin bereits Gäste, ändert sich über eine Aufgabe sonst nichts.
- Mit **Bearbeiten** kannst du einen Gast entfernen, bevor etwas verschickt wird. Um jemand anderen einzuladen, nutze **Änderungen anfragen**.
- Nenne Gäste so, wie du von ihnen sprichst: „Lade Sam ein“, „Lade auch meine Tochter ein“. Die Adresse stammt aus deinem [Graph](graph.md), du musst sie also nicht buchstabieren. Bei mehreren Adressen nimmt sie die, mit der du die Person schon einmal eingeladen hast, sonst die, die ihr beide am häufigsten verwendet.
- Wenn mehrere Personen zu einem Namen passen, nimmt sie jemanden aus deiner Familie oder die Person, der du offensichtlich am nächsten stehst. Wenn sie sich trotzdem nicht sicher ist, fragt sie einmal nach, wen du meinst, und bereitet den Termin in der Zwischenzeit mit den anderen vor.
- Bis zu 12 Termine auf einmal erscheinen in einer Liste mit einer Schaltfläche, zum Beispiel **9 Termine hinzufügen und 2 einladen**. In der Liste stehen alle Termine. Wenn ein Termin nicht funktioniert, steht der Grund in der entsprechenden Zeile. Die Schaltfläche bietet dann nur diesen Termin erneut an.
- Wenn der Termin bereits mit einigen dieser Gäste in deinem Kalender steht, kannst du die übrigen hinzufügen lassen, damit niemand doppelt eingeladen wird.
- In [Sprechen](talk-live.md) nennt die Frage die Gäste, und du antwortest mit Ja. Bei mehr als fünf Gästen wird auf deine Antwort auf dem Bildschirm gewartet.
- Das funktioniert in deinem eigenen Kalender. In einem Kalender, den jemand mit dir geteilt hat, wird der Termin ohne Gäste angeboten, und darauf wirst du hingewiesen. Outlook-Kalender lassen sich nicht über The Machine ändern.

## Verbinden

Auf einer gehosteten Machine wird die Verbindung zusammen mit Gmail eingerichtet: Öffne auf deiner Einrichtungsseite **E-Mail und Kalender** und tippe auf **Google verbinden**.

Auf deinem eigenen Computer: Sobald die Machine [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer), öffne **Verbindungen**, dann **Kalender**, wähle Google Kalender aus und tippe auf **Mit Google anmelden**. Die Verbindung wird zusammen mit Gmail eingerichtet.

Mit deiner eigenen App: Führe `assistant connect calendar` aus oder öffne dort **Eigene App nutzen**. Du wirst gefragt, welcher Kalender gelesen werden soll.

## Verbindung entfernen

- Auf einer gehosteten Machine: Öffne den Eintrag unter **Verbindungen**, dann **Details** und **Trennen**. Gmail und Kalender werden für diese Adresse getrennt.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann den Kalender, **Details** und **Trennen**.

## Bei Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“, dann „Deine Verbindungen zu Apps und Diensten von Drittanbietern“ und entferne die App. Weitere Informationen findest du unter [Gmail](gmail.md).
