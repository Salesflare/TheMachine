---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## Was gelesen wird

Deine Chats und Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie in Signal Desktop. Signal stellt einem neu verknüpften Gerät keine älteren Nachrichten bereit. Deshalb werden Nachrichten erst ab dem Zeitpunkt gelesen, an dem du das Gerät verknüpfst. Neue Nachrichten erreichen deine Machine nach etwa 15 Sekunden.

Im [Posteingang](inbox.md) stehen neben der Uhrzeit deiner gesendeten Nachrichten eingekreiste Häkchen. Ein Häkchen bedeutet gesendet, zwei bedeuten zugestellt und zwei ausgefüllte Häkchen bedeuten gelesen. In einer Gruppe können diese Lesebestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nie mit ihrem Inhalt. Medien zur einmaligen Ansicht enthalten keinerlei gespeicherte Inhalte. Änderungen und Löschungen richten sich danach, was auf deinem Handy passiert ist. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald ihr Timer abgelaufen ist.

Wer in einer Gruppe erwähnt wird, erscheint mit „@“ und dem Namen oder mit der Nummer, falls für diese Person kein Name im Chat hinterlegt ist.

Stories, Anrufe und „Notiz an mich“ werden übersprungen. Nachrichten werden nicht als gelesen markiert.

## Was gesendet werden kann

Sende Text in einen bestehenden Chat. Wenn du im Chat schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Signal schreibst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. The Machine beginnt nie einen neuen Chat.

Reaktionen werden an der Nachricht angezeigt. Bewege den Mauszeiger darüber oder halte die Nachricht gedrückt, um über dein verknüpftes Signal-Konto zu reagieren. Wähle dasselbe Emoji noch einmal aus, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbinden

1. Öffne im Dashboard „**Verbindungen**“, dann „**Chat**“ und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal „Einstellungen“, „**Verknüpfte Geräte**“ und „**Neues Gerät verknüpfen**“, und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen die Machine nie.

## Wenn die Verbindung abbricht

Signal verwendet signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und überprüft vor dem Ausführen deren Prüfsumme. Signal kann die Unterstützung dafür jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verbindung beendet. Tippe in „**Verbindungen**“ auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal unterstützt den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Verbindung entfernen

Öffne „**Verbindungen**“, dann Signal-Chats und „**Details**“ und tippe auf **Trennen**. Deine Machine löscht die Schlüssel und alle gespeicherten Signal-Daten. Entferne sie anschließend auch auf deinem Handy: Öffne Signal, „Einstellungen“ und „**Verknüpfte Geräte**“, tippe auf The Machine und hebe die Verknüpfung auf.
