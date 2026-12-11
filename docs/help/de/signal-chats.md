---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen werden wie bei einem verknüpften Gerät auf deinem Handy gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 799a81f9fe51f3cc
---
## Was gelesen wird

Deine Chats und Gruppen werden wie bei Signal Desktop über ein verknüpftes Gerät auf deinem Handy gelesen. Signal stellt einem neu verknüpften Gerät keine älteren Nachrichten bereit. Es liest also erst ab dem Zeitpunkt, an dem du es verknüpfst. Eine neue Nachricht erscheint innerhalb von etwa 15 Sekunden auf deiner Machine.

Im [Posteingang](inbox.md) bedeutet ein eingekreistes Häkchen „gesendet“, zwei bedeuten „zugestellt“ und zwei ausgefüllte Häkchen bedeuten „gelesen“. In einer Gruppe können diese Empfangsbestätigungen von nur einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nie mit ihrem Inhalt. Bei Medien zum einmaligen Ansehen wird überhaupt kein Inhalt gespeichert. Änderungen und Löschungen werden so übernommen, wie sie auf deinem Handy erfolgt sind. Verschwindende Nachrichten werden von deiner Machine gelöscht, sobald ihre Zeit abgelaufen ist.

Stories, Reaktionen, Anrufe und „Notiz an mich“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende einen Text in einen bestehenden Chat. Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur dann, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden einzeln und mit einer kurzen Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Signal schreibst, erwähne das im Chat der Aufgabe. Deine Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Sie startet nie einen neuen Chat.

## Verknüpfen

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal Einstellungen, **Verknüpfte Geräte**, **Neues Gerät verknüpfen** und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Die Schlüssel des verknüpften Geräts bleiben auf deiner Machine und verlassen sie nie.

## Wenn die Verbindung abbricht

Die Verbindung nutzt signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor der Ausführung deren Prüfsumme. Signal kann die Unterstützung dafür jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Tippe in **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Entfernen

Öffne **Verbindungen**, dann Signal-Chats, **Details** und anschließend **Trennen**. Deine Machine löscht die Schlüssel und alles, was sie für Signal gespeichert hat. Entferne sie auch auf deinem Handy: Öffne Signal, Einstellungen, **Verknüpfte Geräte**, tippe auf „The Machine“ und hebe die Verknüpfung auf.
