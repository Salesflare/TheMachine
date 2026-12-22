---
title: Telegram-Chats
area: connections
summary: Deine Telegram-Chats und kleinen Gruppen, gelesen als angemeldetes Gerät in deinem eigenen Konto. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## Was gelesen wird

Deine privaten Chats und Gruppen mit bis zu 50 Personen, als angemeldetes Gerät in deinem eigenen Telegram-Konto, wie Telegram Desktop. Beim Verbinden werden die letzten 7 Tage eingelesen, danach alle neuen Nachrichten. Eine neue Nachricht erreicht deine Machine innerhalb von etwa 15 Sekunden.

Im [Posteingang](inbox.md) bedeutet ein Häkchen, dass Telegram die Nachricht erhalten hat. Zwei Häkchen bedeuten, dass jemand sie gelesen hat. In einer Gruppe kann das jedes andere Mitglied sein. Telegram zeigt keine separate Zustellbestätigung an.

Kanäle, Bots, Saved Messages und Telegrams eigene Servicenachrichten werden nie gelesen. Stummgeschaltete und archivierte Chats werden ebenfalls übersprungen.

Dein Gelesen- und Online-Status bleibt unverändert: Nichts wird als gelesen markiert, und auf deinem Handy erscheinen neue Nachrichten weiterhin als neu.

Das ist unabhängig von [Telegram](telegram.md), wo dein eigener Bot dir deine Aufgaben schickt.

## Was gesendet werden kann

Eine Nachricht in einen bestehenden Chat, aber erst, nachdem du sie in der Aufgabe freigegeben hast. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über Telegram sprichst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Telegram um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie gestartet.

Zeige mit der Maus auf eine Nachricht oder halte sie gedrückt, um von deinem verknüpften Telegram-Konto aus darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um es zu entfernen, oder ein anderes, um es zu ersetzen. Der Chat kann festlegen, welche Emojis erlaubt sind.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Telegram-Chats aus.
2. Wähle **QR-Code mit Telegram auf einem anderen Gerät scannen**.
3. Öffne auf deinem Handy in Telegram „Einstellungen“, „Geräte“ und „Desktop-Gerät verbinden“. Scanne dann den Code.
4. Wenn dein Konto ein Cloud-Passwort hat, gib es ein, wenn du dazu aufgefordert wirst. Es wird an Telegram gesendet und nie gespeichert.

Auf einem Handy wird zuerst **Code für deine Telefonnummer anfordern** angezeigt, weil sich ein QR-Code nicht auf demselben Bildschirm scannen lässt. Es wird angezeigt, wohin Telegram den Code gesendet hat: an deine Telegram-App auf einem anderen Gerät, per SMS oder an deine Anmelde-E-Mail-Adresse. Kein Code? Wähle **Code erneut senden**.

Auf deinem eigenen Computer brauchst du außerdem eine eigene Telegram-App-ID. Erstelle sie unter [my.telegram.org](https://my.telegram.org) im Bereich API development tools und trage App ID (api_id) und App hash (api_hash) in das Formular ein.

Oder führe `assistant connect telegram` in einem Terminal aus und scanne den dort angezeigten Code.

## Wenn die Verbindung abbricht

- **Von Telegram abgemeldet**: Telegram hat die Anmeldung dieses Geräts beendet oder du hast es auf deinem Handy abgemeldet. Wähle unter **Verbindungen** **Neu verbinden**.
- **Telegram akzeptiert die App-ID nicht mehr**: Telegram akzeptiert die von dieser Machine verwendete App-ID nicht mehr. Bis du **Neu verbinden** wählst und eine eigene App-ID hinzufügst, werden keine Nachrichten gelesen oder gesendet.

Telegram kann Anmeldungen von Apps wie The Machine einschränken oder beenden.

## Bilder

The Machine fragt Telegram nach Profilbildern von Personen in deinem Graph, die noch keines haben. Das geschieht höchstens 50-mal am Tag, über dieselbe Anmeldung, die deine Chats liest, und nur für Personen in Chats, die gelesen werden. An diese Personen wird nichts gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Bild.

## Verbindung entfernen

Öffne **Verbindungen**, dann Telegram-Chats und **Details**, und wähle **Trennen**. Deine Machine meldet sich bei Telegram ab und löscht alle gespeicherten Telegram-Daten.

Oder beende die Sitzung auf deinem Handy: Öffne in Telegram „Einstellungen“, dann „Geräte“, tippe auf The Machine und beende die Sitzung.
