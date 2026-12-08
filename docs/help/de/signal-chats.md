---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen, gelesen wie auf einem mit deinem Handy verknüpften Gerät. Antworten erst nach deiner Freigabe.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## Was gelesen wird

Deine Chats und Gruppen, wie auf einem mit deinem Handy verknüpften Gerät, ähnlich wie bei Signal Desktop. Signal zeigt auf einem neu verknüpften Gerät keine älteren Nachrichten an. Daher liest deine Machine erst ab dem Zeitpunkt, an dem du sie verknüpfst. Eine neue Nachricht erreicht deine Machine innerhalb von etwa 15 Sekunden.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nie mit ihrem Inhalt. Medien zum einmaligen Ansehen werden gar nicht gespeichert. Bearbeitungen und Löschungen entsprechen dem, was auf deinem Handy passiert ist. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald ihr Timer abläuft.

Stories, Reaktionen, Anrufe und Notiz an mich selbst werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Eine Textnachricht in einem bereits bestehenden Chat, und nur nachdem du sie in der Aufgabe freigegeben hast. Eine Antwort zitiert die Nachricht, auf die sie antwortet, wenn das hilfreich ist. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Signal sprichst, sag das im Chat der Aufgabe. Deine Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

## Verknüpfen

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal **Einstellungen**, **Verknüpfte Geräte**, **Neues Gerät verknüpfen** und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft ein Gerät nur über einen QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen die Machine nie.

## Wenn die Verbindung abbricht

Signal verwendet signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor dem Ausführen ihre Prüfsumme. Signal kann die Unterstützung dafür jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Drücke unter **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client deiner Machine nicht mehr. Aktualisiere The Machine.

## Entfernen

Öffne **Verbindungen**, dann Signal-Chats und **Details**, anschließend **Trennen**. Deine Machine löscht die Schlüssel und alle für Signal gespeicherten Daten. Entferne sie dann auch auf deinem Handy: Öffne Signal, **Einstellungen**, **Verknüpfte Geräte**, tippe auf The Machine und hebe die Verknüpfung auf.
