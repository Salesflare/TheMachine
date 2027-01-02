---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es läuft im Chat der Aufgabe und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c879fb8c2c9be8b5
---
## Gespräch starten

Tippe im Chat einer Aufgabe neben dem Mikrofon auf die Welle und erlaube den Mikrofonzugriff, wenn du dazu aufgefordert wirst. Sobald neben dem Eingabefeld das Mikrofon und **×** angezeigt werden, kannst du wie bei einem Anruf sprechen. The Machine antwortet laut. Sprich einfach darüber, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „markiere das als erledigt“, „stelle es bis morgen um 9 Uhr zurück“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, doch nicht“, um es rückgängig zu machen. „Morgen“ meint den nächsten Tag, auch am Wochenende. The Machine sagt dir, an welchem Tag die Aufgabe wiederkommt. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

Sie hört auf die Sprache der App, die Sprachen, die dein Browser aufführt, und die Sprachen, in denen du Nachrichten schreibst, höchstens drei. Auf einer gehosteten Machine mit der neueren Stimme spricht sie eine Sprache: die unter Spracheingabe festgelegte oder, falls keine festgelegt ist, die der App. Bitte sie um eine andere Sprache, und sie wechselt. Auf Husten, Geräusche und andere Sprachen antwortet sie nicht. Sie erscheinen auch nicht im Transkript.

Während sie etwas nachschlägt, zeigt ein kleines Feld unter dem Roboter an, was sie gerade macht, zum Beispiel „Nachrichten werden durchsucht“. Sobald die Antwort kommt, verschwindet es. Im selben Feld siehst du, wenn sie eine Verbindung herstellt, auf dein Ja wartet oder die Zeit knapp wird.

Der Roboter zeigt es ebenfalls. Er hört zu, während du sprichst, spricht, wenn The Machine antwortet, und liest oder denkt nach, während sie etwas nachschlägt. Er zeigt den Daumen nach oben, wenn er dein Ja gehört hat, hält einen Schraubenschlüssel, während er an einer Aufgabe arbeitet, um die du gebeten hast, und zeigt einen Haken, wenn sie erledigt ist. Er bleibt still stehen, wenn dein Gerät weniger Bewegung verlangt.

Neben dem Eingabefeld kannst du das Mikrofon stummschalten oder mit **×** das Gespräch beenden. Wenn du das Gespräch beendest, während sie mit deinem ChatGPT-Abo noch etwas nachschlägt, erscheint die Antwort im Chat als Text. Verabschiede dich, und sie beendet das Gespräch von selbst. Eine Unterhaltung dauert höchstens 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzumachen.

## Alle deine Aufgaben durchgehen

Öffne im Menü [Chat](main-chat.md#talk-with-it) und tippe im Eingabefeld auf die Welle. The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** eine nach der anderen durch, in der Reihenfolge deiner Liste. Sie sagt dir, sobald eine mit **Wird vorbereitet…** markierte Aufgabe bereit ist.

Alles, was du und The Machine sagen, erscheint im Chat und bleibt dort. Die Aufgabe, um die es geht, wird als Karte mit ihrem Entwurf angezeigt.

Bitte sie, einen Entwurf vorzulesen, zu ändern, zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu gehen. Im Chat der Aufgabe steht nur, dass ihr darüber gesprochen habt. In einer Gesprächspause erwähnt sie neue Aufgaben. Sag „Füge eine Aufgabe zu … hinzu“, um eine hinzuzufügen, ohne den Faden zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail in wenigen Worten und fragt, was damit geschehen soll. Antworte wie einer Person: „alles Spam“, „behalte die zweite“ oder „überspringen“, um sie zu lassen. The Machine liest deine Auswahl vor und speichert sie erst nach einem eindeutigen Ja, zum Beispiel über **Auswahl speichern**. Bis dahin ändert sich an der Aufgabe nichts.

Einen Schritt, den sie nicht per Sprache ausführen kann, etwa „Behalten“ oder „Abbrechen“ bei Abos, eine Anmeldung oder einen Entwurf zum Kopieren, bezeichnet sie als Schritt am Bildschirm und macht weiter. Aufgaben als erledigt zu markieren oder zurückzustellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine schlägt es nach und zeigt es dir. Sie kann vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Sie kann Aufgaben auch verwerfen, umbenennen oder wieder öffnen, einschließlich solcher unter **Erledigt / verworfen**. Bei allem anderen gibt sie die Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

Wenn es um eine deiner Aufgaben geht, wird diese Aufgabe geöffnet. Du kannst jederzeit mit einem vollständigen Satz die Sprache wechseln.

Sie erinnert sich an frühere Gespräche mit dir. Frag „Was hatte ich zum Offsite entschieden?“, und sie sagt es dir und wann du es gesagt hast. Das geht nur über **Sprechen** im Chat.

Du kannst nebenbei andere Seiten öffnen: Die Leiste bleibt unten, und **Chat** bringt dich zurück. Diese Unterhaltung dauert höchstens 30 Minuten. Auf Computern und Android läuft sie im Hintergrund weiter. Auf dem iPhone endet sie, sobald die App nicht mehr angezeigt wird.

Wenn du die Seite neu lädst oder schließt, wird Sprechen beendet. Ist es auf einem anderen Gerät noch geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startest du dieselbe Unterhaltung über **Sprechen** auf dem Hauptbildschirm, die **Sprechen**-Kachel oder die Assistententaste der Uhr per langem Druck (nach den [Sofortantworten](wear-os.md#instant-answers)). Sie geht die Aufgaben unter **Für dich** eine nach der anderen durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „Ausführen“ und „Fehler melden“. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** auswählen, um nur über diese Aufgabe zu sprechen.

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr wiedergegeben oder, falls verbunden, über Bluetooth-Kopfhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf auf dem Bildschirm angesehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Es ist ein eindeutiges Ja nötig. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten auf dem Bildschirm. Die Uhr zeigt **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown der letzten Minute an. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du in der [Wear OS-App](wear-os.md).

## Um Dinge bitten und mit einem Ja senden

Bitte The Machine um etwas, zum Beispiel „schreib eine Antwort, dass Donnerstag passt“. Sie gibt die Bitte so an den Chat der Aufgabe weiter, als hättest du sie eingetippt. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Dinge nachschlagen, etwa die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er gerade arbeitet, und du kannst währenddessen weiterreden. Sobald die Antwort fertig ist, sagt The Machine dir Bescheid und nennt auch die Quelle.

Wenn du einen Entwurf senden möchtest, sag es. The Machine liest ihn vor (an wen er geht, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, etwaiger Dateien und des Textes) und fragt zum Beispiel: „Soll ich diese Antwort per E-Mail an Sam senden?“ Dein Handy kann dabei in deiner Tasche bleiben. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet und sie sagt dir, was gefehlt hat. Fehlt beim zweiten Versuch wieder etwas, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest The Machine ihn erneut vor und fragt wieder nach.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Alles außer einem eindeutigen Ja sendet nichts. Das Ja muss die Frage zum Senden oder zum Ereignis oder Problem beantworten. Ein Ja auf „Soll ich es noch einmal vorlesen?“ bewirkt nichts.
- Einen Entwurf, den du schon gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Dasselbe gilt für andere Schritte einer Aufgabe: Ereignisse hinzufügen, Personen einladen oder ein Linear-Problem ändern. The Machine sagt, was geschehen wird. Ein Ja kann für mehrere Schritte gelten.
- Auf die Frage „Was habe ich gesendet?“ liest The Machine die gesendete Nachricht vor.
- Für Folgendes brauchst du den Bildschirm: den letzten Schritt auf einer Website (ein Formular absenden, eine Buchung vornehmen, bezahlen oder Bedingungen akzeptieren), eine Anmeldung oder die Übergabe an ein Teammitglied. The Machine sagt dir Bescheid, und die Schaltfläche ist auf der Karte. Frag nach dem Grund, und sie erklärt es dir.
- Wenn du Personen mit einer längeren Notiz einlädst oder mehr als sechs Veranstaltungen auf einmal hinzufügst, musst du zuerst alles auf dem Bildschirm prüfen. Danach reicht ein Ja.
- Ereignisse und Probleme lassen sich mit der neuesten Stimme per Sprache erstellen. Ein Ereignis an einem Ort mit eigener Zeitzone wartet auf dem Bildschirm. Alle anderen Zeiten werden in deiner Zeitzone genannt.
- Bei einem Termin oder Issue stellt The Machine eine kurze Frage: Was, wann und wer? Sag in deinen eigenen Worten Ja, sobald klar ist, worum es geht. Fehlt noch eine Angabe, zum Beispiel eine zweite eingeladene Person, fragt sie nur danach. „Ja, aber bis eins“ ändert den Termin zuerst. Kommt ein Ja zweimal nicht an, sagt sie dir, welche Schaltfläche du antippen sollst, und öffnet sie.
- Sag „sende alle fertigen“, und The Machine nennt alle Empfänger in einer Frage. Ein Ja sendet alles.
- Nach einem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“, „warte“ oder „bitte nicht senden“. Im Zweifel wird der Vorgang abgebrochen. Sobald sicher ist, dass er abgebrochen wurde, sagt Sprechen „Abgebrochen“. Andernfalls sagt es dir, dass es zu spät war.
- Wenn der Anruf endet, bevor Sprechen weiß, ob etwas gesendet wurde, sagt The Machine dir Bescheid. Die Aufgabe zeigt den Status an.
- Nach dem Senden sagt Sprechen „Gesendet.“ Die Aufgabe zeigt **Gesendet an** diese Person und nennt die Uhrzeit. Ist etwas fehlgeschlagen, sagt Sprechen warum. Frag jederzeit „Wurde es gesendet?“. The Machine prüft es und rät nie.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie über **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Unter **Einstellungen** > **Allgemein** > **Spracheingabe** kannst du eine **Stimme** auswählen. Tippe auf Wiedergabe, um sie anzuhören. **Cedar** ist die Standardstimme. ChatGPT-eigene Stimmen wie Cove gibt es nur, wenn du [mit deinem ChatGPT-Abo sprichst](talk-live.md#talk-on-your-chatgpt-plan).

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter einer Zeile mit **Live gesprochen**, damit du es später nachlesen kannst.

## Was du brauchst

Auf einer von uns gehosteten Machine funktioniert Live sprechen mit jeder KI. Pro Monat sind 60 Minuten enthalten.

- Beim ersten Mal fragt The Machine, ob deine Stimme an Microsoft Azure übertragen werden darf.
- Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du die verbleibenden Minuten. Wenn noch 10 Minuten übrig sind, sagt Sprechen dir Bescheid.
- Neue Minuten gibt es am 1. Bis dahin kannst du weiterhin das Mikrofon in einem Chat verwenden.
- Mit einem eigenen OpenAI-API-Schlüssel läuft Sprechen weiter über deinen Schlüssel, sobald die enthaltenen Minuten aufgebraucht sind. OpenAI berechnet die Nutzung pro Minute, und die Leiste zeigt das an.

Auf deinem eigenen Computer braucht deine Machine eines davon:

- Eine ChatGPT-Anmeldung: in Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute, und die Leiste zeigt das an. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Nach einem Neustart oder einer neuen Anmeldung kann es ein bis zwei Minuten dauern, bis sie wieder erscheint. Dein Audio geht direkt vom Browser an OpenAI oder für die enthaltenen Minuten an Microsoft Azure.

## Sprechen mit deinem ChatGPT-Abo

Auf deinem eigenen Computer kann die Stimme in [Chat](main-chat.md#talk-with-it) mit deinem kostenpflichtigen ChatGPT-Abo über Codex von OpenAI laufen, ohne Gebühren pro Minute.

1. Tippe auf die Welle. Beim ersten Mal tippe auf **Herunterladen** (etwa 100 MB).
2. Tippe auf **Sprachchat starten** oder auf **ChatGPT öffnen**, falls du dort noch nicht bei Codex angemeldet bist.

ChatGPT spricht mit der Stimme, die du dort ausgewählt hast, zum Beispiel Cove. Um sie zu ändern, öffne ChatGPT und gehe in den Einstellungen zu **Stimme**. Beim nächsten Gespräch wird die neue Stimme verwendet. Eine Antwort dauert ein paar Sekunden länger als mit einem OpenAI-Schlüssel. Wenn dein Abo keine Gesprächszeit mehr übrig hat, sagt ChatGPT Bescheid. Tippen funktioniert weiterhin.

## In der Claude-App sprechen

Wenn du nur Claude hast, kannst du mit verbundener The Machine in der Claude-App sprechen. Weitere Informationen findest du unter [Mit The Machine in der Claude-App sprechen](ai-connections.md#talk-to-it-in-the-claude-app).

## Wenn es nicht funktioniert

- **Das Mikrofon ist blockiert**: Erlaube den Mikrofonzugriff für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in den Computereinstellungen, wenn du die Desktop-App verwendest. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es von einer anderen App verwendet. Schließe diese App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Prüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Sprechen wurde von selbst beendet**: Der Sprachdienst hat den Anruf beendet. Das passiert manchmal bei harmlosen Wörtern. Meistens läuft Sprechen nach einem Moment bei derselben Aufgabe weiter. Ein Entwurf, den The Machine gerade vorgelesen hat, wartet auf dem Bildschirm darauf, gesendet zu werden. Wenn es nicht weitergehen kann, hörst du zwei kurze Töne. Sprechen sagt dir, ob noch etwas gesendet wird. Starte erneut, um weiterzumachen.
- **Sprechen erfordert ein kostenpflichtiges ChatGPT-Abo**: OpenAI bietet diese Stimme nicht im kostenlosen Abo an. Tippen funktioniert weiterhin.
- **Sprachchat über Codex funktioniert gerade nicht**: Möglicherweise hat OpenAI etwas geändert. Tippen funktioniert weiterhin. Ein Update von The Machine kann die Funktion wiederherstellen.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Prüfe dein Mikrofon oder schreib im Chat.
