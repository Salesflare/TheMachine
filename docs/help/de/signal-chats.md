---
title: Signal-Chats
area: connections
summary: Deine Signal-Chats und -Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## Was gelesen wird

Deine Chats und Gruppen werden wie auf einem verknüpften Gerät deines Handys gelesen, ähnlich wie in Signal Desktop. Signal zeigt auf einem neu verknüpften Gerät keine älteren Nachrichten an. Deshalb werden Nachrichten erst ab dem Zeitpunkt der Verknüpfung gelesen. Eine neue Nachricht erreicht deine Machine nach etwa 15 Sekunden.

Im [Posteingang](inbox.md) bedeutet ein eingekreister Haken „gesendet“, zwei Haken bedeuten „zugestellt“ und zwei ausgefüllte Haken bedeuten „gelesen“. In einer Gruppe können diese Lesebestätigungen nur von einem Mitglied stammen. Signal teilt Lesebestätigungen nur, wenn beide Personen sie aktiviert haben.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht mit ihrem Inhalt. Medien zum einmaligen Ansehen hinterlassen gar keinen Inhalt. Bearbeitungen und Löschungen werden so übernommen, wie sie auf deinem Handy ausgeführt wurden. Verschwindende Nachrichten werden von deiner Machine entfernt, sobald ihre Zeit abgelaufen ist.

Stories, Reaktionen, Anrufe und „Notiz an mich“ werden übersprungen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Ein Text in einen bestehenden Chat, aber erst, nachdem du ihn bei der Aufgabe freigegeben hast. Eine Antwort zitiert die Nachricht, auf die sie antwortet, wenn das hilfreich ist. Nachrichten werden nacheinander und mit einer Pause dazwischen gesendet.

Wenn eine Aufgabe per E-Mail eingeht, du aber mit der Person über Signal sprichst, sag das im Chat der Aufgabe. The Machine findet den bestehenden Chat mit der Person und stellt den Entwurf für dich auf Signal um, damit du ihn prüfen und senden kannst. Es wird nie ein neuer Chat begonnen.

## Verbindung herstellen

1. Öffne im Dashboard **Verbindungen**, dann **Chat**, und wähle Signal-Chats aus.
2. Öffne auf deinem Handy in Signal die Einstellungen, **Verknüpfte Geräte**, **Neues Gerät verknüpfen** und scanne den Code.

Zum Scannen brauchst du einen zweiten Bildschirm: Signal verknüpft ein Gerät nur per QR-Code. Oder führe `assistant connect signal` in einem Terminal aus und scanne den dort angezeigten Code.

Deine Machine speichert die Schlüssel des verknüpften Geräts auf sich selbst. Sie verlassen sie nie.

## Wenn die Verbindung abbricht

Die Funktion verwendet signal-cli, einen inoffiziellen Signal-Client. Deine Machine lädt eine festgelegte Version herunter und prüft vor der Ausführung ihre Prüfsumme. Signal kann die Verwendung jederzeit einstellen.

- **Signal hat diese Machine entkoppelt**: Du hast sie auf deinem Handy entfernt oder Signal hat die Verknüpfung beendet. Wähle unter **Verbindungen** **Neu verbinden** und scanne einen neuen Code.
- **Aktualisiere The Machine für Signal**: Signal akzeptiert den Signal-Client deiner Machine nicht mehr. Aktualisiere The Machine.

## Verbindung entfernen

Öffne **Verbindungen**, wähle Signal-Chats, dann **Details** und **Trennen**. Deine Machine löscht die Schlüssel und alle gespeicherten Signal-Daten. Entferne die Verknüpfung anschließend auch auf deinem Handy: Öffne Signal, die Einstellungen und **Verknüpfte Geräte**, tippe auf The Machine und hebe die Verknüpfung auf.
