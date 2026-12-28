---
title: Google Kalender
area: connections
summary: Deine Termine, damit du vorbereitet in Besprechungen gehst und danach nachfasst. Es ändert sich nichts, solange du nicht tippst.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 74b3287cf49fcc96
---
## Was gelesen wird

Deine Termine von 7 Tagen zurück bis 30 Tage voraus, einschließlich wiederkehrender Termine. Sie erscheinen im Tab [Kalender](calendar.md) und helfen bei Aufgaben zu Besprechungen. Dateien, die an einer Einladung hängen, werden nur mit Titel und Link gespeichert.

## Was möglich ist

Von selbst passiert nichts. The Machine beantwortet niemals Einladungen und lädt Personen nur ein, wenn du sie mit Namen und Adresse bestätigst.

Wenn die Anmeldung Schreibzugriff auf Kalender hat, kannst du Termine ohne Gäste in deinem eigenen oder einem geteilten Kalender hinzufügen, ändern oder löschen, sofern du ihn bearbeiten darfst. Jede Änderung bestätigst du durch Tippen: im [Kalender](calendar.md) oder bei einer Aufgabe, die diese Option anbietet. Eine Anmeldung über **Google verbinden** liest nur Daten.

Auf deinem eigenen Computer kann eine Aufgabe auch eine Änderung in einem anderen Kalender deines Google-Kontos vorschlagen, der nicht unter **Verbindungen** aufgeführt ist. Sie nennt den Kalender und das Konto. Es ändert sich nichts, bis du tippst. Wenn du die Änderung selbst anforderst, kann deine Machine sie auch direkt vornehmen.

In deinem eigenen Kalender kannst du über das Formular im [Kalender](calendar.md) auch Personen einladen. Der Button zeigt an, wie viele Personen eine Einladung erhalten. Google verschickt die Einladungen, sobald du tippst.

### Personen über eine Aufgabe einladen

Bitte in einer Aufgabe darum, zum Beispiel: „Trag das für Donnerstag um 15 Uhr ein und lade Sam ein.“ Die Aufgabe zeigt alle Gäste mit Namen und Adresse. Der Button zeigt die Anzahl an: **Hinzufügen und 2 einladen**. Google schickt ihnen die Einladung per E-Mail, sobald du sie bestätigst, nicht vorher. Wenn sich Gäste, Uhrzeit oder Titel des Termins inzwischen geändert haben, wird nichts verschickt. Die Aufgabe weist dich darauf hin, und du musst es erneut anfordern.

- Du kannst auch Gäste zu einem Termin hinzufügen, den du organisierst, oder sie daraus entfernen. Hat ein Termin bereits Gäste, ändert eine Aufgabe sonst nichts daran.
- Gäste können Personen aus den Nachrichten der Aufgabe sein oder Personen, die du nennst oder deren Adresse du eingibst. Wenn jemand zwei Adressen hat oder zwei Personen denselben Namen haben, wirst du gefragt, welche gemeint ist.
- Mehrere Termine auf einmal, bis zu 12, erscheinen in einer Liste mit einem Button, zum Beispiel **9 Termine hinzufügen und 2 Personen einladen**. Die Liste nennt alle Termine. Wenn etwas nicht möglich ist, steht der Grund in der entsprechenden Zeile. Der Button bietet dann nur diesen Termin erneut an.
- Wenn der Termin bereits mit einigen dieser Gäste in deinem Kalender steht, kannst du die anderen hinzufügen lassen, damit niemand doppelt eingeladen wird.
- In [Talk](talk-live.md) nennt die Frage die Gäste, und du antwortest mit Ja. Bei mehr als fünf Gästen bleibt die Frage auf dem Bildschirm.
- Das funktioniert in deinem eigenen Kalender, wenn die Anmeldung Schreibzugriff hat. Bei einem Kalender, den jemand mit dir geteilt hat, wird der Termin ohne Gäste angeboten, und du wirst darauf hingewiesen. Outlook-Kalender lassen sich nicht über The Machine ändern.

## Verbinden

Auf einer gehosteten Machine wird die Verbindung zusammen mit Gmail eingerichtet: Drück auf deiner Einrichtungsseite unter **E-Mail und Kalender** auf **Google verbinden**.

Auf deinem eigenen Computer: Sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer), öffne **Verbindungen**, dann **Kalender**, wähle Google Kalender und drück auf **Bei Google anmelden**. Die Verbindung wird zusammen mit Gmail eingerichtet.

Mit deiner eigenen App: Führe `assistant connect calendar` aus oder öffne dort **Eigene App nutzen**. Du wirst gefragt, welchen Kalender du lesen möchtest.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drück auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Kalender für diese Adresse entfernt.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann den Kalender und **Details**, anschließend **Trennen**.

## Bei Google deinstallieren

Öffne in deinem Google-Konto den Bereich „Sicherheit“ und dann „Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort die App. Weitere Informationen findest du unter [Gmail](gmail.md).
