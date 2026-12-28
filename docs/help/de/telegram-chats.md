---
title: Telegram-Chats
area: connections
summary: Deine Telegram-Chats und kleinen Gruppen, gelesen über ein Gerät deines eigenen Kontos. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## Was gelesen wird

Deine Machine liest deine privaten Chats und Gruppen mit bis zu 50 Personen. Dabei ist sie wie Telegram Desktop als Gerät bei deinem eigenen Telegram-Konto angemeldet. Beim Verbinden liest sie die letzten 7 Tage und danach neue Nachrichten, auch solche, die eingegangen sind, während deine Machine ausgeschaltet war. Eine neue Nachricht erreicht deine Machine innerhalb von etwa 15 Sekunden.

Im [Posteingang](inbox.md) bedeutet ein Häkchen, dass Telegram die Nachricht zugestellt hat. Zwei Häkchen bedeuten, dass jemand sie gelesen hat. In einer Gruppe kann das jedes andere Mitglied sein. Telegram zeigt keine separate Zustellbestätigung an.

The Machine liest niemals Kanäle, Bots, Gespeicherte Nachrichten oder Telegram-Systemnachrichten. Stummgeschaltete und archivierte Chats werden ebenfalls übersprungen.

Dein Gelesen- und Online-Status bleibt unverändert: Nichts wird als gelesen markiert, und auf deinem Handy werden neue Nachrichten weiterhin als neu angezeigt.

Das ist unabhängig von [Telegram](telegram.md), wo dein eigener Bot dir deine Aufgaben sendet.

## Was gesendet werden kann

Eine Textnachricht in einen bestehenden Chat, aber erst, nachdem du sie bei der Aufgabe freigegeben hast. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Telegram schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Telegram um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird niemals begonnen.

Fahre mit der Maus über eine Nachricht oder halte sie gedrückt, um über dein verknüpftes Telegram-Konto darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen. Im Chat kann festgelegt sein, welche Emojis erlaubt sind.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Telegram-Chats aus.
2. Wähle **QR-Code mit Telegram auf einem anderen Gerät scannen**.
3. Öffne auf deinem Handy Telegram und gehe zu Einstellungen, Geräte, **Desktop-Gerät verknüpfen**. Scanne dann den Code.
4. Wenn dein Konto ein Cloud-Passwort hat, gib es ein, wenn du dazu aufgefordert wirst. Es wird an Telegram gesendet und niemals gespeichert.

Auf einem Handy steht **Code für deine Telefonnummer anfordern** im Formular an erster Stelle, da du einen QR-Code nicht auf demselben Bildschirm scannen kannst. Dort steht, wohin Telegram den Code gesendet hat: an deine Telegram-App auf einem anderen Gerät, per SMS oder an deine Login-E-Mail-Adresse. Kein Code? Tippe auf **Code erneut senden**.

Auf deinem eigenen Computer brauchst du außerdem eine eigene Telegram-App-ID. Erstelle eine unter [my.telegram.org](https://my.telegram.org) im Bereich API development tools und trage die App-ID (api_id) und den App-Hash (api_hash) in das Formular ein.

Oder führe `assistant connect telegram` in einem Terminal aus und scanne den dort angezeigten Code.

## Wenn die Verbindung abbricht

- **Von Telegram abgemeldet**: Telegram hat die Anmeldung dieses Geräts beendet oder du hast es auf deinem Handy abgemeldet. Tippe unter **Verbindungen** auf **Neu verbinden**.
- **Telegram akzeptiert die App-ID nicht mehr**: Telegram akzeptiert die von dieser Machine verwendete App-ID nicht mehr. Es werden keine Daten gelesen oder gesendet, bis du auf **Neu verbinden** tippst und eine eigene App-ID hinzufügst.

Telegram kann Anmeldungen von Apps wie The Machine einschränken oder beenden.

## Profilbilder

The Machine fragt Telegram nach den Profilbildern von Personen in deinem Graph, die noch keines haben. Das betrifft höchstens 50 Personen pro Tag und erfolgt über dieselbe Anmeldung, über die The Machine deine Chats liest, und nur bei Personen in Chats, die sie liest. Es wird nichts an diese Personen gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Profilbild.

## Entfernen

Öffne **Verbindungen**, dann Telegram-Chats und **Details**, und tippe auf **Trennen**. Deine Machine meldet sich bei Telegram ab und löscht die gespeicherten Telegram-Daten.

Oder beende die Sitzung auf deinem Handy: Öffne in Telegram Einstellungen und Geräte, tippe auf The Machine und beende die Sitzung.
