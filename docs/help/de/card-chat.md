---
title: Aufgaben-Chat
area: cards
summary: Stell Fragen zu einer Aufgabe oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: af7818c7086bc219
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl pro Eintrag, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, werden diese Optionen auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu darin ist. Zitate aus früheren Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Über **Thread lesen** öffnest du die vollständigen E-Mails.

## Was passiert ist

Während die KI arbeitet, zeigen Punkte im Chat den Schreibstatus an. Statt „Senden“ erscheint **Stoppen**. Dauert die Antwort eine Weile, wird neben den Punkten angezeigt, wie lange es schon dauert und warum die KI warten muss, wenn sie ausgelastet ist. Wenn die KI den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Was bei jedem Durchlauf passiert, wird in einer unaufdringlichen Zeile zusammengefasst, zum Beispiel „12 Dinge überprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Angezeigt wird der Name der Website, niemals die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt neben den Punkten für den Schreibstatus, zum Beispiel „Liest die E-Mail“.

Wenn die KI angehalten hat, um dich etwas zu fragen, wird die Frage ebenfalls in einer unaufdringlichen Zeile angezeigt, zum Beispiel „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Mehrere Zurückstellungen hintereinander aus Todoist, TickTick, Microsoft To Do oder Google Tasks werden im Chat in einer Zeile zusammengefasst. Öffne die Zeile, um die jeweilige Zeit und Quelle zu sehen.

## Was du fragen kannst

Bevor du etwas schreibst, schlägt der Chat möglicherweise bis zu drei Fragen oder Anweisungen vor, die zu dieser Aufgabe passen, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du auf einen Vorschlag tippst, wird er ins Nachrichtenfeld eingefügt. Du kannst ihn dann senden oder ändern. Wenn nichts Passendes dabei ist, werden keine Vorschläge angezeigt.

- Zum Thread, den Personen oder dem Hintergrund: „Was haben sie beim letzten Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer formulieren“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Zum Senden verwendest du die Schaltflächen der Aufgabe. Der Chat verschickt einen Entwurf nie in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand sonst sieht, zum Beispiel eine Korrektur in einem Dokument, wird sofort vorgenommen, ohne zusätzliche Bestätigung. Alles, was über deine Bitte hinausgeht, wartet auf deine Zustimmung. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle Schritte erledigt sind.

Wenn deine Machine bereits eine Antwort auf dieselbe E-Mail vom selben Konto an dieselben Personen gesendet hat, einschließlich Cc und Bcc, wird **Bereits beantwortet** mit dem Zeitpunkt angezeigt. Öffne den Link, um die frühere Aufgabe zu überprüfen. Du kannst trotzdem eine Nachfassnachricht senden. Ein übereinstimmender Betreff allein löst diesen Hinweis nie aus.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht zu stoppen. Sie bleibt als Entwurf bei der Aufgabe. Wähle **Bearbeiten**, um sie wieder zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, ist es zu spät, sie hier abzubrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Während dieser Prüfung lässt sich die Antwort nicht bearbeiten. Kann Outlook sie nicht bestätigen, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du die Antwort erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Schreib es in den Chat, zum Beispiel „Die Person ist nicht der CEO“ oder „Die Person hat das Unternehmen verlassen“. The Machine korrigiert den Fehler an der Quelle: bei einer Rolle, einem Unternehmen, einem Titel, der Phase eines Projekts, dem Projekt der Aufgabe oder einer Regel, die sie gelernt hat. Im Chat wird angezeigt, was sich geändert hat, zum Beispiel „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, zusammen mit **Rückgängig**. Damit wird der alte Wert wiederhergestellt, sofern er sich inzwischen nicht geändert hat.

Andere Entwürfe, die auf dem falschen Wert beruhen, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf wird nach einer Korrektur neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, sowie solche, die gerade gesendet werden, bleiben unverändert. In der Antwort steht, wie viele es von jeder Art gibt.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt bestehen. Wenn nicht klar ist, woher etwas stammt, lernt die KI stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat das Modell und die Nachdenk-Stufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eine der Angaben, um für diesen Chat ein anderes Modell oder eine andere Stufe auszuwählen. Neue Chats verwenden die Auswahl unter **Einstellungen**, **Modell** (siehe [Modell](model.md)).

**Schnell** am Ende des Modellmenüs sorgt dafür, dass Aufgaben-Chats schneller antworten. Dafür fallen etwa die doppelten Kosten an oder es wird doppelt so viel von deinem Kontingent verbraucht. Die Option gilt für Nachrichten, die du sendest, und für **Ausführen** in allen deinen Aufgaben-Chats, aber nie für Hintergrundaufgaben. Sie ist standardmäßig deaktiviert und für Modelle ohne diese Option ausgegraut.

## Antwort stoppen

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche **Stoppen**. Damit wird die Antwort sofort beendet und der bisherige Text mit **Gestoppt** markiert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

Wenn der KI-Dienst überlastet ist oder kurzzeitig nicht reagiert, erklärt der Chat den Grund und macht selbstständig weiter. Du kannst trotzdem auf **Stoppen** drücken, wenn du nicht mehr möchtest, dass die KI fortfährt.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell gesendet.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Auch eine neue Aufgabe kann Dateien enthalten. Füge sie über **Neue Aufgabe** hinzu (siehe [Selbst erstellen](cards.md#make-one-yourself)).
