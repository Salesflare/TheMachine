---
title: Telegram-Chats
area: connections
summary: Deine Telegram-Chats und kleinen Gruppen, gelesen über ein Gerät deines eigenen Kontos. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 2ef46f47031fad61
---
## Was gelesen wird

Deine privaten Chats und Gruppen mit bis zu 50 Personen, über ein angemeldetes Gerät deines eigenen Telegram-Kontos, wie bei Telegram Desktop. Beim Verbinden werden die letzten 7 Tage eingelesen, danach neue Nachrichten. Eine neue Nachricht erreicht deine Machine innerhalb von etwa 15 Sekunden.

Kanäle, Bots, „Gespeicherte Nachrichten“ und Telegrams eigene Servicenachrichten werden nie gelesen. Stummgeschaltete und archivierte Chats werden ebenfalls übersprungen.

Dein Gelesen- und Online-Status bleibt unberührt: Nichts wird als gelesen markiert, und dein Handy zeigt neue Nachrichten weiterhin als neu an.

Das ist unabhängig von [Telegram](telegram.md), wo dein eigener Bot dir deine Aufgaben schickt.

## Was gesendet werden kann

Eine Nachricht in einen bereits bestehenden Chat, und erst nachdem du sie bei der Aufgabe freigegeben hast. Nachrichten werden einzeln mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der betreffenden Person über Telegram sprichst, sag das im Chat der Aufgabe. Die Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf für dich auf Telegram um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Telegram-Chats aus.
2. Wähle **Mit Telegram auf einem anderen Gerät einen QR-Code scannen**.
3. Öffne auf deinem Handy in Telegram „Einstellungen“ und „Geräte“, tippe auf **Desktop-Gerät verknüpfen** und scanne den Code.
4. Wenn dein Konto ein Cloud-Passwort hat, gib es ein, wenn du dazu aufgefordert wirst. Es wird an Telegram übermittelt und nie gespeichert.

Auf einem Handy wird im Formular zuerst **Code für deine Telefonnummer anfordern** angezeigt, da sich ein QR-Code nicht vom selben Bildschirm aus scannen lässt. Dort steht, wohin Telegram den Code geschickt hat: an deine Telegram-App auf einem anderen Gerät, per SMS oder an deine Login-E-Mail-Adresse. Kein Code? Tippe auf **Code erneut senden**.

Auf deinem eigenen Computer brauchst du außerdem eine eigene Telegram-App-ID. Erstelle sie unter [my.telegram.org](https://my.telegram.org) in den API-Entwicklertools und trage api_id und api_hash in das Formular ein.

Oder führe `assistant connect telegram` in einem Terminal aus und scanne den dort angezeigten Code.

## Wenn die Verbindung abbricht

- **Von Telegram abgemeldet**: Telegram hat die Anmeldung dieses Geräts beendet, oder du hast es auf deinem Handy abgemeldet. Tippe unter **Verbindungen** auf **Neu verbinden**.
- **Telegram akzeptiert die App-ID nicht mehr**: Telegram akzeptiert die von dieser Machine verwendete App-ID nicht mehr. Bis du auf **Neu verbinden** tippst und eine eigene App-ID hinzufügst, wird nichts gelesen oder gesendet.

Telegram kann Anmeldungen von Apps wie The Machine einschränken oder beenden.

## Profilbilder

The Machine fragt Telegram nach den Profilbildern von Personen in deinem Graph, für die noch keines vorhanden ist. Das geschieht höchstens 50-mal pro Tag, über dieselbe Anmeldung, über die deine Chats gelesen werden, und nur für Personen in Chats, die gelesen werden. An diese Personen wird nichts gesendet. Wer sein Profilbild vor dir verbirgt, hat weiterhin keines.

## Verbindung trennen

Öffne **Verbindungen**, dann Telegram-Chats und **Details**, und tippe auf **Trennen**. Deine Machine meldet sich bei Telegram ab und löscht die für Telegram gespeicherten Daten.

Oder beende die Sitzung auf deinem Handy: Öffne in Telegram „Einstellungen“ und „Geräte“, tippe auf The Machine und beende die Sitzung.
