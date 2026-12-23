---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es funktioniert im Chat der Aufgabe und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 73673ff2f439578c
---
## Ein Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff auf das Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach weiter, um sie zu unterbrechen.

Sie kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, doch nicht“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

Sie hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Husten, Geräusche und andere Sprachen bleiben unbeantwortet und erscheinen nicht im Transkript.

In der Leiste gibt es **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Es dauert höchstens 10 Minuten. In der letzten Minute läuft ein Countdown. Starte einfach ein neues Gespräch, um weiterzumachen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** einzeln durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Sprechen hat eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte sie, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu wechseln. Was du über eine Aufgabe sagst, erscheint in ihrem Chat. Bei einer Pause erwähnt sie neue Aufgaben. Sag „füge eine Aufgabe hinzu …“, um eine Aufgabe hinzuzufügen, ohne deine Stelle zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt sie jede E-Mail in wenigen Worten und fragt, was sie damit tun soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, wenn du sie unangetastet lassen willst. Sie liest deine Auswahl vor und speichert sie erst nach einem klaren Ja, zum Beispiel über **Auswahl speichern**. Bis dahin wird nichts geändert.

Bei einem Schritt, den sie nicht per Sprache erledigen kann, etwa „Behalten“ oder „Abbrechen“ bei Abonnements, einer Anmeldung oder einem Entwurf zum Kopieren, sagt sie, dass du dafür den Bildschirm brauchst, und macht weiter. Aufgaben als erledigt markieren und zurückstellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. Sie sucht danach und zeigt dir die Ergebnisse. Sie kann vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten nach Absender und Zeitpunkt auflisten. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allem anderen leitet sie deine Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

Sie erinnert sich an deine früheren Gespräche mit ihr. Frag „Was hatte ich wegen des Offsites beschlossen?“, und sie sagt es dir und nennt den Zeitpunkt, zu dem du es gesagt hast. Nur über „Sprechen“ in der Seitenleiste funktioniert das.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone stoppt es, sobald die App nicht mehr angezeigt wird.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startest du das vollständige Sprechen aus der Seitenleiste über **Sprechen** auf dem Hauptbildschirm, die **Sprechen**-Kachel oder die Assistentinnen-Taste der Uhr (lang drücken, nachdem du [Sofortantworten](wear-os.md#instant-answers) eingerichtet hast). Dabei geht sie die Aufgaben unter **Für dich** einzeln durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „ausführen“ und „Fehler melden“. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe durchzugehen.

Für den Ton verwendet die App das Mikrofon und den Lautsprecher der Uhr oder, falls verbunden, Bluetooth-Kopfhörer. Die Live-Sitzung läuft in der App auf dem gekoppelten Handy. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf auf dem Bildschirm ansehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Texts. Du musst eindeutig zustimmen. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten auf dem Bildschirm. Auf der Uhr siehst du **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und den Countdown der letzten Minute. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-Uhr-App](wear-os.md).

## Wünsche äußern und mit Zustimmung senden

Bitte um etwas, zum Beispiel: „Schreib eine Antwort, dass Donnerstag passt.“ The Machine gibt deine Bitte an den Chat der Aufgabe weiter, als hättest du sie dort eingetippt. Der Chat hält sich an seine üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er gerade arbeitet, und du kannst weiterreden. Sobald die Antwort fertig ist, sagt The Machine sie dir und nennt die Quelle.

Sag, wenn du einen Entwurf senden möchtest. The Machine liest ihn vor (an wen er geht, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, aller Dateien und des Texts) und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Dein Handy kann dabei in deiner Tasche bleiben. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- Sie sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet und sie sagt dir, was fehlt. Wird etwas zweimal übersehen, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest sie ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne ein eindeutiges Ja wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest sie nicht noch einmal vor. Sie fragt nur noch einmal, zum Beispiel: „An Pat senden?“
- Sag „alle bereiten Entwürfe senden“, und sie nennt alle Empfänger in einer Frage. Ein Ja sendet alle Entwürfe.
- Nach deinem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ und bei der Aufgabe steht **Gesendet an** die betreffende Person samt Uhrzeit. Wenn das Senden fehlgeschlagen ist, sagt Sprechen warum. Frag jederzeit „Wurde es gesendet?“, und sie überprüft es, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, so wie über **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle unter **Einstellungen**, **Allgemein** und **Spracheingabe** eine **Stimme** aus und tippe auf die Wiedergabetaste, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter der Zeile **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert) ist die Ausnahme: Dabei übst du mit einer simulierten Gegenseite. Es wird nichts gespeichert, nachgeschlagen oder gesendet ([Kalender](calendar.md)).

## Voraussetzungen

Live sprechen verwendet die Stimme von OpenAI. Deine Machine braucht daher eine der folgenden Möglichkeiten:

- Eine ChatGPT-Anmeldung: in den entsprechenden Tarifen enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute, worauf die Leiste hinweist. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Dein Audio wird direkt von deinem Browser an OpenAI übertragen.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Einstellungen deines Browsers.
- **Das Mikrofon ist für The Machine deaktiviert**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es von einer anderen App verwendet. Schließe die App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Alles Gesagte bleibt im Chat.
- Wenn die App sagt, dass sie deine Worte nicht versteht: Überprüfe dein Mikrofon oder schreibe im Chat.
