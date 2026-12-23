---
title: Aufgaben-Chat
area: cards
summary: Stell Fragen zu einer Aufgabe oder ändere ihren Entwurf im zugehörigen Chat.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, machine/learning/corrections.py
order: 4
translated: c108c2e81deb587d
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl pro Eintrag, zum Beispiel **Behalten** oder **Kündigen** für jedes Abo, erscheinen diese Optionen auch im Chat.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere zitierte Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Mit **Thread lesen** öffnest du die vollständigen E-Mails.

## Was passiert ist

Während die KI arbeitet, zeigen Punkte im Chat an, dass sie schreibt. Anstelle von „Senden“ erscheint **Stoppen**. Wenn die Antwort länger dauert, siehst du neben den Punkten, wie lange es schon dauert und warum die KI wartet, falls sie ausgelastet ist. Wenn sie den Browser nutzt, wird auch ein kleines Bild der Seite angezeigt.

Was bei jedem Durchlauf passiert, erscheint in einer unaufdringlichen Zeile mit einem laufenden Zähler, etwa „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal mit der jeweiligen Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Angezeigt wird der Name der Website, niemals die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt neben den Punkten, die anzeigen, dass die KI schreibt, zum Beispiel „Liest die E-Mail“.

Wenn die KI angehalten hat, um dich etwas zu fragen, erscheint auch die Frage als unaufdringliche Zeile, etwa „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Mehrere aufeinanderfolgende Zurückstellungen aus Todoist, TickTick, Microsoft To Do oder Google Tasks erscheinen im Chat in einer Zeile. Öffne sie, um Uhrzeit und Quelle jeder Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du etwas schreibst, schlägt der Chat möglicherweise bis zu drei Optionen vor, die auf dieser Aufgabe basieren, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du auf eine Option tippst, wird sie ins Nachrichtenfeld eingefügt. Du kannst sie dann senden oder ändern. Wenn nichts Passendes dabei ist, erscheinen keine Vorschläge.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer formulieren“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Zum Senden nutzt du weiterhin die Schaltflächen der Aufgabe. Der Chat sendet niemals einen Entwurf in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand anderen erreicht, etwa eine Bereinigung in einem Dokument, wird sofort vorgenommen, ohne zusätzliche Bestätigung. Alles, was über deine Bitte hinausgeht, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle erledigt sind.

Wenn deine Machine bereits von demselben Konto aus auf dieselbe E-Mail an dieselben Personen geantwortet hat, einschließlich Cc und Bcc, wird mit **Schon beantwortet** angezeigt, wann das war. Öffne den Link, um die frühere Aufgabe zu prüfen. Du kannst trotzdem eine Nachfassnachricht senden. Ein übereinstimmender Betreff allein löst diesen Hinweis nie aus.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht anzuhalten. Sie bleibt als Entwurf in der Aufgabe. Wähle **Bearbeiten**, um sie erneut zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, ist es zu spät, sie hier abzubrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Während der Prüfung kannst du die Antwort nicht bearbeiten. Wenn Outlook sie nicht bestätigen kann, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du die Nachricht erneut sendest.

Am Computer wird die Nachricht mit Enter oder Ctrl+Enter (Cmd+Enter auf dem Mac) gesendet. Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy nutzt du die Schaltfläche zum Senden.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Sie sind nicht der CEO“ oder „Sie haben das Unternehmen verlassen“. The Machine korrigiert die Angabe an ihrer Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine gelernte Regel. Im Chat siehst du, was geändert wurde, etwa „Korrigiert: Sams Rolle ist Head of Sales, laut E-Mail-Signatur“, sowie **Rückgängig**. Damit wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert beruhen, werden einzeln neu erstellt. In ihrem Chat steht **Entwurf nach einer Korrektur wird neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, sowie Nachrichten, die gerade gesendet werden, bleiben unverändert. Die Antwort nennt die Anzahl der jeweiligen Entwürfe.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn sich die Quelle einer Angabe nicht feststellen lässt, lernt The Machine stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat sein Modell und die Nachdenk-Stufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines der beiden, um es nur für diesen Chat zu ändern. Neue Chats verwenden die Einstellungen unter **Einstellungen**, **Modell** (siehe [Modell](model.md)).

**Schnell** am Ende des Modellmenüs sorgt dafür, dass Aufgaben-Chats schneller antworten, kostet aber etwa doppelt so viel oder verbraucht doppelt so viel von deinem Kontingent. Die Option gilt für Nachrichten, die du sendest, und für „Ausführen“ in all deinen Aufgaben-Chats, niemals für Hintergrundarbeiten. Standardmäßig ist sie deaktiviert. Für Modelle, die sie nicht unterstützen, ist sie ausgegraut.

## Eine Antwort stoppen

Während eine Antwort geschrieben wird, wechselt die Schaltfläche zum Senden zu **Stoppen**. Damit wird die Antwort sofort angehalten und das bisher Geschriebene mit dem Status **Gestoppt** beibehalten. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

Wenn der KI-Dienst überlastet ist oder kurz nicht reagiert, erklärt der Chat den Grund und macht von selbst weiter. Du kannst weiterhin auf **Stoppen** tippen, wenn die KI nicht fortfahren soll.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell gesendet.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und werden wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag entfernt. Auch eine neue Aufgabe kann Dateien enthalten. Füge sie über **Neue Aufgabe** hinzu (siehe [Aufgabe selbst erstellen](cards.md#make-one-yourself)).
