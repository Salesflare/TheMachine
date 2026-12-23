---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen, gelesen über eine Verknüpfung mit deinem Handy. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## Was gelesen wird

Deine Chats und Gruppen werden wie bei Signal Desktop über eine Verknüpfung mit deinem Handy gelesen. Signal überträgt an ein neu verknüpftes Gerät keine älteren Nachrichten. Deshalb liest es Nachrichten erst ab dem Zeitpunkt der Verknüpfung. Neue Nachrichten erreichen deine Machine innerhalb von etwa 15 Sekunden.

Im [Posteingang](inbox.md) erscheinen neben der Uhrzeit bei gesendeten Nachrichten eingekreiste Häkchen. Ein Häkchen bedeutet gesendet, zwei bedeuten zugestellt und zwei ausgefüllte Häkchen bedeuten gelesen. In einer Gruppe können diese Lesebestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur mit, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht aber mit ihrem Inhalt. Medien zum einmaligen Ansehen enthalten überhaupt keinen Inhalt. Änderungen und Löschungen werden so übernommen, wie sie auf deinem Handy vorgenommen wurden. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald ihr Timer abgelaufen ist.

Wer in einer Gruppe erwähnt wird, erscheint mit „@“ und dem Namen oder mit der Nummer, wenn im Chat kein Name für die Person hinterlegt ist.

Stories, Anrufe und „Notiz an mich“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende einen Text in einen bestehenden Chat. Wenn du in der Unterhaltung schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert seine ursprüngliche Nachricht nur dann, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden nacheinander und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingegangen ist, du mit der Person aber über Signal sprichst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

Reaktionen werden an der Nachricht angezeigt. Bewege den Mauszeiger über die Nachricht oder halte sie gedrückt, um mit deinem verknüpften Signal-Konto zu reagieren. Wähle dasselbe Emoji erneut aus, um es zu entfernen, oder ein anderes, um es zu ersetzen.

## Verbinden

1. Öffne im Dashboard „**Verbindungen**“, dann „**Chat**“, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal „**Einstellungen**“, „**Verknüpfte Geräte**“ und „**Neues Gerät verknüpfen**“, und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft ein Gerät nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen die Machine nie.

## Wenn die Verbindung abbricht

Dafür wird signal-cli verwendet, ein inoffizieller Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft ihre Prüfsumme, bevor sie ausgeführt wird. Signal kann die Nutzung jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Drücke unter „**Verbindungen**“ auf „**Neu verbinden**“ und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Entfernen

Öffne „**Verbindungen**“, dann Signal-Chats und „**Details**“, und wähle „**Trennen**“. Deine Machine löscht die Schlüssel und alle für Signal gespeicherten Daten. Entferne sie anschließend auch auf deinem Handy: Öffne Signal, „**Einstellungen**“ und „**Verknüpfte Geräte**“, tippe auf The Machine und hebe die Verknüpfung auf.
