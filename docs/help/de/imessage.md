---
title: iMessage
area: connections
summary: Deine iMessage- und SMS-Chats aus Nachrichten auf deinem Mac. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1f4b11e800021c15
---
## Was sie liest

Deine Chats und Gruppen in Nachrichten auf deinem Mac, sowohl iMessage als auch SMS. Nachrichten speichert sie auf dem Mac, sodass deine Machine sie dort nur lesend ausliest. Sie beginnt mit der Woche vor der Verbindung und liest danach neue Nachrichten, sobald sie eintreffen.

Jede Unterhaltung wird mit Namen angezeigt: mit dem eigenen Namen einer Gruppe oder den Namen ihrer Mitglieder, mit dem Namen einer Person aus deinen Kontakten oder andernfalls mit ihrer Nummer oder Adresse. Gruppen und private Chats sind entsprechend gekennzeichnet.

In der [Posteingang](inbox.md) zeigen Häkchen neben der Uhrzeit an, ob eine von dir gesendete Nachricht zugestellt und gelesen wurde.

Fotos, Sprachnachrichten und Dateien werden als das angezeigt, was sie sind („Foto gesendet“), nicht mit ihrem Inhalt. Keine Datei verlässt deinen Mac. Tapbacks erscheinen bei der Nachricht, auf die sie sich beziehen. Einmalcodes werden nie eingelesen. Nichts wird als gelesen markiert.

## Was sie senden kann

Sende über Nachrichten auf deinem Mac eine Textnachricht in eine bestehende Unterhaltung. Jede Nachricht wartet auf deine Freigabe und hat dasselbe Zeitfenster zum Abbrechen wie deine anderen Chats. Sie beginnt nie eine neue Unterhaltung und kann keine Tapbacks senden.

Beim ersten Mal fragt macOS, ob The Machine Nachrichten steuern darf. Wähle **OK**.

iMessage ist standardmäßig privat, bis du es auf der Karte auf Arbeit umstellst. Ein Chat über Arbeit zählt trotzdem als Arbeit, sobald deine Machine erkannt hat, worum es darin geht.

## Verbinden

Wähle unter **Verbindungen** **+ Hinzufügen** und dann **iMessage (Mac)**.

### Die Desktop-App

Für eine gehostete Machine oder eine, die unter Linux oder Windows läuft.

1. Installiere die [Desktop-App von The Machine](desktop-app.md) auf deinem Mac und melde dich bei deiner Machine an.
2. Öffne die **Einstellungen** und aktiviere **iMessage**.
3. Gewähre ihr den Vollzugriff auf die Festplatte, wie in der App beschrieben.

Die App liest alle 30 Sekunden neue Nachrichten aus, solange dein Mac eingeschaltet ist. Die Desktop-App aus dem Mac App Store kann Nachrichten nicht auslesen. Verwende die Version von der Website.

### Eine Machine auf diesem Mac

Wenn deine Machine selbst auf deinem Mac läuft, wird unter **+ Hinzufügen** die Option **Dieser Mac** angezeigt. Gewähre dem Programm, unter dem deine Machine läuft, den Vollzugriff auf die Festplatte und wähle dann **Einrichten**. Oder führe `assistant connect imessage` in einem Terminal aus.

## Vollzugriff auf die Festplatte

macOS schützt Nachrichten mit dem Vollzugriff auf die Festplatte. Öffne die Systemeinstellungen und dann **Datenschutz & Sicherheit** und **Festplattenvollzugriff**. Aktiviere The Machine oder das Programm, unter dem deine Machine läuft. Kehre dann zur App zurück oder wähle erneut **Einrichten**.

## Ersetzt deinen eigenen Connector

Wenn du deinen eigenen iMessage-Connector erstellt hast, übernimmt dieser hier dessen Aufgabe. Was dein eigener Connector bereits importiert hat, bleibt erhalten. Es wird nichts doppelt importiert: Dieser Connector beginnt mit der neuesten Nachricht.

## Dein Mac ist nicht verbunden

Wenn dein Mac im Ruhezustand oder ausgeschaltet ist oder die App geschlossen ist, wird auf der Karte **Dein Mac ist nicht verbunden** angezeigt. Es geht nichts verloren: Sobald dein Mac wieder verfügbar ist, liest die App die inzwischen eingegangenen Nachrichten aus. Eine Antwort, die du freigibst, während dein Mac nicht verbunden ist, wird nicht gesendet. Sende sie erneut, sobald dein Mac wieder verfügbar ist.

## Entfernen

Öffne **Verbindungen**, dann iMessage und **Details**. Wähle anschließend **Trennen**. Deaktiviere danach **iMessage** in den **Einstellungen** der Desktop-App.
