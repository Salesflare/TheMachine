---
title: Aufgaben-Chat
area: cards
summary: Stell Fragen zu einer Aufgabe oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 8114d7232ea6409c
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei einer Aufgabe mit Auswahlmöglichkeiten pro Eintrag, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese Möglichkeiten auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere zitierte Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Mit **Thread lesen** öffnest du die E-Mails vollständig.

## Was passiert ist

Während die Aufgabe bearbeitet wird, wird über dem Nachrichtenfeld **Bin dran…** angezeigt. Im Chat siehst du außerdem Tipp-Punkte. Wenn der Browser verwendet wird, erscheint auch ein kleines Bild der Seite.

Was bei jedem Durchlauf passiert, wird in einer unaufdringlichen Zeile angezeigt, die mitzählt, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der Häufigkeit zu sehen: „Browser auf example.com verwendet · 7“. Dabei wird die Website genannt, nie die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Bearbeitung nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt über den Tipp-Punkten, zum Beispiel „E-Mail wird gelesen“. Über dem Nachrichtenfeld wird nichts angezeigt.

Wenn die Bearbeitung unterbrochen wird, um dich etwas zu fragen, erscheint die Frage ebenfalls in einer unaufdringlichen Zeile, zum Beispiel „Gefragt: Heute oder Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Aufeinanderfolgende Zurückstellungen aus Todoist, TickTick, Microsoft To Do oder Google Tasks werden im Chat in einer Zeile zusammengefasst. Öffne sie, um die Uhrzeit und Quelle jeder Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du schreibst, kann der Chat bis zu drei Vorschläge für diese Aufgabe anzeigen, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du auf einen Vorschlag tippst, erscheint er im Nachrichtenfeld. Du kannst ihn dann senden oder ändern. Wenn nichts Passendes vorgeschlagen werden kann, werden keine Vorschläge angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie beim letzten Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer formulieren“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Zum Senden nutzt du die Schaltflächen der Aufgabe. Der Chat sendet niemals einen Entwurf in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand anderen betrifft, wie etwa das Aufräumen in einem Dokument, wird sofort vorgenommen, ohne zusätzliche Bestätigung. Alles, worum du nicht gebeten hast, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle Schritte erledigt sind.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht anzuhalten. Sie bleibt als Entwurf bei der Aufgabe. Wähle **Bearbeiten**, um sie wieder zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, ist es zu spät, sie hier abzubrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Währenddessen kannst du die Antwort nicht bearbeiten. Kann Outlook den Versand nicht bestätigen, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy nutzt du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Schreib es in den Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie haben das Unternehmen verlassen“. The Machine korrigiert den Fehler an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat wird angezeigt, was sich geändert hat, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, zusammen mit **Rückgängig**. Mit „Rückgängig“ wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert basieren, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach einer Korrektur neu erstellen**. Entwürfe, die du bearbeitet oder freigegeben hast, und Entwürfe, die gerade versendet werden, bleiben unverändert. In der Antwort steht, wie viele Entwürfe es von jeder Art gibt.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn nicht klar ist, woher etwas stammt, lernt The Machine stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat das Modell und die Nachdenkstufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um es nur für diesen Chat zu ändern. Für neue Chats gelten deine Einstellungen unter **Einstellungen**, **Modell** (siehe [Modell](model.md)).

Mit **Schnell** am Ende des Modellmenüs antworten Aufgaben-Chats schneller, etwa doppelt so schnell, bei ungefähr doppelten Kosten (oder doppeltem Verbrauch deines Kontingents). Die Option gilt für deine Nachrichten und für „Ausführen“ in all deinen Aufgaben-Chats, niemals für Hintergrundarbeit. Sie ist standardmäßig deaktiviert und für Modelle, die sie nicht unterstützen, ausgegraut.

## Antwort anhalten

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche **Stoppen**. Damit wird die Antwort sofort beendet und das bis dahin Geschriebene als **Gestoppt** gespeichert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell übergeben.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB werden von The Machine gelesen und können an einen Entwurf angehängt werden.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Eine neue Aufgabe kann ebenfalls Dateien enthalten, wenn du sie über **Neue Aufgabe** erstellst (siehe [Selbst erstellen](cards.md#make-one-yourself)).
