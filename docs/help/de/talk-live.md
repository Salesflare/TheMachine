---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es läuft im Chat der Aufgabe und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 30b3d0a0ded33ef8
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Mikrofonzugriff, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

Sie kennt diese Aufgabe: ihre Nachrichten, den Entwurf und den Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

Sie hört in der App-Sprache und in den Sprachen, die dein Browser auflistet. Auf Husten, Geräusche und andere Sprachen antwortet sie nicht; sie erscheinen auch nicht im Transkript.

Die Leiste enthält **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht sie unter **Für dich** eine nach der anderen durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine mit **Wird vorbereitet…** markierte Aufgabe bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, mit ihrem Entwurf und **Chat öffnen**.

Bitte sie, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten zu wechseln. Was du über eine Aufgabe sagst, wird in ihren Chat geschrieben. Bei einer Pause weist sie dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu: …“, um eine hinzuzufügen, ohne deine Stelle zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt sie jede E-Mail in wenigen Worten und fragt, was sie tun soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, um sie unverändert zu lassen. Sie liest deine Auswahl vor und speichert sie erst nach einem eindeutigen Ja, zum Beispiel über **Auswahl speichern**. Vorher ändert sich nichts.

Bei einem Schritt, den sie nicht per Sprache ausführen kann, etwa „Behalten“ oder „Abbrechen“ bei Abos, einer Anmeldung oder einem Entwurf zum Kopieren, sagt sie, dass du dafür den Bildschirm brauchst, und macht weiter. Als erledigt markieren und zurückstellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen, und sie sucht danach und zeigt es dir. Sie kann vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Sie kann Aufgaben auch verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allem anderen leitet sie deine Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

Sie erinnert sich an deine früheren Gespräche mit ihr. Frag „Was hatte ich zum Offsite beschlossen?“, und sie sagt es dir und auch, wann du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone stoppt es, sobald die App nicht mehr angezeigt wird.

Wenn du die Seite neu lädst oder schließt, endet das Gespräch. Ist es auf einem anderen Gerät noch geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, die Kachel **Sprechen** oder die Assistant-Taste der Uhr, wenn du sie gedrückt hältst (nach den [Sofortantworten](wear-os.md#instant-answers)), das vollständige Sprechen aus der Seitenleiste. Dabei geht sie die Aufgaben unter **Für dich** nacheinander durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „ausführen“ und „Fehler melden“. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe zu besprechen.

Der Ton läuft über das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, über Bluetooth-Ohrhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf, den du auf dem Bildschirm angesehen hast. Um selbst einen zu lesen, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc, Bcc, Betreffzeilen, Dateien und Texte. Eine eindeutige Zustimmung ist nötig. **Rückgängig** zeigt auf dem Uhrenbildschirm einen Countdown an und funktioniert auch per Sprache. Zu lange Entwürfe warten auf dem Bildschirm. Die Uhr zeigt **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown der letzten Minute an. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Infos findest du unter [Wear OS-App](wear-os.md).

## Bitte um etwas und stimme dem Senden zu

Bitte um etwas, zum Beispiel „schreib eine Antwort, dass Donnerstag passt“, und The Machine gibt es an den Chat der Aufgabe weiter, als hättest du es selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Dinge nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er gerade sucht, während du weiterreden kannst. Sobald die Antwort bereit ist, sagt The Machine sie dir und auch, woher sie stammt.

Sag, wenn du einen Entwurf senden möchtest. The Machine liest ihn vor, einschließlich der Empfänger, aller Cc und Bcc, des Betreffs, aller Dateien und des Textes, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Dein Handy kann dabei in der Tasche bleiben. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- Sie sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc oder Bcc, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet und sie sagt dir, was fehlt. Fehlt zweimal etwas, wartet der Entwurf auf dem Bildschirm auf dich. Wenn sich der Entwurf ändert, liest sie ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne ein eindeutiges Ja wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest sie nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“.
- Dasselbe gilt für andere Schritte einer Aufgabe, etwa Termine hinzufügen, Personen einladen oder ein Linear-Issue ändern. Sprechen sagt dir, was passiert. Ein Ja kann für mehrere Schritte gelten.
- Bei „Was habe ich gesendet?“ liest sie die gesendete Nachricht vor.
- Für einige Dinge brauchst du weiterhin den Bildschirm, etwa für eine Anmeldung, das Absenden eines Formulars oder die Übergabe an ein Teammitglied. Sprechen sagt dir das vorher, und die Schaltfläche ist auf der Karte.
- Sag „sende alle, die bereit sind“, und sie nennt alle in einer Frage. Ein Ja sendet sie alle.
- Nach einem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ und die Aufgabe zeigt **Gesendet an** und die betreffende Person mit der Uhrzeit. Wenn der Versand fehlgeschlagen ist, sagt Sprechen dir warum. Frag jederzeit „Wurde es gesendet?“: Sie prüft es, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, so wie bei **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle in **Einstellungen** unter **Allgemein** bei **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte wird im Chat der Aufgabe unter einer Zeile mit **Live gesprochen** gespeichert, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert) ist die Ausnahme: Dabei wird ein Gespräch mit einer simulierten Gegenseite geübt. Es wird nichts gespeichert, und es kann nichts nachgeschlagen oder gesendet werden ([Kalender](calendar.md)).

## Was du brauchst

Für Live-Gespräche wird die Stimme von OpenAI verwendet. Deine Machine braucht daher eine dieser Optionen:

- Eine ChatGPT-Anmeldung: in den Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute, und die Leiste weist darauf hin. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live-Gespräche bereit sind. Ohne OpenAI wird die Welle nicht angezeigt. Deine Audiodaten gehen direkt von deinem Browser an OpenAI.

## Wenn es nicht funktioniert

- **Das Mikrofon ist blockiert**: Erlaube den Mikrofonzugriff für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es von einer anderen App verwendet. Schließe diese App und versuche es erneut.
- **Das Live-Gespräch konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es erneut.
- **Das Gespräch konnte nicht rechtzeitig starten** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute erneut.
- **Die Verbindung zum Live-Gespräch wurde unterbrochen**: Starte es erneut. Das Gesagte bleibt im Chat.
- Wenn sie sagt, dass sie dich nicht versteht, überprüfe dein Mikrofon oder schreibe im Chat.
