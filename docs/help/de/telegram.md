---
title: Telegram
area: connections
summary: Erhalte deine Aufgaben über Telegram, mit denselben Buttons wie im Dashboard, und frag The Machine dort alles. Optional.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## Was die Integration macht

Erhalte deine Aufgaben innerhalb deiner [Arbeitszeiten](work-hours.md) über Telegram. Zu jeder Aufgabe gehören dieselben Buttons wie im Dashboard: **Ausführen**, **Zurückstellen**, **Änderungen anfragen**, **Erledigt**, **Nicht nötig** und **Senden** für eine vorbereitete Nachricht. Wenn The Machine stattdessen deine Telegram-Chats lesen soll, sieh dir [Telegram-Chats](telegram-chats.md) an.

Die Integration ist optional: Die Handy-App schickt dir dieselben Aufgaben als Benachrichtigungen.

## Was sie senden kann

Nur Nachrichten an dich. Nachrichten an andere Personen müssen weiterhin von dir in der Aufgabe bestätigt werden.

## Telegram verbinden

Du musst nichts erstellen oder kopieren: The Machine hat einen Bot für alle.

1. Drücke unter **Einstellungen** bei **Benachrichtigungen** neben Telegram auf **Verbinden**. Telegram öffnet den Bot von The Machine.
2. Drücke dort innerhalb von 10 Minuten auf **Starten**.
3. Überprüfe den Namen in den Einstellungen. Wenn es nicht deiner ist, drücke **Rückgängig**.

Auf einer gehosteten Machine findest du **Verbinden** auch auf deiner Einrichtungsseite. Auf deinem eigenen Computer musst du zuerst [deine Machine mit einem Konto koppeln](friends.md#a-machine-on-your-own-computer). Fehlt dort **Verbinden**? Deine Machine muss vielleicht noch aktualisiert werden. Ein eigener Bot funktioniert in beiden Fällen.

Du kannst ein Telegram-Konto mit einer Machine verbinden. Wenn du es mit einer anderen Machine verbindest, sendet die vorherige Machine dort nichts mehr.

Der Bot von The Machine leitet deine Nachrichten über unsere Server weiter. Was du sendest, wird für deine Machine verschlüsselt und gelöscht, sobald deine Machine die Nachricht erhalten hat, spätestens nach 24 Stunden. Was deine Machine dir sendet, wird weitergeleitet und nicht gespeichert. Wenn deine Machine ausgeschaltet ist, informiert dich der Bot, dass deine Nachricht wartet. Mit einem eigenen Bot gehen Nachrichten direkt von deiner Machine an Telegram. Telegram kann Nachrichten lesen, die an Bots gesendet oder von ihnen empfangen werden.

## Zu einem eigenen Bot wechseln

Ein Bot, den du selbst eingerichtet hast, funktioniert weiterhin. Es ändert sich nichts, bis du dich dafür entscheidest. Zum Wechseln drücke neben Telegram unter **Einstellungen** bei **Benachrichtigungen** auf **Bot von The Machine verwenden** und dann auf **Starten**. Wenn dort **Verbinden** angezeigt wird, drücke darauf.

Neue Aufgaben kommen dann über den Bot von The Machine. Die neuesten Nachrichten im alten Bot enthalten statt der Buttons einen Link zum Dashboard. Mit **Rückgängig** wechselst du innerhalb der ersten 10 Minuten zurück zum alten Bot. Danach schaltet **Trennen** den Bot von The Machine aus. Füge deinen eigenen Bot mit seinem Token wieder hinzu.

## Stattdessen einen eigenen Bot verwenden

Auf einer gehosteten Machine:

1. Schreib @BotFather in Telegram und sende /newbot. Kopiere den Token, den du erhältst.
2. Öffne auf deiner Einrichtungsseite unter **Jederzeit weitere hinzufügen** Telegram und wähle **Eigenen Bot verwenden**. Füge den Token ein und drücke auf **Meinen Bot hinzufügen**.

Du kannst den Bot jederzeit hinzufügen.

Auf deinem eigenen Computer fragt dich der Installer danach. Oder führe `assistant telegram on` mit deiner Telegram-Nutzer-ID aus.

## Was sich in deinem OpenClaw ändert

Nur auf deinem eigenen Computer und nur, solange deine Aufgaben über den Bot von OpenClaw kommen. Der Installer richtet in OpenClaw einmalig zwei Dinge ein, sofern du dort noch nichts eingestellt hast, und weist dich darauf hin:

- Linkvorschauen deaktiviert (`channels.telegram.linkPreview`). Sonst öffnet Telegram automatisch den ersten Link einer Nachricht, bevor du darauf tippst.
- Ein Vermerk dazu, auf welche Nachricht geantwortet wurde (`logging.audit.messages`), wenn du [Machine-Status](gateway-log.md) verbunden hast. Er bleibt auf deinem Computer und enthält nicht den Nachrichtentext. So erfährst du von Nachrichten, auf die niemand geantwortet hat.

Du kannst die Einstellungen jederzeit rückgängig machen: The Machine setzt sie nicht erneut. Bei einem Bot, den nur The Machine nutzt (siehe unten), braucht sie diese Einstellungen nicht und richtet sie auch nicht ein.

## Richte einen eigenen Bot für deine Aufgaben ein

Sobald Telegram über den Bot von OpenClaw eingerichtet ist, kann The Machine einen Bot bekommen, den nur sie verwendet. Die Buttons funktionieren dann immer. Außerdem kannst du auf **Änderungen anfragen** auch mit einer Sprachnachricht antworten.

1. Schreib @BotFather in Telegram und sende /newbot. Kopiere den Token, den du erhältst.
2. Drücke in den **Einstellungen** unter **Benachrichtigungen** neben Telegram auf **Einrichten** oder **Eigenen Bot verwenden**, füge den Token ein und drücke **Verbinden**.
3. Drücke auf **Öffne Telegram** und dann im neuen Bot auf **Starten**. Nur du kannst das tun: Dein Bot antwortet niemand anderem.

Ab dann kommen neue Aufgaben, Erinnerungen und Fragen über diesen Bot. Die neuesten Nachrichten im alten Bot enthalten statt der Buttons einen Link zum Dashboard. Du musst sonst nichts in @BotFather ändern.

## Frag den Bot alles

Schreib oder sag im Bot von The Machine oder in deinem eigenen Bot, was du wissen möchtest: „Was habe ich Sam versprochen?“ The Machine durchsucht deine Nachrichten, Meetings, Personen und Aufgaben.

- Aufgaben werden sofort angelegt und begonnen: „Schreib Sam, dass Freitag passt.“ Das Ergebnis erhältst du in Telegram. Ohne dein Okay wird nichts gesendet.
- Fotos und Dateien: Schick eine mit deiner Frage oder leite eine Nachricht weiter und sag, was damit geschehen soll.
- Sticker: Schick ein Herz als Sticker oder einfach als Emoji und du bekommst einen Sticker aus ihrem eigenen Roboter-Stickerpaket zurück. Oder bitte darum: „Schick mir einen Party-Sticker.“ Einen Sticker, für den sie keine passende Entsprechung findet, oder einen, den du ihr schickst, während sie auf eine Antwort wartet, leitet sie in den Chat weiter. Ein von dir eingegebenes 👍 kann dort als Ja gelten, ein Sticker dagegen nie.
- Reaktionen werden gerade getestet und sind für einige verfügbar: Reagiere auf eine Antwort, wird die Reaktion auch in der App angezeigt. Bei einer Frage gilt deine Reaktion als Antwort. Was du in der App hinzufügst, wird nicht in Telegram angezeigt. Sieh dir [Mit einem Emoji reagieren](main-chat.md#react-with-an-emoji) an.
- Wenn deine Machine neu startet oder Telegram nicht verfügbar ist, erhältst du die Antwort, sobald beides wieder funktioniert. Falls die Antwort auf dem Weg zu dir abgeschnitten wurde, sagt deine Machine dir, dass sie dich möglicherweise nicht erreicht hat.
- Schreib einfach weiter, um fortzufahren. Es ist dieselbe Unterhaltung wie der [Chat](main-chat.md) in der App und bleibt dort, bis du sie löschst. Sende /new, um neu anzufangen.

Was du fragen kannst, mit Beispielen: [The Machine in Slack und Telegram fragen](ask-in-chat.md).

Mit **Trennen** an derselben Stelle wechselst du zurück zum alten Bot und entfernst den Token von deiner Machine.

## Telegram entfernen

- Bot von The Machine: Drücke in den **Einstellungen** unter **Benachrichtigungen** neben Telegram auf **Trennen** oder sende dem Bot /disconnect.
- Dein eigener Bot auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite auf **Telegram trennen**. Dein Bot und sein Token werden von deiner Machine entfernt.
- Dein eigener Bot auf deinem eigenen Computer: `assistant telegram off`. Füge `--remove-bot` hinzu, damit der Bot ebenfalls gelöscht wird.

## Eigenen Bot in Telegram löschen

Schreib @BotFather, sende /deletebot und wähle deinen Bot aus.
