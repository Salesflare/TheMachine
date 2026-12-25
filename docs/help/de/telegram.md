---
title: Telegram
area: connections
summary: Lass dir deine Aufgaben in Telegram von einem eigenen Bot schicken. Dort kannst du dieselben Schaltflächen wie im Dashboard nutzen und The Machine alles fragen. Optional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## Was die Funktion macht

Lass dir deine Aufgaben innerhalb deiner [Arbeitszeiten](work-hours.md) in Telegram von einem eigenen Bot schicken. Zu jeder Aufgabe gehören dieselben Schaltflächen wie im Dashboard: **Ausführen**, **Zurückstellen**, **Änderungen anfragen**, **Als erledigt markieren**, **Nicht nötig** und **Senden** für eine vorbereitete Nachricht. Wenn The Machine stattdessen deine Telegram-Chats lesen soll, lies den Artikel [Telegram-Chats](telegram-chats.md).

Die Funktion ist optional: Die Handy-App schickt dir dieselben Aufgaben als Benachrichtigungen.

## Was gesendet werden kann

Nur Nachrichten an dich, von deinem eigenen Bot. Eine Nachricht an eine andere Person muss weiterhin von dir in der Aufgabe freigegeben werden.

## Verbinden

Auf einer gehosteten Machine:

1. Schreib in Telegram an @BotFather und sende /newbot. Kopiere den Token, den du erhältst.
2. Öffne auf deiner Einrichtungsseite unter **Jederzeit mehr hinzufügen** den Bereich Telegram. Füge den Token ein und tippe auf „**Meinen Bot hinzufügen**“.

Du kannst den Bot jederzeit hinzufügen.

Auf deinem eigenen Computer fragt dich das Installationsprogramm danach. Du kannst auch `assistant telegram on` mit deiner Telegram-Benutzer-ID ausführen.

## Richte einen eigenen Bot für deine Aufgaben ein

Sobald Telegram eingerichtet ist, kann The Machine einen Bot haben, den nur sie verwendet. Die Schaltflächen funktionieren dann immer, und du kannst auf **Änderungen anfragen** auch mit einer Sprachnachricht antworten.

1. Schreib in Telegram an @BotFather und sende /newbot. Kopiere den Token, den du erhältst.
2. Tippe in den Einstellungen unter **Benachrichtigungen** neben Telegram auf „**Einrichten**“, füge den Token ein und tippe auf „**Verbinden**“.
3. Tippe auf „**Öffne Telegram**“ und dann im neuen Bot auf „Starten“. Das kannst nur du tun: Der Bot antwortet niemand anderem.

Von da an erhältst du dort neue Aufgaben, Erinnerungen und Fragen. Die neuesten Nachrichten im alten Bot enthalten statt der Schaltflächen einen Link zum Dashboard. Du musst sonst nichts bei @BotFather ändern.

## Frag den Bot alles

Schreib oder sag dem Bot, was du wissen möchtest: „Was habe ich Sam versprochen?“ Er durchsucht deine Nachrichten, Besprechungen, Kontakte und Aufgaben.

- Arbeit wird sofort zu einer Aufgabe: „Schreib Sam, dass Freitag passt.“ Das Ergebnis erhältst du in Telegram. Ohne dein OK wird nichts gesendet.
- Fotos und Dateien: Schick eine Datei mit deiner Frage oder leite eine Nachricht weiter und sag, was damit geschehen soll.
- Schreib einfach weiter, um das Gespräch fortzusetzen. Der Bot merkt sich die letzten Nachrichten eine Woche lang. Sende /new, um von vorn anzufangen.

Mit „**Trennen**“ an derselben Stelle wechselst du zurück zum alten Bot und entfernst den Token von deiner Machine.

## Entfernen

- Auf einer gehosteten Machine: Tippe auf deiner Einrichtungsseite auf „**Trennen**“. Dein Bot und sein Token werden von deiner Machine entfernt.
- Auf deinem eigenen Computer: `assistant telegram off`. Füge `--remove-bot` hinzu, damit der Bot ebenfalls vergessen wird.

## Bot in Telegram löschen

Schreib an @BotFather, sende /deletebot und wähle deinen Bot aus.
