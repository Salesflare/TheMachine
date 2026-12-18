---
title: Aufgaben-Chat
area: cards
summary: Frag nach einer Aufgabe oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: e4ef3ed5d4f91f78
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl pro Eintrag, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese Optionen auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere zitierte Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Über **Thread lesen** kannst du die E-Mails vollständig öffnen.

## Was die KI gemacht hat

Während die KI arbeitet, wird über dem Nachrichtenfeld **Bin dran…** angezeigt, und im Chat erscheinen Tipp-Punkte. Wenn sie den Browser verwendet, wird außerdem eine kleine Abbildung der Seite angezeigt.

Was bei jedem Durchlauf passiert, erscheint in einer unaufdringlichen Zeile mit laufender Anzahl, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit ihrer Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Angezeigt wird die Website, nicht die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt über den Tipp-Punkten, zum Beispiel „Liest die E-Mail“. Über dem Nachrichtenfeld wird nichts angezeigt.

Wenn die KI anhält, um dich etwas zu fragen, erscheint die Frage ebenfalls in einer unaufdringlichen Zeile, zum Beispiel „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Aufeinanderfolgende Zurückstellungen aus Todoist, TickTick, Microsoft To Do oder Google Tasks werden im Chat in einer Zeile zusammengefasst. Öffne die Zeile, um Uhrzeit und Quelle jeder Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du etwas schreibst, schlägt der Chat möglicherweise bis zu drei Aktionen vor, die zu dieser Aufgabe passen, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du auf einen Vorschlag tippst, erscheint er im Nachrichtenfeld. Du kannst ihn dann senden oder ändern. Wenn nichts Bestimmtes passt, werden keine Vorschläge angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie beim letzten Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer machen“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Zum Senden gibt es weiterhin die Schaltflächen der Aufgabe: Der Chat sendet einen Entwurf nie in derselben Antwort, in der er ihn erstellt hat. Eine Änderung, die sonst niemanden betrifft, zum Beispiel eine Bereinigung in einem Dokument, wird sofort vorgenommen, ohne zusätzliche Bestätigung. Alles, worum du nicht gebeten hast, wartet auf deine Zustimmung. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle erledigt sind.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine genehmigte Nachricht nicht zu senden. Sie bleibt als Entwurf bei der Aufgabe. Wähle **Bearbeiten**, um sie wieder zu öffnen. Sobald für die Nachricht **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Währenddessen kannst du die Antwort nicht bearbeiten. Wenn Outlook sie nicht bestätigen kann, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du die Antwort erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie haben das Unternehmen verlassen“. The Machine korrigiert den Eintrag an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat wird angezeigt, was geändert wurde, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, mit **Rückgängig**. Damit wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert basieren, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder genehmigt hast, sowie Nachrichten, die gerade gesendet werden, bleiben unverändert. In der Antwort steht, wie viele es jeweils sind.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn sich nicht feststellen lässt, woher etwas stammt, lernt The Machine stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat das Modell und die Nachdenk-Stufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um es nur für diesen Chat zu ändern. Neue Chats verwenden deine Einstellungen unter **Einstellungen** und **Modell** (siehe [Modell](model.md)).

Mit **Schnell** am Ende des Modellmenüs antworten Aufgaben-Chats schneller. Die Kosten sind dabei ungefähr doppelt so hoch (oder es wird doppelt so viel deines Tarifs verbraucht). Das gilt für Nachrichten, die du sendest, und für **Ausführen** in all deinen Aufgaben-Chats, aber nicht für Hintergrundaufgaben. Die Option ist standardmäßig deaktiviert und für Modelle, die sie nicht unterstützen, ausgegraut.

## Antwort stoppen

Während eine Antwort erstellt wird, wird die Senden-Schaltfläche zu **Stoppen**. Damit wird die Antwort sofort beendet und der bisherige Text mit **Gestoppt** markiert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

Wenn der KI-Dienst überlastet ist oder kurzzeitig nicht antwortet, erklärt der Chat den Grund und macht automatisch weiter. Du kannst trotzdem auf **Stoppen** tippen, wenn die Antwort nicht weiter erstellt werden soll.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) bis 5 MB werden als Bilder an das Modell übergeben.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien bis 10 MB kann The Machine lesen und an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und werden wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Auch eine neue Aufgabe kann Dateien enthalten, wenn du sie über **Neue Aufgabe** erstellst (siehe [Selbst erstellen](cards.md#make-one-yourself)).
