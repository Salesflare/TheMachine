---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, nachdem du zugestimmt hast.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: bd93e33210c14fbd
---
## Ein Gespräch beginnen

Tippe im Chat einer Aufgabe neben dem Mikrofon auf die Welle und erlaube den Mikrofonzugriff, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, den Entwurf und den Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Die Zeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und die Sprachen, die dein Browser auflistet. Husten, Geräusche und andere Sprachen erhalten keine Antwort und erscheinen nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die unter **Für dich** eine nach der anderen durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, sobald eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten zu gehen. Was du über eine Aufgabe sagst, landet in ihrem Chat. Bei einer Pause weist sie dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu …“, um eine neue hinzuzufügen, ohne den Überblick zu verlieren.

Beim Aussortieren von Spam oder Newslettern nennt The Machine jede E-Mail in wenigen Worten und fragt, was damit geschehen soll. Antworte einfach wie im Gespräch mit einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, um die E-Mail unverändert zu lassen. The Machine wiederholt deine Auswahl und speichert sie erst nach einem klaren Ja, etwa bei **Auswahl speichern**. Vorher wird nichts geändert.

Wenn sich ein Schritt nicht per Sprache erledigen lässt, etwa **Behalten** oder **Abbrechen** bei Abos, eine Anmeldung oder ein Entwurf zum Kopieren, sagt The Machine, dass du dafür den Bildschirm brauchst, und macht weiter. Aufgaben lassen sich weiterhin als erledigt markieren oder zurückstellen.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allem anderen leitet sie deine Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

The Machine erinnert sich an eure früheren Gespräche. Frag „Was hatte ich zum Offsite entschieden?“, und sie sagt es dir, einschließlich des Zeitpunkts. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, sobald die App nicht mehr auf dem Bildschirm ist.

Wenn du die Seite neu lädst oder schließt, wird das Gespräch beendet. Ist es auf einem anderen Gerät noch geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, die Kachel **Sprechen** oder die Assistant-Taste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers)) das vollständige Sprechen aus der Seitenleiste. The Machine geht die Aufgaben unter **Für dich** nacheinander durch, bearbeitet Entwürfe, Nachschlagen, frühere Gespräche, „ausführen“ und „Fehler melden“. Wenn du auf der Uhr eine Aufgabe öffnest, wird außerdem **Sprechen** für genau diese Aufgabe angeboten.

Für den Ton werden das Mikrofon und der Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Ohrhörer verwendet. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Auf der Uhr zählt Sprechen nicht als Entwurf auf dem Bildschirm ansehen. Um einen Entwurf selbst zu lesen, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, Betreffzeilen, Dateien und Texte. Es ist ein klares Ja nötig. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten auf dem Bildschirm. Die Uhr zeigt **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown der letzten Minute an, läuft bei ausgeschaltetem Bildschirm weiter und beendet das Gespräch nach der Verabschiedung. Weitere Infos findest du unter [Wear OS-App für die Uhr](wear-os.md).

## Dinge erfragen und mit einem Ja senden

Bitte The Machine um etwas, zum Beispiel „schreib eine Antwort, dass Donnerstag passt“. The Machine leitet die Anfrage so an den Chat der Aufgabe weiter, als hättest du sie selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er gerade arbeitet, und du kannst währenddessen weitersprechen. Sobald die Antwort bereit ist, sagt The Machine sie dir und nennt dir auch die Quelle.

Um einen Entwurf zu senden, sag es einfach. The Machine liest ihn vor, einschließlich der Empfänger, aller Cc- und Bcc-Empfänger, des Betreffs, aller Dateien und des Textes. Dann fragt sie zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag klar Ja, etwa „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Falls sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet und sie sagt dir, was fehlt. Fehlt zweimal etwas, wartet der Entwurf auf dem Bildschirm auf dich. Wenn sich der Entwurf ändert, liest The Machine ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist, wartet auf dem Bildschirm auf dich: Das gilt bei mehr als 4.000 Zeichen oder mehr als 20 Personen. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne ein klares Ja wird nichts gesendet.
- Einen Entwurf, den du schon gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, etwa: „An Pat senden?“
- Dasselbe gilt für andere Schritte einer Aufgabe, etwa Termine hinzufügen, Personen einladen oder ein Linear-Ticket ändern. The Machine sagt dir, was passieren wird. Ein Ja kann für mehrere Schritte gelten.
- Auf die Frage „Was habe ich gesendet?“ liest The Machine die gesendete Nachricht vor.
- Einige Dinge erfordern weiterhin den Bildschirm, etwa eine Anmeldung, das Absenden eines Formulars oder die Übergabe an ein Teammitglied. The Machine sagt dir vorher Bescheid. Die Schaltfläche befindet sich auf der zugehörigen Karte.
- Sag „sende alle bereiten“, und The Machine nennt alle Empfänger in einer Frage. Ein Ja sendet alles.
- Nach deinem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“. Bei der Aufgabe wird für diese Person **Gesendet an** mit der Uhrzeit angezeigt. Falls das Senden fehlschlägt, sagt Sprechen dir warum. Frag jederzeit „Wurde es gesendet?“. The Machine prüft es, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie bei **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Eine Stimme auswählen

Wähle unter **Einstellungen** und **Allgemein** bei **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesprochene erscheint im Chat der Aufgabe unter der Zeile **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig ausgeschaltet) ist die Ausnahme: Dabei übst du mit einer simulierten Gesprächspartnerin. Es wird nichts gespeichert und es ist weder Nachschlagen noch Senden möglich ([Kalender](calendar.md)).

## Was du brauchst

Für Live sprechen wird die Stimme von OpenAI verwendet. Deine Machine braucht dafür eine der folgenden Optionen:

- Eine ChatGPT-Anmeldung: in den entsprechenden Tarifen enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Kosten pro Minute, und die Leiste weist darauf hin. Wenn beides eingerichtet ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Dein Audio wird direkt von deinem Browser an OpenAI gesendet.

## Wenn etwas nicht funktioniert

- **Das Mikrofon ist blockiert**: Erlaube den Mikrofonzugriff für diese Website in deinen Browsereinstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf dem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es von einer anderen App verwendet. Schließe die App und versuch es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Prüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuch es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuch es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder schreib im Chat.
