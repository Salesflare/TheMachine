---
title: Aufgaben-Chat
area: cards
summary: Frag im Chat zu einer Aufgabe nach oder ändere ihren Entwurf. Der Chat gehört zu dieser Aufgabe.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: da64992ae7aec8b6
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei einer Aufgabe mit Auswahlmöglichkeiten für einzelne Elemente, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese Möglichkeiten auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Zitate aus früheren Nachrichten werden unter **Frühere Nachrichten** eingeklappt. Mit **Thread lesen** öffnest du die E-Mails vollständig.

## Was die Aufgabe erledigt hat

Während sie arbeitet, erscheint über dem Nachrichtenfeld **Bin dran…**. Im Chat werden außerdem Tipp-Punkte angezeigt. Wenn sie den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Was bei jedem Durchlauf passiert, wird in einer unaufdringlichen Zeile mitgezählt, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der Anzahl zu sehen, zum Beispiel „Browser auf example.com verwendet · 7“. Dabei wird die Website genannt, nie die Adresse, ein Befehl oder eine Datei.

Bei Claude Code erscheinen die Schritte nicht im Chat, während sie arbeitet. Stattdessen wird der letzte Schritt über den Tipp-Punkten angezeigt, zum Beispiel „Liest die E-Mail“. Über dem Nachrichtenfeld wird nichts angezeigt.

Wenn sie anhält, um dich etwas zu fragen, erscheint auch die Frage als unaufdringliche Zeile, zum Beispiel „Gefragt: Heute oder Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

## Was du fragen kannst

Bevor du schreibst, schlägt der Chat möglicherweise bis zu drei Vorschläge zum Antippen vor, die auf dieser Aufgabe basieren, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr anbieten“. Wenn du einen antippst, erscheint er im Nachrichtenfeld. Du kannst ihn dann senden oder ändern. Gibt es keinen passenden Vorschlag, werden keine angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer formulieren“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Senden läuft über die Schaltflächen der Aufgabe. Der Chat sendet nie einen Entwurf in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand anderen erreicht, zum Beispiel eine Korrektur in einem Dokument, wird sofort umgesetzt, ohne zusätzliche Bestätigung. Alles, worum du nicht gebeten hast, wartet auf dein Okay. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle erledigt sind.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht zu stoppen. Sie bleibt als Entwurf in der Aufgabe. Wähle **Bearbeiten**, um sie erneut zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, ist es zu spät, sie hier abzubrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Währenddessen kannst du die Antwort nicht bearbeiten. Kann Outlook sie nicht bestätigen, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie arbeiten nicht mehr für das Unternehmen“. The Machine korrigiert den Wert an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat wird angezeigt, was sich geändert hat, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, zusammen mit **Rückgängig**. Mit „Rückgängig“ wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert beruhen, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach einer Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, und Nachrichten, die gerade gesendet werden, bleiben unverändert. In der Antwort steht, wie viele es jeweils sind.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn The Machine nicht erkennen kann, woher etwas stammt, lernt sie stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat das Modell und die Nachdenkstufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um ein anderes Modell oder eine andere Nachdenkstufe nur für diesen Chat auszuwählen. Neue Chats verwenden deine Einstellungen unter **Einstellungen** und **Modell** (siehe [Modell](model.md)).

Mit **Schnell** am Ende des Modellmenüs antworten Aufgaben-Chats schneller, etwa doppelt so schnell, aber zu ungefähr doppelten Kosten (oder mit doppeltem Verbrauch deines Kontingents). Das gilt für Nachrichten, die du sendest, und für **Ausführen** in all deinen Aufgaben-Chats, nie für Hintergrundarbeit. Die Option ist standardmäßig deaktiviert und für Modelle, die sie nicht unterstützen, ausgegraut.

## Eine Antwort stoppen

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche **Stoppen**. Damit wird die Antwort sofort beendet und das bis dahin Geschriebene mit **Gestoppt** markiert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) bis zu 5 MB werden als Bilder an das Modell übergeben.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien bis zu 10 MB liest The Machine und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Eine neue Aufgabe kann ebenfalls Dateien enthalten, wenn du sie über **Neue Aufgabe** erstellst (siehe [Selbst erstellen](cards.md#make-one-yourself)).
