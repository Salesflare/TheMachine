---
title: Telegram
area: connections
summary: Lass dir deine Aufgaben in Telegram von einem eigenen Bot schicken. Dort stehen dir dieselben Buttons wie im Dashboard zur Verfügung und du kannst The Machine alles fragen. Optional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## Was die Integration macht

Lass dir deine Aufgaben in Telegram von einem eigenen Bot schicken, innerhalb deiner [Arbeitszeiten](work-hours.md). Zu jeder Aufgabe gehören dieselben Buttons wie im Dashboard: **Ausführen**, **Zurückstellen**, **Änderungen anfragen**, **Erledigt**, **Nicht nötig** und **Senden** für eine vorbereitete Nachricht. Wenn The Machine stattdessen deine Telegram-Chats lesen soll, findest du mehr dazu unter [Telegram-Chats](telegram-chats.md).

Die Integration ist optional: Die Handy-App schickt dir dieselben Aufgaben als Benachrichtigungen.

## Was sie senden kann

Der Bot sendet nur Nachrichten an dich. Für eine Nachricht an jemand anderen musst du die Aufgabe weiterhin freigeben.

## Telegram verbinden

Auf einer gehosteten Machine:

1. Schreib @BotFather in Telegram und sende /newbot. Kopiere den Token, den du erhältst.
2. Öffne auf deiner Einrichtungsseite unter **„Jederzeit weitere hinzufügen“** Telegram, füge den Token ein und drücke **„Meinen Bot hinzufügen“**.

Du kannst den Bot jederzeit hinzufügen.

Auf deinem eigenen Computer fragt dich der Installer danach. Oder führe `assistant telegram on` mit deiner Telegram-Nutzer-ID aus.

## Was sich in deinem OpenClaw ändert

Nur auf deinem eigenen Computer und nur, solange deine Aufgaben über den Bot von OpenClaw kommen. Der Installer richtet in OpenClaw einmalig zwei Dinge ein, sofern du dort noch nichts eingestellt hast, und weist dich darauf hin:

- Linkvorschauen deaktiviert (`channels.telegram.linkPreview`). Sonst öffnet Telegram automatisch den ersten Link einer Nachricht, bevor du darauf tippst.
- Ein Vermerk dazu, auf welche Nachricht geantwortet wurde (`logging.audit.messages`), wenn du [Machine-Status](gateway-log.md) verbunden hast. Er bleibt auf deinem Computer und enthält nicht den Nachrichtentext. So erfährst du von Nachrichten, auf die niemand geantwortet hat.

Du kannst die Einstellungen jederzeit rückgängig machen: The Machine setzt sie nicht erneut. Bei einem Bot, den nur The Machine nutzt (siehe unten), braucht sie diese Einstellungen nicht und richtet sie auch nicht ein.

## Richte einen eigenen Bot für deine Aufgaben ein

Sobald Telegram verbunden ist, kann The Machine einen eigenen Bot nutzen, den nur sie verwendet. Die Buttons funktionieren dann immer, und du kannst auf **Änderungen anfragen** auch mit einer Sprachnachricht antworten.

1. Schreib @BotFather in Telegram und sende /newbot. Kopiere den Token, den du erhältst.
2. Öffne in den Einstellungen **„Benachrichtigungen“**, drücke neben Telegram auf **„Einrichten“**, füge den Token ein und drücke **„Verbinden“**.
3. Drücke **Öffne Telegram** und tippe im neuen Bot auf Start. Das kannst nur du tun: Der Bot antwortet sonst niemandem.

Ab dann kommen neue Aufgaben, Erinnerungen und Fragen über diesen Bot. Die neuesten Nachrichten im alten Bot enthalten statt der Buttons einen Link zum Dashboard. Du musst sonst nichts in @BotFather ändern.

## Frag den Bot alles

Schreib oder sag dem Bot, was du wissen möchtest, zum Beispiel: „Was habe ich Sam versprochen?“ Er durchsucht deine Nachrichten, Meetings, Kontakte und Aufgaben.

- Aufgaben werden sofort angelegt und begonnen: „Schreib Sam, dass Freitag passt.“ Das Ergebnis erhältst du in Telegram. Ohne dein Okay wird nichts gesendet.
- Fotos und Dateien: Schick eine mit deiner Frage oder leite eine Nachricht weiter und sag, was damit geschehen soll.
- Wenn deine Machine neu startet oder Telegram nicht erreichbar ist, erhältst du die Antwort, sobald beide wieder erreichbar sind.
- Schreib einfach weiter, um das Gespräch fortzusetzen. Der Bot merkt sich die letzten Nachrichten eine Woche lang. Sende /new, um neu anzufangen.

Was du fragen kannst, mit Beispielen: [The Machine in Slack und Telegram fragen](ask-in-chat.md).

Mit **Trennen** an derselben Stelle wechselst du zurück zum alten Bot und entfernst den Token von deiner Machine.

## Telegram entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite **„Telegram trennen“**. Dein Bot und sein Token werden von deiner Machine entfernt.
- Auf deinem eigenen Computer: `assistant telegram off`. Füge `--remove-bot` hinzu, wenn du den Bot ebenfalls löschen möchtest.

## Bot in Telegram löschen

Schreib @BotFather, sende /deletebot und wähle deinen Bot aus.
