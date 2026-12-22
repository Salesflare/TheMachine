---
title: iMessage
area: connections
summary: Deine iMessage- und SMS-Chats aus Nachrichten auf deinem Mac. Antworten werden erst nach deiner Freigabe gesendet.
covers: connector:imessage
code: machine/sources/imessage.py, machine/app/imessage.py, machine/sending/imessage_send.py, desktop/src/imessage.rs
keywords: iMessage, Messages, SMS, Mac, Full Disk Access, Apple
translated: 1d22eee6bb1ec0bf
---
## Was gelesen wird

Deine Chats und Gruppen in Nachrichten auf deinem Mac, sowohl iMessage als auch SMS. Nachrichten speichert sie auf dem Mac, daher liest der Mac sie dort nur aus. Beim Verbinden werden zunächst die Nachrichten der vorangegangenen Woche gelesen. Danach kommen neue Nachrichten laufend dazu.

Jede Unterhaltung wird mit einem Namen angezeigt: dem Namen der Gruppe oder ihren Mitgliedern, dem Namen der Person aus deinen Kontakten oder, falls keiner vorhanden ist, ihrer Nummer oder Adresse. Gruppen und private Chats sind entsprechend gekennzeichnet.

Im [Posteingang](inbox.md) zeigen Häkchen neben der Uhrzeit, ob eine von dir gesendete Nachricht zugestellt und gelesen wurde.

Fotos, Sprachnachrichten und Dateien werden nur als solche angezeigt („Foto gesendet“), nicht mit ihrem Inhalt. Keine Datei verlässt deinen Mac. Tapbacks werden bei der Nachricht angezeigt, auf die sie sich beziehen. Einmalcodes werden nicht übernommen. Nichts wird als gelesen markiert.

## Was gesendet werden kann

Sende über Nachrichten auf deinem Mac eine Textnachricht in eine bestehende Unterhaltung. Jede Nachricht wartet auf deine Freigabe und hat dasselbe Zeitfenster zum Abbrechen wie deine anderen Chats. Es wird nie eine neue Unterhaltung gestartet, und Tapbacks können nicht gesendet werden.

Beim ersten Mal fragt macOS, ob The Machine Nachrichten steuern darf. Wähle **OK**.

iMessage ist zunächst privat. Du kannst es auf der zugehörigen Karte auf Arbeit umstellen. Auch ein Chat über die Arbeit zählt als Arbeit, sobald deine Machine erkannt hat, worum es geht.

## Verbinden

Wähle unter **Einstellungen** die Option **+ Hinzufügen** und dann **iMessage (Mac)**.

### Die Desktop-App

Für eine gehostete Machine oder eine Machine, die unter Linux oder Windows läuft.

1. Installiere die [Desktop-App von The Machine](desktop-app.md) auf deinem Mac und melde dich bei deiner Machine an.
2. Öffne **Einstellungen** und aktiviere **iMessage**.
3. Erteile der App den Vollzugriff auf die Festplatte, wie angezeigt.

Solange dein Mac eingeschaltet ist, liest die App alle 30 Sekunden neue Nachrichten. Die Desktop-App aus dem Mac App Store kann Nachrichten nicht lesen. Verwende stattdessen die App von der Website.

### Eine Machine auf diesem Mac

Wenn deine Machine direkt auf deinem Mac läuft, wird unter **+ Hinzufügen** die Option **Dieser Mac** angezeigt. Erteile dem Programm, unter dem deine Machine läuft, den Vollzugriff auf die Festplatte und wähle dann **Einrichten**. Oder führe `assistant connect imessage` in einem Terminal aus.

## Vollzugriff auf die Festplatte

macOS schützt Nachrichten durch den Vollzugriff auf die Festplatte. Öffne „Systemeinstellungen“, **Datenschutz & Sicherheit** und **Festplattenvollzugriff**. Aktiviere dann The Machine oder das Programm, unter dem deine Machine läuft. Kehre anschließend zur App zurück oder wähle erneut **Einrichten**.

## Ersetzt deinen eigenen Connector

Wenn du einen eigenen iMessage-Connector eingerichtet hast, übernimmt dieser Connector dessen Aufgabe. Bereits importierte Inhalte bleiben erhalten, und nichts wird doppelt übernommen: Dieser Connector beginnt mit der neuesten Nachricht.

## Dein Mac ist nicht verbunden

Wenn dein Mac im Ruhezustand oder ausgeschaltet ist oder die App geschlossen wurde, zeigt die Karte **Dein Mac ist nicht verbunden** an. Es geht nichts verloren: Sobald dein Mac wieder verfügbar ist, liest die App die Nachrichten, die in der Zwischenzeit eingegangen sind. Eine Antwort, die du freigibst, während dein Mac nicht verfügbar ist, wird nicht gesendet. Sende sie erneut, sobald dein Mac wieder verfügbar ist.

## Entfernen

Öffne **Einstellungen** und wähle **Verbindungen**. Öffne iMessage, wähle **Details** und dann **Trennen**. Deaktiviere anschließend **iMessage** unter **Einstellungen** in der Desktop-App.
