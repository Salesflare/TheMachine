---
title: Telegram
area: connections
summary: Erhalte deine Aufgaben in Telegram über einen eigenen Bot, mit denselben Schaltflächen wie im Dashboard. Du kannst dem Bot auch Fragen stellen. Das ist optional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## Was die Funktion macht

Erhalte deine Aufgaben in Telegram über einen eigenen Bot, während deiner [Arbeitszeiten](work-hours.md). Jede Aufgabe enthält die Schaltflächen aus dem Dashboard: **Ausführen**, **Zurückstellen**, **Änderungen anfragen**, **Als erledigt markieren**, **Nicht nötig** und **Senden** für eine vorbereitete Nachricht. Wenn The Machine stattdessen deine Telegram-Chats lesen soll, sieh dir [Telegram-Chats](telegram-chats.md) an.

Das ist optional: Die Handy-App sendet dieselben Aufgaben als Benachrichtigungen.

## Was gesendet werden kann

Nur Nachrichten von deinem eigenen Bot an dich. Für eine Nachricht an jemand anderen brauchst du weiterhin deine Freigabe bei der Aufgabe.

## Verbinden

Auf einer gehosteten Machine:

1. Schreib in Telegram @BotFather und sende /newbot. Kopiere das Token, das du erhältst.
2. Öffne auf deiner Einrichtungsseite unter **Jederzeit mehr hinzufügen** den Eintrag Telegram, füge das Token ein und tippe auf **Meinen Bot hinzufügen**.

Du kannst den Bot jederzeit hinzufügen.

Auf deinem eigenen Computer fragt dich das Installationsprogramm danach. Oder führe `assistant telegram on` mit deiner Telegram-Benutzer-ID aus.

## Gib deinen Aufgaben einen eigenen Bot

Sobald Telegram verbunden ist, kann The Machine einen Bot haben, den nur sie verwendet. Die Schaltflächen funktionieren dann immer, und du kannst auch mit einer Sprachnachricht auf **Änderungen anfragen** antworten.

1. Schreib in Telegram @BotFather und sende /newbot. Kopiere das Token, das du erhältst.
2. Tippe in den Einstellungen unter **Benachrichtigungen** neben Telegram auf **Einrichten**, füge das Token ein und tippe auf **Verbinden**.
3. Tippe auf **Öffne Telegram** und dann im neuen Bot auf **Starten**. Nur du kannst das tun: Der Bot antwortet sonst niemandem.

Von da an erhältst du dort neue Aufgaben, Erinnerungen und Fragen. Die neuesten Nachrichten im alten Bot enthalten statt ihrer Schaltflächen einen Link zum Dashboard. Du musst in @BotFather nichts weiter ändern.

## Frag den Bot alles

Schreib oder sag dem Bot, was du wissen möchtest: „Was habe ich Sam versprochen?“ Er durchsucht deine Nachrichten, Besprechungen, Kontakte und Aufgaben.

- Arbeit wird zu einer Aufgabe und beginnt sofort: „Schreib Sam, dass Freitag passt.“ Das Ergebnis kommt in Telegram an. Ohne dein OK wird nichts gesendet.
- Fotos und Dateien: Sende eine Datei zusammen mit deiner Frage oder leite eine Nachricht weiter und sag, was damit geschehen soll.
- Wenn deine Machine neu startet oder Telegram ausfällt, erhältst du die Antwort, sobald beide wieder verfügbar sind.
- Schreib einfach weiter, um fortzufahren. Der Bot merkt sich die letzten Nachrichten eine Woche lang. Sende /new, um neu anzufangen.

Mit **Trennen** an derselben Stelle wechselst du zurück zum alten Bot und entfernst das Token von deiner Machine.

## Entfernen

- Auf einer gehosteten Machine: Tippe auf deiner Einrichtungsseite auf **Telegram trennen**. Dein Bot und sein Token werden von deiner Machine entfernt.
- Auf deinem eigenen Computer: `assistant telegram off`. Füge `--remove-bot` hinzu, damit der Bot ebenfalls gelöscht wird.

## Bot in Telegram löschen

Schreib @BotFather, sende /deletebot und wähle deinen Bot aus.
