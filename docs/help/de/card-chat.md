---
title: Aufgaben-Chat
area: cards
summary: Frag nach einer Aufgabe oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: b11640313619593c
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei einer Aufgabe mit Auswahlmöglichkeiten für einzelne Einträge, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere zitierte Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Mit **Thread lesen** öffnest du die E-Mails vollständig.

## Was die KI gemacht hat

Während sie arbeitet, wird über dem Nachrichtenfeld **Bin dran…** angezeigt. Im Chat siehst du außerdem Tipp-Punkte. Wenn sie den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Die Aktionen jedes Durchlaufs werden in einer unauffälligen, fortlaufend aktualisierten Zeile zusammengefasst, zum Beispiel „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der jeweiligen Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Angezeigt wird die Website, niemals die Adresse, ein Befehl oder eine Datei.

Bei Claude Code erscheinen die Schritte während der Arbeit nicht im Chat. Stattdessen wird der letzte Schritt über den Tipp-Punkten angezeigt, zum Beispiel „Liest die E-Mail“. Über dem Nachrichtenfeld steht nichts.

Wenn die KI anhält, um dich etwas zu fragen, wird die Frage ebenfalls in einer unauffälligen Zeile angezeigt, zum Beispiel „Gefragt: Heute oder Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Mehrere Zurückstellungen hintereinander aus Todoist, TickTick, Microsoft To Do oder Google Tasks werden im Chat in einer Zeile zusammengefasst. Öffne sie, um die Uhrzeit und Quelle jeder Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du etwas schreibst, kann der Chat bis zu drei Vorschläge für diese Aufgabe anzeigen, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du auf einen Vorschlag tippst, wird er ins Nachrichtenfeld eingefügt. Du kannst ihn dann senden oder ändern. Wenn nichts Passendes dabei ist, werden keine Vorschläge angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer machen“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Senden kannst du über die Schaltflächen der Aufgabe. Der Chat sendet nie einen Entwurf in derselben Antwort, in der er ihn erstellt hat. Eine Änderung, die niemand sonst erreicht, etwa eine Korrektur in einem Dokument, wird sofort vorgenommen, ohne zusätzliche Bestätigung. Alles, was über deine Anfrage hinausgeht, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle erledigt sind.

Wenn deine Machine bereits über dasselbe Konto auf dieselbe E-Mail an dieselben Personen geantwortet hat, einschließlich Cc und Bcc, wird **Bereits beantwortet** mit dem Zeitpunkt angezeigt. Öffne den Link, um die frühere Aufgabe aufzurufen. Du kannst trotzdem eine Nachfassnachricht senden. Ein übereinstimmender Betreff allein löst diesen Hinweis nie aus.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht anzuhalten. Sie bleibt als Entwurf in der Aufgabe. Wähle **Bearbeiten**, um sie wieder zu öffnen. Sobald für die Nachricht **Wird gesendet…** angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Während der Prüfung kannst du die Antwort nicht bearbeiten. Kann Outlook sie nicht bestätigen, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Sie ist nicht der CEO“ oder „Sie arbeitet nicht mehr für das Unternehmen“. Die Machine korrigiert den Fehler an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat wird angezeigt, was geändert wurde, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, zusammen mit **Rückgängig**. Mit „Rückgängig“ wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert basieren, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, sowie solche, die gerade versendet werden, bleiben unverändert. In der Antwort steht, wie viele es jeweils sind.

Auf einer GBrain-Seite ändert sich nur der eigene Abschnitt von The Machine. Was du dort geschrieben hast, bleibt erhalten. Wenn die KI nicht erkennen kann, woher etwas stammt, lernt sie stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat sein Modell und die Stufe des Nachdenkens an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um es nur für diesen Chat zu ändern. Für neue Chats gelten deine Einstellungen unter **Einstellungen**, **Modell** (siehe [Modell](model.md)).

Mit **Schnell** am Ende des Modellmenüs antworten Aufgaben-Chats schneller. Die Kosten sind dabei etwa doppelt so hoch (oder es wird doppelt so viel von deinem Kontingent verbraucht). Die Option gilt für die Nachrichten, die du sendest, und für **Ausführen** in allen deinen Aufgaben-Chats, niemals für Hintergrundarbeit. Standardmäßig ist sie ausgeschaltet. Für Modelle, die sie nicht unterstützen, ist sie ausgegraut.

## Antwort anhalten

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche **Stoppen**. Damit wird die Antwort sofort beendet und das bis dahin Geschriebene als **Gestoppt** gespeichert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

Wenn der KI-Dienst überlastet ist oder kurz nicht antwortet, erklärt der Chat den Grund und macht von selbst weiter. Du kannst trotzdem auf **Stoppen** tippen, wenn die KI nicht mehr fortfahren soll.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell gesendet.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und werden wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Auch eine neue Aufgabe kann Dateien enthalten. Füge sie über **Neue Aufgabe** hinzu (siehe [Aufgabe selbst erstellen](cards.md#make-one-yourself)).
