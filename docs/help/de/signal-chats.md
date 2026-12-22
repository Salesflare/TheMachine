---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen, die deine Machine als verknüpftes Gerät deines Handys liest. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 11a6e47b7b35e32c
---
## Was gelesen wird

Deine Chats und Gruppen, die deine Machine als verknüpftes Gerät deines Handys liest, ähnlich wie Signal Desktop. Signal überträgt keine älteren Nachrichten auf ein neu verknüpftes Gerät. Deine Machine liest die Nachrichten also erst ab dem Zeitpunkt, an dem du sie verknüpfst. Eine neue Nachricht erreicht deine Machine in etwa 15 Sekunden.

Im [Posteingang](inbox.md) stehen eingekreiste Häkchen neben der Uhrzeit deiner gesendeten Nachrichten. Ein Häkchen bedeutet „gesendet“, zwei bedeuten „zugestellt“ und zwei ausgefüllte Häkchen bedeuten „gelesen“. In einer Gruppe können diese Lesebestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nie mit ihrem Inhalt. Medien, die nur einmal angesehen werden können, enthalten überhaupt keine Inhalte. Änderungen und Löschungen werden so übernommen, wie sie auf deinem Handy vorgenommen wurden. Verschwindende Nachrichten werden von deiner Machine gelöscht, sobald ihre Frist abgelaufen ist.

Jemand, der in einer Gruppe erwähnt wird, erscheint mit „@“ und dem Namen oder, wenn die Person im Chat keinen Namen hat, mit ihrer Nummer.

Stories, Anrufe und „Notiz an mich selbst“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende einen Text in einen bestehenden Chat. Wenn du im Gespräch schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden nacheinander mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über Signal sprichst, erwähne das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

Reaktionen werden an der Nachricht angezeigt. Bewege den Mauszeiger darüber oder halte die Nachricht gedrückt, um von deinem verknüpften Signal-Konto aus zu reagieren. Wähle dasselbe Emoji noch einmal aus, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal die Einstellungen, **Verknüpfte Geräte** und **Neues Gerät verknüpfen**, und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur über einen QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen sie nie.

## Wenn die Verbindung abbricht

Signal verwendet signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor der Ausführung ihre Prüfsumme. Signal kann die Unterstützung dafür jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Drücke unter **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Entfernen

Öffne **Verbindungen**, wähle Signal-Chats und dann **Details** aus und tippe auf **Trennen**. Deine Machine löscht die Schlüssel und alle für Signal gespeicherten Daten. Entferne sie anschließend auch auf deinem Handy: Öffne Signal, gehe zu den Einstellungen, tippe auf **Verknüpfte Geräte**, wähle The Machine aus und entkopple sie.
