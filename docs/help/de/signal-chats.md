---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 6906f86b0c6fbbfd
---
## Was gelesen wird

Deine Chats und Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie in Signal Desktop. Signal stellt einem neu verknüpften Gerät keine älteren Nachrichten bereit. Deshalb liest deine Machine die Nachrichten erst ab dem Zeitpunkt der Verknüpfung. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Im [Posteingang](inbox.md) stehen neben der Uhrzeit deiner gesendeten Nachrichten Häkchen in Kreisen. Ein Häkchen bedeutet gesendet, zwei bedeuten zugestellt und zwei ausgefüllte Häkchen bedeuten gelesen. In einer Gruppe können diese Bestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht mit ihrem Inhalt. Medien zur einmaligen Ansicht werden überhaupt nicht gespeichert. Änderungen und Löschungen entsprechen dem, was auf deinem Handy passiert ist. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald der Timer abgelaufen ist.

Stories, Reaktionen, Anrufe und „Notiz an mich“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende eine Textnachricht in einen bestehenden Chat. Wenn du direkt im Chat schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert die ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden einzeln und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Signal sprichst, sag das im Chat der Aufgabe. Deine Machine findet den bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

## Signal verknüpfen

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal **Einstellungen**, **Verknüpfte Geräte** und **Neues Gerät verknüpfen**, und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts selbst. Sie verlassen deine Machine nie.

## Wenn es nicht mehr funktioniert

Signal verwendet signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor der Ausführung ihre Prüfsumme. Signal kann die Unterstützung dafür jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Tippe unter **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal unterstützt den Signal-Client deiner Machine nicht mehr. Aktualisiere The Machine.

## Signal entfernen

Öffne **Verbindungen**, dann Signal-Chats und **Details**, und tippe auf **Trennen**. Deine Machine löscht die Schlüssel und alle für Signal gespeicherten Daten. Entferne sie anschließend auch auf deinem Handy: Öffne Signal, **Einstellungen** und **Verknüpfte Geräte**, tippe auf The Machine und entkopple sie.
