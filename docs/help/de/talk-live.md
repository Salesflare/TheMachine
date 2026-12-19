---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: cfbde93b139101d7
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff auf das Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, kannst du wie bei einem Anruf sprechen. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, dann führt sie es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Die Zeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die dein Browser auflistet. Auf Husten, Geräusche und andere Sprachen antwortet sie nicht, und sie erscheinen auch nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, dann beendet The Machine das Gespräch von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzumachen.

## Mit allen Aufgaben sprechen

Tippe in der Seitenleiste auf **Live gesprochen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** eine nach der anderen durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Für die Sprachfunktion gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu wechseln. Was du über eine Aufgabe sagst, landet in ihrem Chat. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu …“, um eine hinzuzufügen, ohne deine Stelle zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail mit wenigen Worten und fragt, was sie damit tun soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, wenn du sie liegen lassen möchtest. The Machine liest deine Auswahl vor und speichert sie erst nach einem eindeutigen Ja, zum Beispiel auf **Auswahl speichern**. Davor ändert sich nichts.

Wenn ein Schritt nicht per Sprache ausgeführt werden kann, etwa „Behalten“ oder „Abbrechen“ bei Abos, eine Anmeldung oder ein Entwurf zum Kopieren, sagt The Machine, dass du dafür den Bildschirm brauchst, und macht weiter. Als erledigt markieren und zurückstellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt es dir. Sie kann vorlesen, was unmittelbar vor und nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Sie kann Aufgaben auch verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allem anderen leitet sie deine Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

The Machine erinnert sich an eure früheren Gespräche. Frag „Was hatte ich zum Offsite entschieden?“, dann sagt sie es dir und nennt auch den Zeitpunkt. Nur die Sprachfunktion in der Seitenleiste kann das.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Live gesprochen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, wenn du die App verlässt.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startest du die Sprachfunktion über **Live gesprochen** auf dem Hauptbildschirm, die **Live gesprochen**-Kachel oder die Assistententaste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers), die du durch langes Drücken aufrufst). So startest du die vollständige Sprachfunktion aus der Seitenleiste: Sie geht die Aufgaben unter **Für dich** eine nach der anderen durch und bearbeitet Entwürfe, Nachschlageanfragen und frühere Gespräche sowie „ausführen“ und „Fehler melden“. Wenn du auf der Uhr eine Aufgabe öffnest, kannst du außerdem **Live gesprochen** auswählen, um nur über diese Aufgabe zu sprechen.

Für Audio nutzt die App das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Ohrhörer. Die Livesitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet die Sitzung nicht.

Sprechen auf der Uhr zählt nicht als Entwurf auf dem Bildschirm ansehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, aller Dateien und des Textes. Es ist ein eindeutiges Ja nötig. **Rückgängig** wird auf dem Bildschirm der Uhr und per Sprache heruntergezählt. Zu lange Entwürfe warten auf dem Bildschirm. Auf der Uhr siehst du **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown für die letzte Minute. Die Sitzung läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App für die Uhr](wear-os.md).

## Um etwas bitten und mit einem Ja senden

Bitte The Machine um etwas, zum Beispiel „Schreib eine Antwort, dass Donnerstag passt“. Sie leitet deine Bitte an den Chat der Aufgabe weiter, als hättest du sie dort eingetippt. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Dinge nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie gerade etwas nachschlägt, und du kannst weiterreden. Sobald die Antwort fertig ist, sagt The Machine sie dir und auch, wo sie die Information gefunden hat.

Wenn du einen Entwurf senden möchtest, sag es einfach. The Machine liest ihn vor (an wen er geht, einschließlich aller Cc- und Bcc-Empfänger, den Betreff, alle Dateien und den Text) und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Dein Handy kann dabei in deiner Tasche bleiben. Sag eindeutig Ja, zum Beispiel „Ja, sende sie“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet. The Machine sagt dir, was sie ausgelassen hat. Wenn ihr das zweimal passiert, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest The Machine ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (über 4.000 Zeichen oder an mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne ein eindeutiges Ja wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Sag „Sende alle fertigen“, dann nennt The Machine alle Empfänger in einer Frage. Mit einem Ja sendet sie alle Entwürfe.
- Nach deinem Ja zeigt die Sprachfunktion **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „Rückgängig“ oder „Warte“.
- Nach dem Senden sagt die Sprachfunktion „Gesendet.“ und die Aufgabe zeigt **Gesendet an** sowie die Person und den Zeitpunkt. Wenn das Senden fehlschlägt, sagt The Machine warum. Du kannst jederzeit fragen „Wurde es gesendet?“. The Machine prüft es und rät nie.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie mit **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie mit **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle unter **Einstellungen** und **Allgemein** im Abschnitt **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter der Zeile **Live gesprochen**, damit du es später nachlesen kannst.

## Voraussetzungen

Für Live sprechen wird die Stimme von OpenAI verwendet. Deine Machine braucht daher eine der folgenden Optionen:

- Eine ChatGPT-Anmeldung: in Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. Die Leiste zeigt das an. Wenn beides eingerichtet ist, verwendet deine Machine den API-Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Die Audiodaten werden direkt von deinem Browser an OpenAI gesendet.

## Wenn etwas nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Einstellungen deines Browsers.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht verwendet eine andere App gerade das Mikrofon. Schließe diese App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Live sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Was gesagt wurde, bleibt im Chat.
- The Machine sagt, dass sie dich nicht verstehen kann: Überprüfe dein Mikrofon oder schreib im Chat.
