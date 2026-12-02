---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 42f5b9dd6bfcfcf7
---
## Gespräch beginnen

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff auf das Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, kannst du wie bei einem Anruf sprechen. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

Sie kennt diese Aufgabe: ihre Nachrichten, den Entwurf und den Chat. Außerdem kann sie deine anderen Aufgaben durchsuchen. Sag „Markiere das als erledigt“, „Stell es bis morgen um 9 Uhr zurück“ oder „Nicht nötig“, und sie führt es aus. Sag direkt danach „Nein, nicht das“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

Sie hört auf die Sprache der App und die Sprachen, die in deinem Browser aufgeführt sind. Husten, Geräusche und andere Sprachen werden nicht beantwortet und erscheinen nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert höchstens 10 Minuten. In der letzten Minute läuft ein Countdown. Starte ein neues Gespräch, um weiterzumachen.

## Alle deine Aufgaben durchgehen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** nacheinander durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, sobald eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Für **Sprechen** gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte sie, einen Entwurf vorzulesen, zu ändern, zurückzustellen, als erledigt zu markieren oder mit der nächsten Aufgabe weiterzumachen. Was du über eine Aufgabe sagst, erscheint in ihrem Chat. In einer Gesprächspause weist sie dich auf neue Aufgaben hin. Sag „Füge eine Aufgabe hinzu …“, um eine hinzuzufügen, ohne deine Stelle zu verlieren.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann die Nachrichten direkt vor und nach einer Nachricht vorlesen oder Nachrichten nach Absender und Zeitpunkt auflisten. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allem anderen leitet sie deine Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

Sie erinnert sich an deine früheren Gespräche mit ihr. Frag zum Beispiel „Was hatte ich zum Offsite entschieden?“, und sie sagt dir, was du entschieden hast und wann. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen auch andere Seiten öffnen. Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, sobald die App nicht mehr angezeigt wird.

## Dinge anfragen und erst nach Zustimmung senden

Bitte um etwas, zum Beispiel: „Schreib eine Antwort, dass Donnerstag passt.“ The Machine leitet deine Anfrage so an den Chat der Aufgabe weiter, als hättest du sie selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er gerade arbeitet, und du kannst währenddessen weitersprechen. Sobald die Antwort fertig ist, sagt The Machine dir Bescheid und zeigt, wo sie die Information gefunden hat.

Wenn du einen Entwurf senden möchtest, sag es einfach. The Machine liest ihn vor, einschließlich Empfänger, aller Cc- und Bcc-Empfänger, Betreff, Dateien und Text, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn du dein Handy in der Tasche hast. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Falls sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet. Sie sagt dir, was gefehlt hat. Wenn beim zweiten Versuch wieder etwas fehlt, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest sie ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist, wartet auf dem Bildschirm auf dich. Das gilt bei mehr als 4.000 Zeichen oder mehr als 20 Personen. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest sie nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Sag „Sende alle fertigen“, und sie nennt alle Empfänger in einer Frage. Ein Ja reicht, um alles zu senden.
- Nach deiner Zustimmung zeigt **Sprechen** **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „Rückgängig“ oder „Warte“.
- Nach dem Senden sagt **Sprechen** „Gesendet.“ und bei der Aufgabe wird **Gesendet an** die jeweilige Person samt Uhrzeit angezeigt. Falls das Senden fehlschlägt, sagt **Sprechen** dir warum. Frag jederzeit „Wurde es gesendet?“. The Machine prüft es nach, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „Führ es aus“, um The Machine mit der Aufgabe zu starten, so wie mit **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle unter **Einstellungen** > **Allgemein** > **Spracheingabe** eine **Stimme** aus und tippe auf „Wiedergabe“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte wird im Chat der Aufgabe unter der Zeile **Live gesprochen** gespeichert, damit du es später nachlesen kannst.

## Das brauchst du

Live sprechen nutzt die Stimme von OpenAI. Deine Machine benötigt daher eine der folgenden Möglichkeiten:

- Eine ChatGPT-Anmeldung: in den entsprechenden Tarifen enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. Die Leiste zeigt das an. Wenn beides verfügbar ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Deine Audiodaten werden direkt von deinem Browser an OpenAI gesendet.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Einstellungen deines Browsers.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf dem Mac: Systemeinstellungen > Datenschutz & Sicherheit > Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise verwendet eine andere App das Mikrofon. Schließe diese App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Prüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Live sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte es noch einmal. Das Gesagte bleibt im Chat.
- Wenn The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder gib deine Nachricht im Chat ein.
