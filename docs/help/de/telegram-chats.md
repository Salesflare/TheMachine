---
title: Telegram-Chats
area: connections
summary: Deine Telegram-Chats und kleinen Gruppen, gelesen über ein Gerät deines eigenen Kontos. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## Was gelesen wird

Deine privaten Chats und Gruppen mit bis zu 50 Personen, über ein angemeldetes Gerät deines eigenen Telegram-Kontos, wie bei Telegram Desktop. Beim Verbinden werden die letzten 7 Tage eingelesen, danach neue Nachrichten. Eine neue Nachricht erreicht deine Machine in etwa 15 Sekunden.

Im [Posteingang](inbox.md) bedeutet ein Häkchen, dass Telegram die Nachricht erhalten hat. Zwei bedeuten, dass jemand sie gelesen hat. In einer Gruppe kann das jedes andere Mitglied sein. Telegram zeigt keine separate Zustellbestätigung an.

Kanäle, Bots, Gespeicherte Nachrichten und Telegrams eigene Servicenachrichten werden nie gelesen. Stummgeschaltete und archivierte Chats werden ebenfalls übersprungen.

Dein Gelesen- und Online-Status bleibt unverändert: Nichts wird als gelesen markiert, und auf deinem Handy werden neue Nachrichten weiterhin als neu angezeigt.

Das ist unabhängig von [Telegram](telegram.md), wo dein eigener Bot dir deine Aufgaben schickt.

## Was gesendet werden kann

Ein Text in einen bestehenden Chat, aber erst, nachdem du ihn bei der Aufgabe freigegeben hast. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du mit der Person aber über Telegram schreibst, sag das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Telegram um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

Bewege den Mauszeiger über eine Nachricht oder halte sie gedrückt, um über dein verknüpftes Telegram-Konto darauf zu reagieren. Wähle dasselbe Emoji erneut aus, um es zu entfernen, oder ein anderes, um es zu ersetzen. Der Chat kann die verfügbaren Emojis einschränken.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Telegram-Chats aus.
2. Wähle **QR-Code mit Telegram auf einem anderen Gerät scannen**.
3. Öffne auf deinem Handy in Telegram die Einstellungen und dann Geräte. Tippe auf **Desktop-Gerät verknüpfen** und scanne den Code.
4. Wenn dein Konto ein Cloud-Passwort hat, gib es ein, wenn du dazu aufgefordert wirst. Es wird an Telegram gesendet und nie gespeichert.

Auf einem Handy steht **Code für deine Telefonnummer anfordern** an erster Stelle, da du einen QR-Code nicht vom selben Bildschirm aus scannen kannst. Es wird angezeigt, wohin Telegram den Code gesendet hat: an deine Telegram-App auf einem anderen Gerät, per SMS oder an deine Login-E-Mail-Adresse. Kein Code? Tippe auf **Code erneut senden**.

Auf deinem eigenen Computer brauchst du außerdem eine eigene Telegram-App-ID. Erstelle sie unter [my.telegram.org](https://my.telegram.org) unter „API development tools“ und trage api_id und api_hash in das Formular ein.

Oder führe `assistant connect telegram` in einem Terminal aus und scanne den dort angezeigten Code.

## Wenn die Verbindung abbricht

- **Von Telegram abgemeldet**: Telegram hat die Anmeldung dieses Geräts beendet oder du hast es auf deinem Handy abgemeldet. Tippe unter **Verbindungen** auf **Neu verbinden**.
- **Telegram akzeptiert die App-ID nicht mehr**: Telegram akzeptiert die von dieser Machine verwendete App-ID nicht mehr. Es wird nichts gelesen oder gesendet, bis du auf **Neu verbinden** tippst und eine eigene App-ID hinzufügst.

Telegram kann Anmeldungen von Apps wie The Machine einschränken oder beenden.

## Profilbilder

The Machine fragt Telegram über dieselbe Anmeldung, mit der deine Chats gelesen werden, nach Profilbildern für Personen in deinem Graph, für die noch keines vorhanden ist. Das passiert höchstens 50-mal am Tag und nur für Personen in Chats, die gelesen werden. An sie wird nichts gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Bild.

## Entfernen

Öffne **Verbindungen**, dann Telegram-Chats und **Details**, und tippe auf **Trennen**. Deine Machine meldet sich bei Telegram ab und löscht die für Telegram gespeicherten Daten.

Oder beende die Sitzung auf deinem Handy: Öffne in Telegram die Einstellungen und dann Geräte, tippe auf The Machine und beende die Sitzung.
