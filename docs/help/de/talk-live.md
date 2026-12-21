---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt. Ein Entwurf wird erst gesendet, wenn du zustimmst.
covers: talk-live
code: talk_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 6c7c88a4d73e144d
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Mikrofonzugriff, wenn du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „Markiere diese Aufgabe als erledigt“, „Stell sie bis morgen um 9 Uhr zurück“ oder „Nicht nötig“, und sie führt es aus. Sag direkt danach „Nein, nicht das“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die dein Browser auflistet. Husten, Geräusche und andere Sprachen bleiben unbeantwortet und werden nicht transkribiert.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Alle Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** nacheinander durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine Aufgabe mit **Wird vorbereitet…** bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen, zu ändern oder zurückzustellen, eine Aufgabe als erledigt zu markieren oder zur nächsten zu wechseln. Was du über eine Aufgabe sagst, erscheint in ihrem Chat. In einer Gesprächspause weist The Machine auf neue Aufgaben hin. Sag „Füge eine Aufgabe hinzu …“, um eine Aufgabe hinzuzufügen, ohne deinen Platz zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail in wenigen Worten und fragt, was damit geschehen soll. Antworte ganz normal, zum Beispiel „Alles Spam“, „Die zweite behalten“ oder „Überspringen“, um sie unverändert zu lassen. The Machine liest deine Auswahl vor und speichert sie erst nach einer eindeutigen Zustimmung, zum Beispiel über **Auswahl speichern**. Vorher wird nichts geändert.

Wenn ein Schritt nicht per Sprache möglich ist, etwa **Behalten** oder **Abbrechen** bei Abos, eine Anmeldung oder ein Entwurf zum Kopieren, sagt The Machine, dass du dafür zum Bildschirm wechseln musst, und fährt fort. Aufgaben lassen sich weiterhin als erledigt markieren und zurückstellen.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch Aufgaben unter **Erledigt / verworfen**. Bei allen anderen Fragen übergibt sie die Frage an den Chat einer neuen Aufgabe und sagt dir die Antwort.

The Machine merkt sich frühere Gespräche mit dir. Frag zum Beispiel „Was hatte ich zum Offsite beschlossen?“, und sie sagt es dir und wann du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Währenddessen kannst du andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, sobald die App nicht mehr auf dem Bildschirm zu sehen ist.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, die Kachel **Sprechen** oder die Assistant-Taste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers)) das vollständige Sprechen über die Seitenleiste. Dabei geht The Machine die Aufgaben unter **Für dich** nacheinander durch und bearbeitet Entwürfe, Nachschlagefragen, frühere Gespräche, „Ausführen“ und „Fehler melden“. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe durchzugehen.

Für den Ton werden Mikrofon und Lautsprecher der Uhr verwendet. Wenn Bluetooth-Kopfhörer verbunden sind, kommen diese zum Einsatz. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Ein Gespräch über die Uhr zählt nicht als Entwurf, den du auf dem Bildschirm angesehen hast. Um einen Entwurf selbst zu lesen, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, mit allen Cc, Bcc, Betreffzeilen, Dateien und Texten. Eine eindeutige Zustimmung ist erforderlich. **Rückgängig** zeigt auf dem Bildschirm der Uhr einen Countdown an und funktioniert auch per Sprache. Zu lange Entwürfe warten auf dem Bildschirm. Die Uhr zeigt **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown der letzten Minute an. Das Gespräch läuft auch bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App für die Uhr](wear-os.md).

## Fragen stellen und mit Zustimmung senden

Bitte The Machine um etwas, zum Beispiel „Schreib eine Antwort, dass Donnerstag passt“, und sie gibt deine Bitte so an den Chat der Aufgabe weiter, als hättest du sie dort eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, etwa die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie gerade sucht, und du kannst währenddessen weiterreden. Sobald die Antwort vorliegt, nennt The Machine das Ergebnis und die Quelle.

Sag, wenn du einen Entwurf senden möchtest. The Machine liest ihn vor und nennt dabei, an wen er geht, alle Cc und Bcc, den Betreff, mögliche Dateien und den Text. Dann fragt sie zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, Cc oder Bcc, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet. The Machine sagt dir, was gefehlt hat. Wenn etwas zweimal fehlt, wartet der Entwurf auf dich auf dem Bildschirm. Ändert sich der Entwurf, liest The Machine ihn erneut vor und fragt noch einmal.
- Entwürfe, die zu lang zum Vorlesen sind (mehr als 4.000 Zeichen oder mehr als 20 Personen), warten auf dich auf dem Bildschirm. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Sag „Sende alle bereiten Entwürfe“, und The Machine nennt alle Empfänger in einer Frage. Mit einer Zustimmung werden alle gesendet.
- Nach deiner Zustimmung zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „Rückgängig“ oder „Warte“.
- Nach dem Senden sagt Sprechen „Gesendet“. Bei der Aufgabe wird für diese Person **Gesendet an** mit der Uhrzeit angezeigt. Wenn das Senden fehlschlägt, sagt Sprechen warum. Frag jederzeit „Wurde es gesendet?“. The Machine prüft es und rät nicht.

Du kannst auch auf **Freigeben** tippen.

Sag „Ausführen“, um The Machine mit der Aufgabe zu starten, wie über **Ausführen**. Sag „Fehler melden“, um einen Fehler zu melden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle unter **Einstellungen** und **Allgemein** bei **Spracheingabe** eine **Stimme** aus und tippe auf „Wiedergabe“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Stimme Cove von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesprochene erscheint im Chat der Aufgabe unter der Zeile **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert) ist die Ausnahme: Dabei übst du mit einer simulierten Gegenseite. Es wird nichts gespeichert, nichts nachgeschlagen und nichts gesendet ([Kalender](calendar.md)).

## Voraussetzungen

Für Live sprechen wird die Stimme von OpenAI verwendet. Deine Machine braucht daher eines davon:

- Eine ChatGPT-Anmeldung: in den entsprechenden Tarifen enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute, und die Leiste weist dich darauf hin. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Der Ton wird direkt von deinem Browser an OpenAI übertragen.

## Wenn etwas nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine deaktiviert**: Aktiviere es in den Einstellungen deines Computers. Auf dem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es gerade von einer anderen App verwendet. Schließe diese App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Das Gesagte bleibt im Chat.
- Wenn The Machine sagt, dass sie dich nicht versteht, überprüfe dein Mikrofon oder schreib im Chat.
