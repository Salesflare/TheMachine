---
title: Telegram-Chats
area: connections
summary: Deine Telegram-Chats und kleinen Gruppen werden wie auf einem Gerät deines eigenen Kontos gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 474076162fdfb5b2
---
## Was gelesen wird

Deine privaten Chats und Gruppen mit bis zu 50 Personen, wie auf einem angemeldeten Gerät deines eigenen Telegram-Kontos, zum Beispiel Telegram Desktop. Beim Verbinden werden die letzten 7 Tage eingelesen, danach neue Nachrichten. Eine neue Nachricht erreicht deine Machine in etwa 15 Sekunden.

Im [Posteingang](inbox.md) bedeutet ein Häkchen, dass Telegram die Nachricht erhalten hat. Zwei Häkchen bedeuten, dass jemand sie gelesen hat. In einer Gruppe kann das jedes andere Mitglied sein. Telegram zeigt keine separate Zustellbestätigung an.

Kanäle, Bots, Gespeicherte Nachrichten und Telegram-eigene Servicenachrichten werden nie gelesen. Stummgeschaltete und archivierte Chats werden ebenfalls übersprungen.

Dein Gelesen- und Online-Status bleibt unverändert: Nichts wird als gelesen markiert, und auf deinem Handy werden neue Nachrichten weiterhin als neu angezeigt.

Das ist unabhängig von [Telegram](telegram.md), wo dein eigener Bot dir deine Aufgaben schickt.

## Was gesendet werden kann

Eine Textnachricht in einen bestehenden Chat, aber erst, nachdem du sie in der Aufgabe freigegeben hast. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber auf Telegram mit der Person schreibst, sag das im Chat der Aufgabe. Die Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Telegram um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Telegram-Chats aus.
2. Wähle **QR-Code mit Telegram auf einem anderen Gerät scannen**.
3. Öffne auf deinem Handy in Telegram **Einstellungen**, **Geräte**, **Desktop-Gerät verknüpfen** und scanne den Code.
4. Wenn dein Konto ein Cloud-Passwort hat, gib es ein, wenn du dazu aufgefordert wirst. Es wird an Telegram gesendet und nie gespeichert.

Auf einem Handy wird zuerst **Code für deine Telefonnummer anfordern** angezeigt, da du einen QR-Code nicht auf demselben Bildschirm scannen kannst. Es wird angezeigt, wohin Telegram den Code geschickt hat: an deine Telegram-App auf einem anderen Gerät, per SMS oder an deine Login-E-Mail-Adresse. Kein Code? Drücke **Code erneut senden**.

Auf deinem eigenen Computer brauchst du außerdem eine eigene Telegram-App-ID. Erstelle sie unter [my.telegram.org](https://my.telegram.org) im Bereich API development tools und trage api_id und api_hash in das Formular ein.

Oder führe `assistant connect telegram` in einem Terminal aus und scanne den dort angezeigten Code.

## Wenn die Verbindung abbricht

- **Von Telegram abgemeldet**: Telegram hat die Anmeldung dieses Geräts beendet oder du hast es auf deinem Handy abgemeldet. Drücke unter **Verbindungen** auf **Neu verbinden**.
- **Telegram akzeptiert die App-ID nicht mehr**: Telegram akzeptiert die von dieser Machine verwendete App-ID nicht mehr. Es wird nichts gelesen oder gesendet, bis du auf **Neu verbinden** drückst und eine eigene App-ID hinzufügst.

Telegram kann Anmeldungen von Apps wie The Machine einschränken oder beenden.

## Bilder

The Machine fragt Telegram nach Profilbildern für Personen in deinem Graph, die noch keines haben. Das sind höchstens 50 pro Tag. Die Anfrage erfolgt über dieselbe Anmeldung, mit der deine Chats gelesen werden, und nur für Personen in Chats, die gelesen werden. Es wird nichts an diese Personen gesendet. Wer sein Bild vor dir verbirgt, bleibt ohne Bild.

## Entfernen

Öffne „**Verbindungen**“, dann „**Telegram-Chats**“, „**Details**“ und schließlich „**Trennen**“. Deine Machine meldet sich bei Telegram ab und löscht alle gespeicherten Telegram-Daten.

Oder beende die Sitzung auf deinem Handy: Öffne in Telegram **Einstellungen**, **Geräte**, tippe auf The Machine und beende die Sitzung.
