---
title: Google Kalender
area: connections
summary: Deine Termine, damit du vorbereitet bist und nachfassen kannst. Es ändert sich nichts, solange du nicht tippst.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## Was gelesen wird

Deine Termine der letzten 7 Tage und der kommenden 30 Tage, einschließlich wiederkehrender Termine. Sie werden im Tab [Kalender](calendar.md) angezeigt und helfen dabei, Aufgaben zu Besprechungen zu erstellen. Dateien, die an einer Einladung hängen, werden nur mit Titel und Link gespeichert.

## Was möglich ist

Nichts von selbst. Die KI-Assistentin beantwortet niemals Einladungen und lädt nur Personen ein, die du selbst angibst.

Wenn die Anmeldung Schreibzugriff auf Kalender erlaubt, kannst du Termine ohne Gäste in deinem eigenen oder einem geteilten Kalender hinzufügen, ändern oder löschen, sofern du ihn bearbeiten darfst. Jede Änderung musst du bestätigen: im [Kalender](calendar.md) oder bei einer Aufgabe, die diese Option anbietet. Bei einer Anmeldung über **Google verbinden** wird nur gelesen.

Auf deinem eigenen Computer kann eine Aufgabe auch eine Änderung in einem anderen Kalender deines Google-Kontos anbieten, der nicht unter **Verbindungen** aufgeführt ist. Dabei werden Kalender und Konto genannt. Es ändert sich nichts, solange du nicht tippst. Wenn du die Änderung selbst anforderst, kann deine Machine sie auch direkt vornehmen.

In deinem eigenen Kalender kannst du außerdem über das Formular im [Kalender](calendar.md) Personen einladen. Auf der Schaltfläche steht, wie viele Personen eingeladen werden. Google verschickt die Einladungen, sobald du tippst. Eine Aufgabe lädt niemals jemanden ein.

## Verbinden

Bei einer gehosteten Machine wird der Kalender zusammen mit Gmail verbunden: Öffne deine Einrichtungsseite, gehe zu **Mail und Kalender** und tippe auf **Google verbinden**.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **Kalender**, wähle Google Kalender aus und tippe auf **Mit Google anmelden**. Der Kalender wird zusammen mit Gmail verbunden.

Mit deiner eigenen App: Führe `assistant connect calendar` aus oder öffne dort **Eigene App nutzen**. Du wirst gefragt, welcher Kalender gelesen werden soll.

## Verbindung trennen

- Bei einer gehosteten Machine: Tippe auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Kalender für diese Adresse entfernt.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann den Kalender und tippe auf **Details** und anschließend auf **Trennen**.

## Bei Google entfernen

Öffne in deinem Google-Konto den Bereich „Sicherheit“ und dann „Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort die App. Siehe [Gmail](gmail.md).
