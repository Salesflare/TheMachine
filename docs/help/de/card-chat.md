---
title: Aufgaben-Chat
area: cards
summary: Stell Fragen zu einer Aufgabe oder ändere ihren Entwurf im Chat, der zu dieser Aufgabe gehört.
covers: card-chat
code: dashboard.html, assistant.py, machine/chat_files.py, machine/learning/corrections.py
order: 4
translated: 2f93b2d5ac14559e
---
## Öffnen

Tippe bei der Aufgabe auf **Chat** oder wähle sie in der Liste in der Seitenleiste aus. Wenn du auf den Titel tippst oder klickst, kannst du ihn bearbeiten.

Bei einer Aufgabe mit einer Auswahl pro Eintrag, etwa **Behalten** oder **Kündigen** für jedes Abo, werden diese Optionen auch im Chat angezeigt.

## E-Mails im Chat

Jede E-Mail zeigt nur, was neu ist. Frühere zitierte Nachrichten sind unter **Frühere Nachrichten** eingeklappt. Mit **Thread lesen** öffnest du die E-Mails vollständig.

## Was die KI gemacht hat

Während die KI arbeitet, werden im Chat Schreibpunkte angezeigt. Neben **Senden** erscheint **Stoppen**, oder **Stoppen** ersetzt die Schaltfläche, bis du zu schreiben beginnst. Dauert die Antwort länger, siehst du neben den Punkten, wie lange es schon dauert und warum die KI wartet. Wenn sie den Browser verwendet, wird auch eine kleine Vorschau der Seite angezeigt.

Was bei jedem Durchlauf passiert, erscheint als unauffällige Zeile mit einer fortlaufenden Anzahl, etwa „12 Dinge geprüft“. Öffne die Zeile, um jede Art von Schritt einmal samt Anzahl zu sehen: „Browser auf example.com verwendet · 7“. Dabei wird nur die Website genannt, nie die Adresse, ein Befehl oder eine Datei.

Bei Claude Code werden die Schritte während der Arbeit nicht im Chat angezeigt. Stattdessen erscheint der letzte Schritt neben den Schreibpunkten, zum Beispiel „E-Mail wird gelesen“.

Wenn die KI anhält, um dich etwas zu fragen, erscheint die Frage ebenfalls als unauffällige Zeile, etwa „Gefragt: Heute oder am Montag senden?“. Deine Nachricht darunter zeigt nur deine Antwort.

Mehrere Zurückstellungen hintereinander aus Todoist, TickTick, Microsoft To Do oder Google Tasks erscheinen im Chat als eine Zeile. Öffne sie, um den Zeitpunkt und die Quelle jeder einzelnen Zurückstellung zu sehen.

## Was du fragen kannst

Bevor du schreibst, schlägt der Chat möglicherweise bis zu drei Vorschläge vor, die sich aus dieser Aufgabe ergeben, etwa „Stattdessen Dienstag um 10:00 Uhr vorschlagen“. Wenn du einen Vorschlag antippst, erscheint er im Nachrichtenfeld. Dort kannst du ihn senden oder ändern. Wenn nichts Bestimmtes passt, werden keine Vorschläge angezeigt.

- Zum Thread, zu den Personen oder zum Hintergrund: „Was haben sie letztes Mal gefragt?“
- Um den Entwurf zu ändern: „Kürzer formulieren“ oder „Das neue Datum erwähnen“.

Eine Frage wird beantwortet, ohne den Entwurf zu ändern. Die Antwort kommt in der Sprache, in der du schreibst, auch wenn dein Dashboard auf eine andere Sprache eingestellt ist. Schon wenige Wörter können reichen, damit die Antwort in der Sprache deines Dashboards erscheint.

Wenn du die Aufgabe zurückstellst, umbenennst oder daraus eine Routine machst, bleibt der Entwurf ebenfalls unverändert. Er bleibt bestehen, bis du ihn sendest, sagst, dass du ihn nicht möchtest, oder die Aufgabe erledigt ist. Wenn zwei Entwürfe bereit sind, bleibt der andere erhalten, wenn du einen davon änderst, es sei denn, du bittest darum, ihn zu überspringen.

Das Senden erfolgt über die Schaltflächen der Aufgabe: Der Chat sendet einen Entwurf nie in derselben Antwort, in der er ihn erstellt hat. Eine gewünschte Änderung, die niemand anderem zugänglich wird, etwa eine Bereinigung in einem Dokument, wird sofort umgesetzt, ohne zusätzliche Bestätigung. Alles, was über deine Bitte hinausgeht, wartet auf dein OK. Eine Aufgabe mit mehreren Schritten bleibt offen, bis alle Schritte erledigt sind.

Wenn deine Machine bereits über dasselbe Konto auf dieselbe E-Mail an dieselben Personen geantwortet hat, einschließlich Cc und Bcc, wird **Bereits beantwortet** mit dem Zeitpunkt angezeigt. Öffne den Link, um die frühere Aufgabe zu prüfen. Du kannst trotzdem eine Nachfassnachricht senden. Ein übereinstimmender Betreff allein löst diesen Hinweis nie aus.

Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um eine freigegebene Nachricht zu stoppen. Sie bleibt als Entwurf bei der Aufgabe. Wähle **Bearbeiten**, um sie wieder zu öffnen. Sobald bei der Nachricht **Wird gesendet…** angezeigt wird, ist es hier zu spät, sie abzubrechen.

Wenn du auf einen Outlook-Thread antwortest und ihn zurückstellst, zeigt die Aufgabe **Wird gesendet…** und **Prüfe, ob es rausging…** an, während Outlook die Antwort bestätigt. Währenddessen kann die Antwort nicht bearbeitet werden. Kann Outlook sie nicht bestätigen, wird der Thread nicht zurückgestellt. Prüfe Outlook, bevor du erneut sendest.

Am Computer sendest du mit Enter oder Ctrl+Enter (Cmd+Enter auf einem Mac). Mit Shift+Enter beginnst du eine neue Zeile. Auf dem Handy verwendest du die Senden-Schaltfläche.

## Wenn etwas nicht stimmt

Sag es im Chat, zum Beispiel „Die Person ist nicht CEO“ oder „Die Person hat das Unternehmen verlassen“. The Machine korrigiert die Angabe an der Quelle: eine Rolle, ein Unternehmen, einen Titel, die Phase eines Projekts, das Projekt der Aufgabe oder eine erlernte Regel. Im Chat wird angezeigt, was sich geändert hat, etwa „Korrigiert: Sams Rolle ist laut E-Mail-Signatur Head of Sales“, zusammen mit **Rückgängig**. Damit wird der alte Wert wiederhergestellt, sofern er sich nicht inzwischen geändert hat.

Andere Entwürfe, die auf dem falschen Wert basieren, werden nacheinander neu erstellt. In ihrem Chat steht **Entwurf wird nach einer Korrektur neu erstellt**. Entwürfe, die du bearbeitet oder freigegeben hast, und solche, die gerade gesendet werden, bleiben unverändert. In der Antwort steht, wie viele es jeweils sind.

Auf einer GBrain-Seite werden nur die eigenen Abschnitte von The Machine geändert. Was du dort geschrieben hast, bleibt unverändert. Wenn sich nicht feststellen lässt, woher etwas stammt, lernt die KI stattdessen aus deiner Notiz.

## Modell und Nachdenken

Unter dem Nachrichtenfeld zeigt der Chat sein Modell und die Nachdenkstufe an, etwa „GPT-6.2 Sol“ und „Wenig Nachdenken“. Tippe auf eines davon, um es nur für diesen Chat zu ändern. Neue Chats verwenden die Auswahl unter **Einstellungen**, **Modell** (siehe [Modell](model.md)).

**Schnell** am Ende des Modellmenüs lässt Aufgaben-Chats schneller antworten, kostet aber ungefähr doppelt so viel (oder doppelt so viel von deinem Kontingent). Die Option gilt für deine Nachrichten und **Ausführen** in allen Aufgaben-Chats, nie für Hintergrundarbeit. Sie ist standardmäßig deaktiviert und bei Modellen, die sie nicht unterstützen, ausgegraut.

## Eine Antwort stoppen

Während die KI eine Antwort schreibt, erscheint **Stoppen** neben der Schaltfläche **Senden** oder an ihrer Stelle, bis du zu schreiben beginnst. Damit wird die Antwort sofort gestoppt. Der bisherige Text bleibt mit der Markierung **Gestoppt** erhalten. Eine noch nicht gelesene Nachricht bleibt stehen und wird mit der nächsten mitgeschickt. Schreib eine neue Nachricht, um fortzufahren, oder tippe auf **Erneut versuchen**.

Wenn der KI-Dienst überlastet ist oder kurzzeitig nicht reagiert, erklärt der Chat warum und macht von selbst weiter. Du kannst trotzdem auf **Stoppen** tippen, wenn die KI nicht fortfahren soll.

## Während die KI arbeitet, noch etwas ergänzen

Fällt dir noch etwas ein, während deine Machine an der Aufgabe arbeitet? Schreib es in den Chat und sende es ab, zum Beispiel: „Nur Personen, die vor März anfangen können“. Mit GPT-6.1 Terra und GPT-6.2 Sol fängt die KI nicht von vorn an: Sie liest deine Nachricht vor dem nächsten Schritt und macht mit dem bisherigen Stand weiter.

Bis dahin bleibt deine Nachricht unten im Chat stehen. Darunter steht **Noch nicht gelesen**. Du kannst mehrere Nachrichten senden: Die KI liest sie der Reihe nach. Wenn sie gerade erst fertig geworden ist, macht sie von selbst mit deiner Nachricht weiter.

Bei jeder anderen KI, etwa Claude oder GPT-6 Luna, sowie während OpenClaw die Aufgabe erledigt, unterbricht deine Nachricht die Arbeit. Die KI fängt sofort von vorn an und berücksichtigt dabei deine Nachricht und alles, was sie bereits herausgefunden hat.

Eine Nachricht gilt nie als Zustimmung zum Senden. Wird ein Entwurf dadurch geändert, wartet er erneut auf dein OK. Wenn bereits etwas gesendet wurde, sagt dir der Chat Bescheid.

## Dateien hinzufügen

Am Computer kannst du auf die Büroklammer klicken, einen Screenshot einfügen oder Dateien in den Chat ziehen. Auf einem Handy oder Tablet tippst du neben dem Nachrichtenfeld auf **+**:

- **Kamera** öffnet die Kamera in der App. Nimm ein oder mehrere Fotos auf und tippe dann auf das Häkchen. Wenn sich die Kamera dort nicht öffnen lässt, wird stattdessen die Kamera deines Handys geöffnet.
- **Fotos** öffnet deine Bilder.
- **Dateien** öffnet eine beliebige Datei.

Jede Datei wird über dem Nachrichtenfeld angezeigt. Mit × entfernst du sie. Es wird nichts gesendet, bis du die Nachricht sendest. Eine Nachricht kann auch nur aus Dateien bestehen.

- Bilder (PNG, JPEG, GIF, WebP) mit bis zu 5 MB werden dem Modell als Bilder übergeben.
- PDFs, Textdateien, Tabellen (CSV) und Office-Dateien mit bis zu 10 MB: The Machine liest sie und kann sie an einen Entwurf anhängen.
- Bis zu 5 Dateien pro Nachricht.

Dateien bleiben auf deiner Machine und sind wie deine Nachrichten verschlüsselt. Dateien, die du hinzufügst, aber nie sendest, werden nach einem Tag gelöscht. Auch eine neue Aufgabe kann Dateien enthalten. Füge sie über **Neue Aufgabe** hinzu (siehe [Eine Aufgabe selbst erstellen](cards.md#make-one-yourself)).
