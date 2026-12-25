---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt. Ein Entwurf wird erst gesendet, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 8338f471c129780a
---
## Gespräch starten

Tippe im Chat einer Aufgabe neben dem Mikrofon auf die Welle und erlaube den Mikrofonzugriff, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, den Entwurf und den Chat. Außerdem kann sie deine anderen Aufgaben durchsuchen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und The Machine führt es aus. Sag direkt danach „nein, doch nicht“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und die Sprachen, die in deinem Browser aufgeführt sind. Auf einer gehosteten Machine mit der neueren Stimme spricht sie eine Sprache: die unter „Spracheingabe“ festgelegte oder andernfalls die Sprache der App. Bitte um eine andere Sprache, und sie wechselt. Husten, Geräusche und andere Sprachen werden nicht beantwortet und erscheinen nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet automatisch. Ein Gespräch dauert höchstens 10 Minuten. In der letzten Minute wird ein Countdown angezeigt. Starte einfach erneut, um weiterzusprechen.

## Alle deine Aufgaben besprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** einzeln durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, sobald eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Für „Sprechen“ gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**. Während deine Machine an der Aufgabe arbeitet, wird sie unten durch den Roboter dargestellt. Darunter steht, was gerade passiert, zum Beispiel „Der Entwurf wird geschrieben“.

Bitte The Machine, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu wechseln. Was du über eine Aufgabe sagst, landet in ihrem Chat. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu …“, um eine Aufgabe hinzuzufügen, ohne den Überblick zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail mit ein paar Worten und fragt, was damit geschehen soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, um sie unverändert zu lassen. The Machine liest deine Auswahl vor und speichert sie erst nach einer eindeutigen Zustimmung, zum Beispiel über **Auswahl speichern**. Vorher wird nichts geändert.

Bei einem Schritt, der sich nicht per Sprache ausführen lässt, zum Beispiel „Behalten“ oder „Abbrechen“ bei Abos, einer Anmeldung oder einem Entwurf zum Kopieren, sagt The Machine, dass du dafür den Bildschirm brauchst, und macht weiter. Aufgaben als erledigt zu markieren oder zurückzustellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann auch vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch Aufgaben unter **Erledigt / verworfen**. Bei allem anderen übergibt sie die Frage an den Chat einer neuen Aufgabe und nennt dir die Antwort.

The Machine erinnert sich an frühere Gespräche mit dir. Frag „Was habe ich zum Offsite entschieden?“, und sie sagt es dir und nennt den Zeitpunkt. Das funktioniert nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, wenn die App nicht mehr angezeigt wird.

Wenn du die Seite neu lädst oder schließt, wird „Sprechen“ beendet. Falls es auf einem anderen Gerät noch geöffnet ist, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, über die Kachel **Sprechen** oder über die Assistententaste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers)) die vollständige Version von „Sprechen“ aus der Seitenleiste. Sie geht die Aufgaben unter **Für dich** einzeln durch und kann Entwürfe bearbeiten, Informationen suchen, frühere Gespräche berücksichtigen, „ausführen“ und „Fehler melden“. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** auswählen, um nur diese Aufgabe zu besprechen.

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr ausgegeben. Wenn Bluetooth-Ohrhörer verbunden sind, werden diese verwendet. Die Live-Sitzung läuft in der gekoppelten Handy-App. Wenn das Handy nicht verbunden ist, zeigt die Uhr **Handy nicht verbunden** an und startet die Sitzung nicht.

Gespräche über die Uhr zählen nicht als Entwurf auf dem Bildschirm angesehen. Um selbst einen Entwurf zu lesen, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Es ist eine eindeutige Zustimmung erforderlich. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe müssen auf dem Bildschirm bestätigt werden. Auf der Uhr werden **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und der Countdown für die letzte Minute angezeigt. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App](wear-os.md).

## Dinge erfragen und nach Zustimmung senden

Bitte um etwas, zum Beispiel „Schreibe eine Antwort, dass Donnerstag passt“, und The Machine leitet es so an den Chat der Aufgabe weiter, als hättest du es eingetippt. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie gerade sucht, und du kannst währenddessen weitersprechen. Sobald die Antwort da ist, nennt sie dir das Ergebnis und die Quelle.

Sag, wenn du einen Entwurf senden möchtest. The Machine liest ihn vor, einschließlich der Empfänger, aller Cc- und Bcc-Empfänger, des Betreffs, etwaiger Dateien und des Textes. Dann fragt sie zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Dein Handy kann dabei in der Tasche bleiben. Stimme eindeutig zu, zum Beispiel mit „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet und sie sagt dir, was fehlt. Wenn etwas zweimal ausgelassen wurde, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest The Machine ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Wenn du eine Frage nicht innerhalb von 3 Minuten beantwortest, läuft sie ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“.
- Dasselbe gilt für andere Schritte einer Aufgabe, zum Beispiel Termine hinzufügen, Personen einladen oder ein Linear-Ticket ändern. The Machine sagt, was passieren wird. Eine Zustimmung kann für mehrere Schritte gelten.
- Auf die Frage „Was habe ich gesendet?“ liest The Machine die gesendete Nachricht vor.
- Einige Dinge müssen weiterhin auf dem Bildschirm erledigt werden, zum Beispiel eine Anmeldung, das Absenden eines Formulars oder die Übergabe an ein Teammitglied. The Machine sagt es dir vorher. Die Schaltfläche findest du auf der zugehörigen Karte.
- Sag „alle bereiten senden“, und The Machine nennt in einer Frage alle Empfänger. Mit einer Zustimmung werden alle Nachrichten gesendet.
- Nach deiner Zustimmung zeigt „Sprechen“ **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt „Sprechen“ „Gesendet“. Bei der Aufgabe wird **Gesendet an** mit der Person und dem Zeitpunkt angezeigt. Wenn das Senden fehlschlägt, sagt The Machine dir warum. Frag jederzeit „Wurde es gesendet?“. The Machine prüft es, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie über **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in „Hilfe“.

## Stimme auswählen

Wähle unter **Einstellungen** > **Allgemein** > **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint unter einer Zeile mit **Live gesprochen** im Chat der Aufgabe. So kannst du später nachlesen, was gesagt wurde.

Die Ausnahme ist **Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert). Dabei wird das Gespräch mit einer simulierten Gegenseite geübt. Es wird nichts gespeichert, und es können weder Informationen nachgeschlagen noch Nachrichten gesendet werden ([Kalender](calendar.md)).

## Was du brauchst

Für Live-Gespräche wird die Stimme von OpenAI verwendet. Deine Machine braucht daher eine der folgenden Möglichkeiten:

- Ein ChatGPT-Login: in den entsprechenden Tarifen enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. In der Leiste wird darauf hingewiesen. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, ob Live-Gespräche bereit sind. Ohne OpenAI wird die Welle nicht angezeigt. Nach einem Neustart oder einer erneuten Anmeldung kann es ein oder zwei Minuten dauern, bis sie wieder erscheint. Der Ton wird direkt von deinem Browser an OpenAI übertragen.

## Wenn etwas nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine deaktiviert**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf dem Mac: Systemeinstellungen > Datenschutz & Sicherheit > Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es gerade von einer anderen App verwendet. Schließe diese App und versuche es noch einmal.
- **Live-Gespräche konnten nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start des Gesprächs dauerte zu lange** oder **die KI auf deiner Machine antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Die Verbindung zum Live-Gespräch wurde unterbrochen**: Starte es erneut. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder schreibe im Chat.
