---
title: Aufgaben-Chat
area: cards
summary: Frag im Chat zu einer Aufgabe nach oder ändere ihren Entwurf. Der Chat gehört zu dieser Aufgabe.
covers: card-chat
code: dashboard.html, assistant.py, chat_files.py, corrections.py
order: 4
translated: 9a467eebc7f4d2ec
---
## Öffnen

Tippe bei der Aufgabe auf „**Chat**“ oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei Aufgaben mit einer Auswahl pro Eintrag, zum Beispiel „**Behalten**“ oder „**Kündigen**“ für jedes Abo, werden diese Optionen auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere zitierte Nachrichten sind unter „**Frühere Nachrichten**“ eingeklappt. Über „**Thread lesen**“ öffnest du die vollständigen E-Mails.

## Was passiert ist

Während die KI arbeitet, wird über dem Nachrichtenfeld „**Bin dran…**“ angezeigt. Im Chat siehst du außerdem Tipp-Punkte. Wenn sie den Browser verwendet, wird auch ein kleines Bild der Seite angezeigt.

Was bei jedem Durchlauf passiert, wird in einer unaufdringlichen Zeile mitgezählt, zum Beispiel „12 Dinge geprüft“. Öffne sie, um jede Art von Schritt einmal mit der Anzahl zu sehen, zum Beispiel „Browser auf example.com verwendet · 7“. Dabei wird die Website genannt, aber nie die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt über den Tipp-Punkten, zum Beispiel „E-Mail wird gelesen“. Über dem Nachrichtenfeld wird nichts angezeigt.

Wenn die KI anhält, um dich etwas zu fragen, erscheint die Frage ebenfalls in einer unaufdringlichen Zeile, zum Beispiel „Gefragt: Heute oder Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

## Was du fragen kannst

Bevor du etwas schreibst, schlägt der Chat möglicherweise bis zu drei Vorschläge vor, die aus dieser Aufgabe erstellt wurden, zum Beispiel „Stattdessen Dienstag um 10:00 Uhr anbieten“. Wenn du auf einen Vorschlag tippst, erscheint er im Nachrichtenfeld. Du kannst ihn dann senden oder ändern. Wenn kein passender Vorschlag dabei ist, werden keine angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer machen“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Zum Senden verwendest du weiterhin die Schaltflächen der Aufgabe. Der Chat sendet einen Entwurf nie mit derselben Antwort, in der er ihn erstellt hat. Änderungen, die du anforderst und die niemand sonst betreffen, zum Beispiel eine Bereinigung in einem Dokument, werden sofort ausgeführt, ohne dass du noch einmal bestätigen musst. Alles, was über deine Anfrage hinausgeht, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle Schritte erledigt sind.

Wähle neben „**Wartet auf Senden**“ die Option „**Abbrechen**“, um eine genehmigte Nachricht zu stoppen. Sie bleibt als Entwurf bei der Aufgabe. Wähle „**Bearbeiten**“, um sie wieder zu öffnen. Sobald bei der Nachricht „**Wird gesendet…**“ angezeigt wird, kannst du sie hier nicht mehr abbrechen.

Am Computer sendest du mit der Eingabetaste oder mit Strg+Eingabetaste (Cmd+Eingabetaste auf dem Mac). Mit Umschalt+Eingabetaste fügst du eine neue Zeile ein. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel: „Sie sind nicht der CEO“ oder „Sie haben das Unternehmen verlassen“. The Machine korrigiert den Fehler direkt an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine Regel, die sie gelernt hat. Im Chat wird angezeigt, was geändert wurde, zum Beispiel: „Korrigiert: Sams Rolle ist laut E-Mail-Signatur Head of Sales“, mit „**Rückgängig**“. Damit wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Deine anderen Entwürfe, die auf dem falschen Wert beruhen, werden einzeln neu erstellt. In ihrem Chat steht „**Entwurf wird nach einer Korrektur neu erstellt**“. Entwürfe, die du bearbeitet oder genehmigt hast, sowie Nachrichten, die gerade gesendet werden, bleiben unverändert. Die Antwort nennt die jeweilige Anzahl.

Auf einer GBrain-Seite wird nur der eigene Abschnitt von The Machine geändert. Was du dort geschrieben hast, bleibt erhalten. Wenn die Herkunft einer Information nicht klar ist, lernt The Machine stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat das Modell und die Nachdenkstufe an, zum Beispiel „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um es nur für diesen Chat zu ändern. Neue Chats verwenden die Einstellungen unter „**Einstellungen**“ > „**Modell**“ (siehe [Modell](model.md)).

Mit „**Schnell**“ am Ende des Modellmenüs antworten Aufgaben-Chats schneller, etwa zum doppelten Preis oder für die doppelte Menge deines Tarifs. Die Option gilt für Nachrichten, die du sendest, und für „**Ausführen**“ in all deinen Aufgaben-Chats, aber nicht für Hintergrundarbeit. Standardmäßig ist sie ausgeschaltet. Für Modelle, die sie nicht unterstützen, ist sie ausgegraut.

## Antwort stoppen

Während eine Antwort geschrieben wird, wird aus der Senden-Schaltfläche „**Stoppen**“. Damit wird die Antwort sofort beendet und der bis dahin geschriebene Text mit dem Status „**Gestoppt**“ gespeichert. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf „**Erneut versuchen**“.

## Dateien hinzufügen

Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in den Chat. Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie wieder. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden als Bilder an das Modell gesendet.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag entfernt. Du kannst auch bei einer neuen Aufgabe Dateien hinzufügen, über „**Neue Aufgabe**“ (siehe [Aufgabe selbst erstellen](cards.md#make-one-yourself)).
