---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## Was gelesen wird

Deine Chats und Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie in Signal Desktop. Signal zeigt einem neu verknüpften Gerät keine älteren Nachrichten an. Deshalb werden Nachrichten erst ab dem Zeitpunkt gelesen, an dem du das Gerät verknüpfst. Neue Nachrichten erreichen deine Machine nach etwa 15 Sekunden.

Im [Posteingang](inbox.md) stehen neben der Uhrzeit deiner gesendeten Nachrichten umkreiste Häkchen. Ein Häkchen bedeutet „gesendet“, zwei bedeuten „zugestellt“ und zwei ausgefüllte Häkchen bedeuten „gelesen“. In einer Gruppe können diese Lesebestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht mit ihrem Inhalt. Medien zum einmaligen Ansehen enthalten überhaupt keine Inhalte. Bearbeitungen und Löschungen werden so übernommen, wie sie auf deinem Handy erfolgt sind. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald ihr Timer abläuft.

Stories, Anrufe und „Notiz an mich selbst“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende Text in einen bestehenden Chat. Wenn du im Chat schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert seine ursprüngliche Nachricht nur, wenn seitdem jemand anderes in denselben Chat geschrieben hat. Nachrichten werden einzeln und mit einer kurzen Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du aber mit der Person über Signal kommunizierst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Ein neuer Chat wird nie begonnen.

Reaktionen werden an der Nachricht angezeigt. Bewege den Mauszeiger über die Nachricht oder halte sie gedrückt, um mit deinem verknüpften Signal-Konto zu reagieren. Wähle dasselbe Emoji noch einmal, um es zu entfernen, oder ein anderes, um es zu ersetzen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal **Einstellungen**, **Verknüpfte Geräte**, **Neues Gerät verknüpfen** und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen die Machine nie.

## Wenn die Verbindung abbricht

Die Verbindung nutzt signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor dem Start deren Prüfsumme. Signal kann die Unterstützung dafür jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Drücke unter **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Entfernen

Öffne **Verbindungen**, dann Signal-Chats und **Details**, und wähle **Trennen**. Deine Machine löscht die Schlüssel und alle gespeicherten Signal-Daten. Entferne sie anschließend auch auf deinem Handy: Öffne Signal, **Einstellungen**, **Verknüpfte Geräte**, tippe auf The Machine und entkopple sie.
