---
title: Google Calendar
area: connections
summary: Deine Termine, damit du vorbereitet in Besprechungen gehst und anschließend nachfassen kannst. Ohne dein Antippen ändert sich nichts.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## Was gelesen wird

Deine Termine der letzten 7 Tage und der kommenden 30 Tage, wobei wiederkehrende Termine einzeln aufgeführt werden. Sie erscheinen im Tab [Kalender](calendar.md) und helfen bei Aufgaben rund um Besprechungen. An Termine angehängte Dateien werden nur mit Titel und Link gespeichert.

## Was möglich ist

Nichts von allein. Die KI-Assistentin beantwortet niemals Einladungen und lädt nur Personen ein, die du selbst angibst.

Wenn die Anmeldung Änderungen an Kalendern erlaubt, kannst du Termine ohne Gäste in deinem eigenen Kalender oder in einem freigegebenen Kalender hinzufügen, ändern oder löschen, den du bearbeiten darfst. Jede Änderung erfolgt erst, wenn du darauf tippst: im [Kalender](calendar.md) oder bei einer Aufgabe, die diese Möglichkeit bietet. Bei einer Anmeldung über **Google verbinden** werden Kalender nur gelesen.

In deinem eigenen Kalender kannst du über das Formular im [Kalender](calendar.md) auch Personen einladen. Auf der Schaltfläche steht, wie viele Personen eine Einladung erhalten. Google versendet die Einladungen, sobald du darauf tippst. Eine Aufgabe lädt niemals jemanden ein.

## Verbinden

Bei einer gehosteten Machine wird der Kalender zusammen mit Gmail verbunden: Öffne auf deiner Setup-Seite **Mail und Kalender** und tippe auf **Google verbinden**.

Auf deinem eigenen Computer, sobald deine Machine [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **Kalender**, wähle Google Calendar aus und tippe auf **Mit Google anmelden**. Der Kalender wird zusammen mit Gmail verbunden.

Mit deiner eigenen App: Führe `assistant connect calendar` aus oder öffne dort **Eigene App nutzen**. Du wirst gefragt, welchen Kalender du lesen möchtest.

## Entfernen

- Bei einer gehosteten Machine: Tippe auf deiner Setup-Seite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Calendar für diese Adresse entfernt.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann den Kalender und **Details**, und tippe auf **Trennen**.

## Bei Google entfernen

Öffne in deinem Google-Konto den Bereich „Sicherheit“ und dann „Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort die App. Weitere Informationen findest du unter [Gmail](gmail.md).
