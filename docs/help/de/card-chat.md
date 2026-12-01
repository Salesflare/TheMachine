---
title: Aufgaben-Chat
area: cards
summary: Stell Fragen zu einer Aufgabe oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 6bd2543e277db31e
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl für jeden Eintrag, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese Auswahlmöglichkeiten auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was darin neu ist. Zitierte frühere Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Mit **Thread lesen** öffnest du die E-Mails vollständig.

## Was die KI gemacht hat

Während sie arbeitet, wird über dem Nachrichtenfeld **Bin dran…** angezeigt und im Chat erscheinen Tipp-Punkte. Wenn sie den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Was bei jedem Durchlauf passiert, wird in einer unauffälligen Zeile mit laufender Anzahl angezeigt, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal samt Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Dabei wird die Website genannt, nie die Adresse, ein Befehl oder eine Datei.

Mit Claude Code erscheinen die Schritte nicht im Chat, während die KI arbeitet. Stattdessen wird der letzte Schritt über den Tipp-Punkten angezeigt, zum Beispiel „E-Mail wird gelesen“. Über dem Nachrichtenfeld wird nichts angezeigt.

Wenn die KI anhält, um dich etwas zu fragen, erscheint die Frage ebenfalls als unauffällige Zeile, zum Beispiel „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

## Was du fragen kannst

Bevor du etwas schreibst, schlägt der Chat möglicherweise bis zu drei Vorschläge zum Antippen vor, die sich aus dieser Aufgabe ergeben, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du einen antippst, wird er in das Nachrichtenfeld eingefügt. Du kannst ihn dann senden oder ändern. Wenn nichts Konkretes passt, werden keine Vorschläge angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer machen“ oder „Das neue Datum erwähnen“.

Auf eine Frage erhältst du eine Antwort, ohne dass der Entwurf geändert wird. Zum Senden verwendest du die Schaltflächen der Aufgabe. Der Chat sendet einen Entwurf nie in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand anderen betrifft, zum Beispiel eine Korrektur in einem Dokument, wird sofort vorgenommen, ohne zusätzliche Bestätigung. Alles, was über deine Anfrage hinausgeht, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle Schritte erledigt sind.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf dem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie haben das Unternehmen verlassen“. The Machine korrigiert den Fehler direkt an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat wird angezeigt, was geändert wurde, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, mit **Rückgängig**. Mit **Rückgängig** wird der alte Wert wiederhergestellt, sofern er sich seitdem nicht geändert hat.

Deine anderen Entwürfe, die auf dem falschen Wert beruhen, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach einer Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, sowie solche, die gerade verschickt werden, bleiben unverändert. Die Antwort nennt die jeweilige Anzahl.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn die KI nicht erkennen kann, woher etwas stammt, lernt sie stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat das Modell und die Nachdenkstufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um ein anderes Modell oder eine andere Stufe nur für diesen Chat auszuwählen. Für neue Chats werden die Einstellungen unter **Einstellungen**, **Modell** verwendet (siehe [Modell](model.md)).

**Schnell** am Ende des Modellmenüs sorgt dafür, dass Aufgaben-Chats schneller antworten, kostet aber etwa doppelt so viel (oder verbraucht doppelt so viel von deinem Kontingent). Die Einstellung gilt für Nachrichten, die du sendest, und die Aktion „Ausführen“ in allen deinen Aufgaben-Chats, nicht aber für Hintergrundarbeiten. Sie ist standardmäßig deaktiviert und für Modelle, die sie nicht unterstützen, ausgegraut.

## Antwort stoppen

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche **Stoppen**. Mit **Stoppen** brichst du die Antwort sofort ab. Der bisher geschriebene Text bleibt erhalten und wird als **Gestoppt** markiert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell übermittelt.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und werden wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag entfernt. Auch eine neue Aufgabe kann Dateien enthalten, wenn du sie über **Neue Aufgabe** erstellst (siehe [Selbst erstellen](cards.md#make-one-yourself)).
