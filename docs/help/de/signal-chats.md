---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen. Antworten werden erst gesendet, wenn du sie freigibst.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 3c3e5e29b3450924
---
## Was gelesen wird

Deine Chats und Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie in Signal Desktop. Signal stellt einem neu verknüpften Gerät keine älteren Nachrichten bereit. Deshalb werden Nachrichten erst ab dem Zeitpunkt gelesen, an dem du das Gerät verknüpfst. Eine neue Nachricht erreicht deine Machine in etwa 15 Sekunden.

Im [Posteingang](inbox.md) stehen neben der Uhrzeit bei deinen gesendeten Nachrichten eingekreiste Häkchen. Ein Häkchen bedeutet gesendet, zwei bedeuten zugestellt und zwei ausgefüllte Häkchen bedeuten gelesen. In einer Gruppe können diese Lesebestätigungen von nur einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht mit ihrem Inhalt. Medien, die nur einmal angesehen werden können, werden überhaupt nicht gespeichert. Bearbeitungen und Löschungen entsprechen dem, was auf deinem Handy passiert ist. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald ihr Timer abläuft.

Ein Chat wird nach dem Namen der Person oder Gruppe benannt. Wenn Signal den Namen erst später erkennt, wird er auch älteren Nachrichten zugeordnet.

Eine in einer Gruppe erwähnte Person wird als „@“ mit ihrem Namen angezeigt oder mit ihrer Nummer, wenn im Chat kein Name für sie hinterlegt ist.

Stories, Anrufe und „Notiz an mich“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende eine Textnachricht in einen bestehenden Chat. Wenn du im Chatverlauf schreibst, wird deine Nachricht ohne Zitat gesendet. Ein Aufgabenentwurf zitiert seine ursprüngliche Nachricht nur, wenn seitdem jemand anderes im selben Chat geschrieben hat. Nachrichten werden nacheinander und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über Signal schreibst, erwähne das im Chat der Aufgabe. The Machine findet deinen bestehenden Chat mit der Person und stellt den Entwurf auf Signal um, damit du ihn prüfen und senden kannst. Sie beginnt nie einen neuen Chat.

Reaktionen werden an der Nachricht angezeigt. Fahre mit der Maus darüber oder halte die Nachricht gedrückt, um über dein verknüpftes Signal-Konto zu reagieren. Wähle dort **Reaktion entfernen**, um deine Reaktion zurückzunehmen, oder wähle eine andere, um sie zu ersetzen.

## Verbindung herstellen

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne Signal auf deinem Handy und gehe zu Einstellungen, **Verknüpfte Geräte**, **Neues Gerät verknüpfen**. Scanne dann den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft Geräte nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen sie nie.

## Wenn die Verbindung abbricht

Signal verwendet signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor dem Ausführen ihre Prüfsumme. Signal kann die Nutzung jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Drücke unter **Verbindungen** auf **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client dieser Machine nicht mehr. Aktualisiere The Machine.

## Verbindung entfernen

Öffne **Verbindungen**, wähle Signal-Chats aus und tippe auf **Details** und dann auf **Trennen**. Deine Machine löscht die Schlüssel und alle für Signal gespeicherten Daten. Entferne sie danach auch auf deinem Handy: Öffne Signal, gehe zu Einstellungen, tippe auf **Verknüpfte Geräte**, wähle The Machine aus und hebe die Verknüpfung auf.
