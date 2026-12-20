---
title: Aufgaben-Chat
area: cards
summary: Frag zu einer Aufgabe nach oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 2aee521cba03c5e8
---
## Öffnen

Drück bei der Aufgabe auf **Chat** oder wähl sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl pro Eintrag, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese Optionen auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Die zitierten früheren Nachrichten sind unter **Frühere Nachrichten** eingeklappt. **Thread lesen** öffnet die E-Mails vollständig.

## Was die KI gemacht hat

Während die KI arbeitet, werden im Chat animierte Punkte angezeigt. **Stoppen** ersetzt **Senden**. Dauert die Antwort eine Weile, siehst du neben den Punkten, wie lange es schon dauert und warum die KI wartet, wenn sie ausgelastet ist. Wenn sie den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Bei jedem Durchlauf wird in einer unauffälligen Zeile angezeigt, was die KI tut und wie oft, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der jeweiligen Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Dabei wird die Website genannt, nicht die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt neben den animierten Punkten, zum Beispiel „E-Mail wird gelesen“.

Wenn die KI angehalten hat, um dich etwas zu fragen, wird die Frage ebenfalls in einer unauffälligen Zeile angezeigt, zum Beispiel „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter enthält nur deine Antwort.

Aufeinanderfolgende Zurückstellungen aus Todoist, TickTick, Microsoft To Do oder Google Tasks werden im Chat in einer Zeile zusammengefasst. Öffne die Zeile, um die Zeit und Quelle jeder Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du schreibst, schlägt der Chat eventuell bis zu drei Formulierungen vor, die sich auf diese Aufgabe beziehen, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr anbieten“. Wenn du auf einen Vorschlag tippst, erscheint er im Nachrichtenfeld. Du kannst ihn dann senden oder ändern. Wenn nichts Bestimmtes passt, werden keine Vorschläge angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Mach ihn kürzer“ oder „Erwähne das neue Datum“.

Auf eine Frage erhältst du eine Antwort, und der Entwurf bleibt unverändert. Zum Senden gibt es die Schaltflächen der Aufgabe. Der Chat versendet nie in derselben Antwort einen Entwurf, den er gerade erstellt hat. Eine Änderung, die niemand sonst erreicht, zum Beispiel eine Bereinigung in einem Dokument, wird sofort vorgenommen, ohne dass du zusätzlich bestätigen musst. Alles, was über deine Bitte hinausgeht, wartet auf dein Okay. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle erledigt sind.

Wenn deine Machine bereits eine Antwort auf dieselbe E-Mail vom selben Konto an dieselben Personen gesendet hat, einschließlich Cc und Bcc, wird **Bereits beantwortet** mit dem Zeitpunkt angezeigt. Öffne den Link, um die frühere Aufgabe aufzurufen. Du kannst trotzdem eine Nachfassnachricht senden. Ein übereinstimmender Betreff allein löst diesen Hinweis nie aus.

Wähl neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht nicht zu senden. Sie bleibt als Entwurf bei der Aufgabe. Wähl **Bearbeiten**, um sie wieder zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, ist es hier zu spät zum Abbrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Währenddessen kannst du die Antwort nicht bearbeiten. Kann Outlook sie nicht bestätigen, wird der Thread nicht zurückgestellt. Überprüf Outlook, bevor du erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Schaltfläche zum Senden.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie haben das Unternehmen verlassen“. The Machine korrigiert den Fehler direkt an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine erlernte Regel. Im Chat wird angezeigt, was geändert wurde, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, zusammen mit **Rückgängig**. Damit wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert basieren, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, und solche, die gerade gesendet werden, bleiben unverändert. Die Antwort nennt die Anzahl der jeweiligen Entwürfe.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn sich nicht feststellen lässt, woher etwas stammt, lernt The Machine stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat sein Modell und die Nachdenkstufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um nur für diesen Chat eine andere Option auszuwählen. Neue Chats verwenden die Einstellungen unter **Einstellungen** und **Modell** (siehe [Modell](model.md)).

Mit **Schnell** am Ende des Modellmenüs antworten Aufgaben-Chats schneller. Die Kosten sind dabei ungefähr doppelt so hoch (oder es wird doppelt so viel von deinem Kontingent verbraucht). Das gilt für deine Nachrichten und **Ausführen** in allen Aufgaben-Chats, aber nie für Hintergrundarbeit. Standardmäßig ist die Option deaktiviert. Für Modelle, die sie nicht unterstützen, ist sie ausgegraut.

## Eine Antwort stoppen

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche **Stoppen**. Damit wird die Antwort sofort beendet und das bis dahin Geschriebene mit dem Hinweis **Gestoppt** behalten. Schreib eine neue Nachricht, um fortzufahren, oder tipp auf **Erneut versuchen**.

Wenn der KI-Dienst überlastet ist oder kurzzeitig nicht reagiert, erklärt der Chat den Grund und macht von selbst weiter. Du kannst trotzdem auf **Stoppen** drücken, wenn die KI nicht weitermachen soll.

## Dateien hinzufügen

Tipp auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) bis zu 5 MB werden als Bilder an das Modell gesendet.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Auch eine neue Aufgabe kann Dateien enthalten. Füg sie über **Neue Aufgabe** hinzu (siehe [Aufgabe selbst erstellen](cards.md#make-one-yourself)).
