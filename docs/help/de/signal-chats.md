---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: eaba119bc76f2a75
---
## Was gelesen wird

Deine Machine liest deine Chats und Gruppen als verknüpftes Gerät deines Handys, ähnlich wie Signal Desktop. Signal überträgt keine älteren Nachrichten auf ein neues verknüpftes Gerät. Deine Machine liest also erst ab dem Zeitpunkt mit, an dem du sie verknüpfst. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Im [Posteingang](inbox.md) stehen eingekreiste Häkchen neben der Uhrzeit deiner Nachrichten. Ein Häkchen bedeutet „gesendet“, zwei bedeuten „zugestellt“ und zwei ausgefüllte Häkchen bedeuten „gelesen“. In einer Gruppe können diese Lesebestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht mit ihrem Inhalt. Medien zur einmaligen Ansicht enthalten überhaupt keine Inhalte. Bearbeitungen und Löschungen werden so übernommen, wie sie auf deinem Handy vorgenommen wurden. Selbstlöschende Nachrichten verschwinden von deiner Machine, sobald der Timer abgelaufen ist.

Wer in einer Gruppe erwähnt wird, erscheint mit „@“ und dem Namen oder mit der Nummer, wenn die Person im Chat keinen Namen hat.

Stories, Anrufe und „Notiz an mich“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende einen Text in einen bestehenden Chat. Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Signal sprichst, erwähne das im Chat der Aufgabe. Deine Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf Signal um. Du kannst ihn dann prüfen und senden. Ein neuer Chat wird nie begonnen.

Reaktionen erscheinen auf der Nachricht. Bewege den Mauszeiger über die Nachricht oder halte sie gedrückt, um mit deinem verknüpften Signal-Konto zu reagieren. Wähle dasselbe Emoji noch einmal, um die Reaktion zu entfernen, oder ein anderes, um sie zu ersetzen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle **Signal-Chats**.
2. Öffne auf deinem Handy in Signal **Einstellungen**, **Verknüpfte Geräte** und **Neues Gerät verknüpfen**, und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen deine Machine nie.

## Wenn die Verbindung abbricht

Signal-Chats verwenden signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor dem Start ihre Prüfsumme. Signal kann die Nutzung jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Drücke unter **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Entfernen

Öffne **Verbindungen**, dann **Signal-Chats** und **Details**, und wähle **Trennen**. Deine Machine löscht die Schlüssel und alle gespeicherten Signal-Daten. Entferne die Verknüpfung anschließend auch auf deinem Handy: Öffne Signal, **Einstellungen**, **Verknüpfte Geräte**, tippe auf The Machine und hebe die Verknüpfung auf.
