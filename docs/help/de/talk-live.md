---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine zu einer Aufgabe mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt. Ein Entwurf wird erst gesendet, wenn du zustimmst.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 78ab1884e9dba467
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff aufs Mikrofon, falls du danach gefragt wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Für Uhrzeiten gilt die Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Husten, Geräusche und andere Sprachen bleiben unbeantwortet und erscheinen nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte einfach ein neues Gespräch, um weiterzumachen.

## Alle deine Aufgaben durchgehen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** nacheinander durch, und zwar in der angezeigten Reihenfolge. Sie sagt dir Bescheid, wenn eine Aufgabe mit **Wird vorbereitet…** bereit ist.

Sprechen hat eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen oder als erledigt zu markieren oder mit der nächsten Aufgabe weiterzumachen. Was du zu einer Aufgabe sagst, wird in ihren Chat übernommen. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu …“, um eine Aufgabe hinzuzufügen, ohne deinen Platz zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail in wenigen Worten und fragt, was damit geschehen soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, wenn du die E-Mail lassen möchtest. The Machine liest deine Auswahl vor und speichert sie erst, wenn du eindeutig zustimmst, zum Beispiel mit **Auswahl speichern**. Vorher ändert sich nichts.

Bei einem Schritt, den The Machine nicht per Sprache ausführen kann, etwa Behalten oder Abbrechen bei Abos, einer Anmeldung oder einem Entwurf zum Kopieren, sagt sie, dass du den Bildschirm brauchst, und macht weiter. Als erledigt markieren und zurückstellen geht weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen, und The Machine sucht danach und zeigt es dir. Sie kann vorlesen, was direkt vor und nach einer Nachricht kam, oder Nachrichten nach Absender und Zeitpunkt auflisten. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allen anderen Fragen leitet sie sie an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

The Machine erinnert sich an eure früheren Gespräche. Frag „was habe ich zum Offsite beschlossen?“, und sie sagt es dir, zusammen mit dem Zeitpunkt, an dem du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, wenn die App nicht mehr im Vordergrund ist.

Wenn du die Seite neu lädst oder schließt, wird Sprechen beendet. Falls es auf einem anderen Gerät noch geöffnet ist, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startest du das vollständige Sprechen über die Seitenleiste, indem du auf dem Hauptbildschirm auf **Sprechen**, auf die **Sprechen**-Kachel oder auf die Assistenz-Taste der Uhr drückst und sie gedrückt hältst (nach den [Sofortantworten](wear-os.md#instant-answers)). The Machine geht die Aufgaben unter **Für dich** nacheinander durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „ausführen“ und „Fehler melden“. Wenn du auf der Uhr eine einzelne Aufgabe öffnest, kannst du für diese Aufgabe ebenfalls **Sprechen** starten.

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr wiedergegeben oder, falls verbunden, über Bluetooth-Kopfhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf auf dem Bildschirm ansehen. Um einen Entwurf selbst zu lesen, öffne ihn auf deinem Handy oder Computer.

Fürs Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, Betreffzeilen, Dateien und Texte. Du musst eindeutig zustimmen. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe musst du auf dem Bildschirm bearbeiten. Auf der Uhr werden **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und der Countdown für die letzte Minute angezeigt. Sprechen läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App für die Uhr](wear-os.md).

## Etwas anfragen und mit Zustimmung senden

Bitte The Machine um etwas, zum Beispiel „schreib eine Antwort, dass Donnerstag passt“, und sie übergibt deine Anfrage an den Chat der Aufgabe, als hättest du sie selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, etwa die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie gerade sucht, und du kannst währenddessen weitersprechen. Sobald die Antwort da ist, teilt sie sie dir mit und sagt dir, wo sie die Information gefunden hat.

Um einen Entwurf zu senden, sag es einfach. The Machine liest ihn vor, einschließlich Empfänger, aller Cc- und Bcc-Empfänger, Betreff, Dateien und Text, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig ja, etwa „ja, senden“, und der Entwurf wird gesendet.

- Gesendet wird genau der Entwurf, den The Machine vorgelesen hat. Falls sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet und sie sagt dir, was fehlt. Wenn beim zweiten Versuch wieder etwas fehlt, wartet der Entwurf auf dem Bildschirm auf dich. Wird der Entwurf geändert, liest The Machine ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Wenn du eine Frage nicht innerhalb von 3 Minuten beantwortest, läuft sie ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, etwa: „An Pat senden?“.
- Dasselbe gilt für andere Schritte einer Aufgabe, etwa Termine hinzufügen, Personen einladen oder ein Formular absenden. Sprechen sagt dir, was geschieht. Eine Zustimmung kann für mehrere Schritte gelten.
- Frag „was habe ich gesendet?“, und The Machine liest die gesendete Nachricht vor.
- Für einige Dinge brauchst du weiterhin den Bildschirm, etwa für eine Anmeldung oder die Übergabe an ein Teammitglied. Sprechen weist dich zuerst darauf hin. Die Schaltfläche befindet sich auf der zugehörigen Karte.
- Sag „alle bereiten senden“, und The Machine nennt alle Empfänger in einer Frage. Eine Zustimmung sendet alles.
- Nach deiner Zustimmung zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“. Bei der Aufgabe steht dann **Gesendet an** die Person, zusammen mit dem Zeitpunkt. Wenn das Senden fehlgeschlagen ist, sagt Sprechen dir warum. Frag jederzeit „wurde es gesendet?“, und The Machine prüft es, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, so wie mit **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle unter **Einstellungen** und **Allgemein** im Bereich **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter dem Eintrag **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert) ist die Ausnahme: Dabei übst du mit einer simulierten Gegenseite. Es wird nichts gespeichert und die Funktion kann nichts nachschlagen oder senden ([Kalender](calendar.md)).

## Voraussetzungen

Für Live sprechen wird die Stimme von OpenAI verwendet. Deine Machine braucht daher eines von beidem:

- Eine Anmeldung bei ChatGPT: in den entsprechenden Tarifen enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. Die Leiste weist darauf hin. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Dein Audio wird direkt von deinem Browser an OpenAI gesendet.

## Wenn etwas nicht funktioniert

- **Das Mikrofon ist blockiert**: Erlaube den Zugriff auf das Mikrofon in den Browsereinstellungen für diese Website.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf dem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es gerade von einer anderen App verwendet. Schließe die App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Die Verbindung zu Live sprechen wurde unterbrochen**: Starte erneut. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder schreibe im Chat.
