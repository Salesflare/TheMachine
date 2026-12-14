---
title: Aufgaben-Chat
area: cards
summary: Stell Fragen zu einer Aufgabe oder ändere ihren Entwurf im zugehörigen Chat.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2999742c9ce20389
---
## Öffnen

Klick bei der Aufgabe auf **Chat** oder wähl sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl pro Eintrag, etwa **Behalten** oder **Kündigen** für jedes Abo, werden diese Optionen auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere Nachrichten, auf die sie sich bezieht, sind unter **Frühere Nachrichten** eingeklappt. **Thread lesen** öffnet die vollständigen E-Mails.

## Was sie getan hat

Während die Machine arbeitet, wird über dem Eingabefeld **Bin dran…** angezeigt. Im Chat siehst du Punkte als Schreibindikator. Wenn sie den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Was bei jedem Durchlauf passiert, erscheint in einer unauffälligen Zeile mit einer laufenden Anzahl, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der jeweiligen Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Dabei wird die Website genannt, nicht die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der neueste Schritt über dem Schreibindikator, zum Beispiel „E-Mail wird gelesen“. Über dem Eingabefeld steht dann nichts.

Wenn sie anhält, um dich etwas zu fragen, erscheint die Frage ebenfalls in einer unauffälligen Zeile, zum Beispiel „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Mehrere Zurückstellungen hintereinander aus Todoist, Microsoft To Do oder Google Tasks erscheinen im Chat in einer Zeile. Öffne sie, um Uhrzeit und Quelle jeder Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du etwas schreibst, schlägt der Chat möglicherweise bis zu drei Vorschläge zum Antippen vor, die sich aus dieser Aufgabe ergeben, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du einen antippst, erscheint er im Eingabefeld. Du kannst ihn senden oder ändern. Wenn kein Vorschlag passt, werden keine angezeigt.

- Zum Thread, den Personen oder dem Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer formulieren“ oder „Das neue Datum erwähnen“.

Auf eine Frage erhältst du eine Antwort, und der Entwurf bleibt unverändert. Zum Senden verwendest du die Schaltflächen der Aufgabe. Der Chat sendet einen Entwurf nie in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand sonst betrifft, etwa eine Bereinigung in einem Dokument, wird sofort umgesetzt, ohne zusätzliche Bestätigung. Alles, was über deine Bitte hinausgeht, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle erledigt sind.

Wähl neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht anzuhalten. Sie bleibt als Entwurf bei der Aufgabe. Wähl **Bearbeiten**, um sie wieder zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Währenddessen kannst du die Antwort nicht bearbeiten. Wenn Outlook sie nicht bestätigen kann, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du die Nachricht erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter fängst du eine neue Zeile an. Auf dem Handy verwendest du die Schaltfläche zum Senden.

## Wenn etwas nicht stimmt

Schreib es im Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie arbeiten nicht mehr im Unternehmen“. The Machine korrigiert den Fehler direkt an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat wird angezeigt, was sich geändert hat, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, mit **Rückgängig**. Mit „Rückgängig“ wird der alte Wert wiederhergestellt, sofern er sich seitdem nicht geändert hat.

Andere Entwürfe, die auf dem falschen Wert beruhen, werden nacheinander neu erstellt. Im Chat steht **Entwurf nach Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, und solche, die gerade gesendet werden, bleiben unverändert. In der Antwort steht, wie viele es jeweils sind.

Auf einer GBrain-Seite ändert sich nur der eigene Abschnitt von The Machine. Was du dort geschrieben hast, bleibt erhalten. Wenn nicht klar ist, woher etwas stammt, lernt sie stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Eingabefeld zeigt der Chat sein Modell und die Nachdenk-Stufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tipp auf eines davon, um es nur für diesen Chat zu ändern. Neue Chats verwenden die Auswahl unter **Einstellungen**, **Modell** (siehe [Modell](model.md)).

**Schnell**, ganz unten im Modellmenü, sorgt dafür, dass Aufgaben-Chats schneller antworten. Es kostet etwa doppelt so viel oder verbraucht doppelt so viel von deinem Kontingent. Die Option gilt für Nachrichten, die du sendest, und für **Ausführen**, in all deinen Aufgaben-Chats, aber nicht für Hintergrundarbeit. Standardmäßig ist sie ausgeschaltet und bei Modellen ohne diese Option ausgegraut.

## Antwort anhalten

Während eine Antwort geschrieben wird, wird die Schaltfläche zum Senden zu **Stoppen**. Damit wird die Antwort sofort angehalten. Der bisherige Text bleibt erhalten und wird als **Gestoppt** markiert. Schreib eine neue Nachricht, um fortzufahren, oder tipp auf **Erneut versuchen**.

## Dateien hinzufügen

Tipp auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien in den Chat. Jede Datei wird über dem Eingabefeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell gesendet.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Du kannst auch einer neuen Aufgabe Dateien hinzufügen, und zwar über **Neue Aufgabe** (siehe [Aufgabe selbst erstellen](cards.md#make-one-yourself)).
