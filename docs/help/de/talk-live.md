---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: b71a90ec653e27e0
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Mikrofonzugriff, falls du gefragt wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, doch nicht“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Husten, Geräusche und andere Sprachen lösen keine Antwort aus und erscheinen nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert höchstens 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzumachen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben noch warten, und geht die Aufgaben unter **Für dich** nacheinander durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen, zu ändern, zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu wechseln. Was du über eine Aufgabe sagst, landet in ihrem Chat. Bei einer Gesprächspause nennt The Machine neue Aufgaben. Sag „füge eine Aufgabe hinzu …“, um eine hinzuzufügen, ohne deine Stelle zu verlieren.

Bei einer Aufräumaktion für Spam oder Newsletter nennt The Machine jede E-Mail in wenigen Worten und fragt, was damit geschehen soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, um sie zu überspringen. The Machine liest deine Auswahl vor und speichert sie erst, wenn du eindeutig zustimmst, zum Beispiel mit **Auswahl speichern**. Vorher ändert sich nichts.

Bei einem Schritt, den The Machine nicht per Sprache ausführen kann, etwa „Behalten“ oder „Abbrechen“ bei Abos, einer Anmeldung oder einem Entwurf zum Kopieren, sagt sie dir, dass du dafür den Bildschirm brauchst, und macht weiter. Als erledigt markieren und zurückstellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt es dir. Sie kann vorlesen, was direkt vor und nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allem anderen übergibt sie die Frage an den Chat einer neuen Aufgabe und sagt dir Bescheid, wenn die Antwort da ist.

The Machine merkt sich deine früheren Gespräche mit ihr. Frag „Was habe ich zum Offsite entschieden?“, und sie sagt dir, was du entschieden hast und wann. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst derweil andere Seiten öffnen: Die Leiste bleibt unten stehen, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone endet es, sobald die App nicht mehr auf dem Bildschirm zu sehen ist.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startest du das vollständige Sprechen aus der Seitenleiste über **Sprechen** auf dem Hauptbildschirm, die **Sprechen**-Kachel oder die Assistant-Taste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers), die per langem Drücken aufgerufen werden). The Machine geht dann nacheinander die Aufgaben unter **Für dich** durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „ausführen“ und „Fehler melden“. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** auswählen, um nur diese Aufgabe durchzusprechen.

Für den Ton verwendet The Machine das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Kopfhörer. Die Live-Sitzung läuft in der App auf dem gekoppelten Handy. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf auf dem Bildschirm angesehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, Betreffzeilen, Dateien und Texte. Eine eindeutige Zustimmung ist erforderlich. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten auf dem Bildschirm. Auf der Uhr siehst du **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown für die letzte Minute. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App für deine Uhr](wear-os.md).

## Etwas anfragen und nach Zustimmung senden

Bitte The Machine um etwas, zum Beispiel: „Schreib eine Antwort, dass Donnerstag passt.“ The Machine gibt die Anfrage so an den Chat der Aufgabe weiter, als hättest du sie eingetippt. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch etwas nachschlagen, etwa die Öffnungszeiten eines Geschäfts. The Machine zeigt dir, dass sie gerade sucht, und du kannst währenddessen weitersprechen. Sobald die Antwort da ist, sagt sie dir Bescheid und nennt die Quelle.

Wenn du einen Entwurf senden möchtest, sag es. The Machine liest ihn vor, einschließlich der Empfänger, aller Cc- und Bcc-Empfänger, des Betreffs, aller Dateien und des Texts, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Stimme eindeutig zu, zum Beispiel mit „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Falls sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet. The Machine sagt dir, was sie übersehen hat. Wird etwas zweimal übersehen, wartet der Entwurf auf dem Bildschirm. Wenn sich der Entwurf ändert, liest The Machine ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (über 4.000 Zeichen oder an mehr als 20 Personen), wartet auf dem Bildschirm. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Sag „alle bereiten Entwürfe senden“, und The Machine nennt alle Empfänger in einer Frage. Mit einer Zustimmung werden alle gesendet.
- Nach deiner Zustimmung zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ In der Aufgabe wird **Gesendet an** mit der Person und der Uhrzeit angezeigt. Wenn das Senden fehlschlägt, sagt Sprechen dir warum. Frag jederzeit „Wurde es gesendet?“: The Machine prüft es und rät nie.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie mit **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle in **Einstellungen** unter **Allgemein** und **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesprochene erscheint im Chat der Aufgabe unter dem Eintrag **Live gesprochen**, damit du es später noch einmal lesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig ausgeschaltet) ist die Ausnahme: Dabei übst du mit einer simulierten Gegenseite. Es wird nichts gespeichert. The Machine kann dabei nichts nachschlagen oder senden ([Kalender](calendar.md)).

## Was du brauchst

Für Live-Gespräche wird die Stimme von OpenAI verwendet. Deine Machine braucht dafür eine der folgenden Möglichkeiten:

- Eine ChatGPT-Anmeldung: in den Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute, und die Leiste zeigt das an. Wenn beides verfügbar ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Der Ton wird direkt von deinem Browser an OpenAI übertragen.

## Wenn es nicht funktioniert

- **Das Mikrofon ist blockiert**: Erlaube den Mikrofonzugriff für diese Website in den Einstellungen deines Browsers.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Eine andere App verwendet es möglicherweise. Schließe die App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Sprechen hat zu lange zum Starten gebraucht** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder tippe deine Nachricht in den Chat.
