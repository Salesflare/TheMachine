---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit OpenAIs Stimme. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: a190d5f07f092db7
---
## Ein Gespräch beginnen

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff aufs Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, kannst du wie bei einem Anruf sprechen. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

Sie kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „Markiere das als erledigt“, „Stell es bis morgen um 9 Uhr zurück“ oder „Nicht nötig“, und sie führt es aus. Sag direkt danach „Nein, nicht das“, um es rückgängig zu machen. „Morgen“ meint den nächsten Tag, auch am Wochenende. Sie sagt dir, an welchem Tag die Aufgabe wieder auftaucht. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

Sie hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Auf einer gehosteten Machine mit der neueren Stimme spricht sie eine Sprache: die unter „Spracheingabe“ eingestellte oder andernfalls die Sprache der App. Bitte sie um eine andere Sprache, und sie wechselt. Husten, Geräusche und andere Sprachen beantwortet sie nicht. Sie werden auch nicht transkribiert.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** nacheinander durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine mit **Wird vorbereitet…** markierte Aufgabe bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe wird oben angezeigt, zusammen mit ihrem Entwurf und **Chat öffnen**. Während deine Machine an der Aufgabe arbeitet, zeigt eine Robotergrafik sie unten. Darunter steht, woran deine Machine gerade arbeitet, zum Beispiel „Entwurf wird geschrieben“.

Du kannst sie bitten, einen Entwurf vorzulesen, zu ändern, zurückzustellen oder als erledigt zu markieren, oder zur nächsten Aufgabe zu wechseln. Was du über eine Aufgabe sagst, landet in ihrem Chat. In einer Gesprächspause weist sie dich auf neue Aufgaben hin. Sag „Füge eine Aufgabe hinzu …“, um eine hinzuzufügen, ohne deinen Platz zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt sie jede E-Mail in wenigen Worten und fragt, was sie tun soll. Antworte wie einer Person: „Alles Spam“, „Die zweite behalten“ oder „Überspringen“, um sie auszulassen. Sie liest deine Auswahl vor und speichert sie erst, wenn du eindeutig zustimmst, zum Beispiel mit **Auswahl speichern**. Vorher ändert sich nichts.

Einen Schritt, den sie nicht per Sprache erledigen kann, etwa **Behalten** oder **Abbrechen** bei Abos, eine Anmeldung oder einen Entwurf zum Kopieren, erledigst du am Bildschirm. Sie sagt dir das und macht weiter. Als erledigt markieren und zurückstellen funktioniert trotzdem.

Frag nach einer Person, Organisation, einem Projekt, einem Meeting oder einem Versprechen. Sie sucht danach und zeigt es dir. Sie kann vorlesen, was direkt vor und nach einer Nachricht kam, oder Nachrichten danach auflisten, wer sie wann gesendet hat. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch Aufgaben unter **Erledigt / verworfen**. Bei allem anderen leitet sie deine Frage an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

Sie erinnert sich an frühere Gespräche mit dir. Frag „Was hatte ich zum Offsite entschieden?“ und sie sagt es dir und wann du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen auch andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Am Computer und auf Android läuft es im Hintergrund weiter. Auf dem iPhone endet es, wenn die App nicht mehr angezeigt wird.

Wenn du die Seite neu lädst oder schließt, endet das Gespräch. Ist es auf einem anderen Gerät noch geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, die Kachel **Sprechen** oder die Assistententaste der Uhr mit langem Druck (nach den [Sofortantworten](wear-os.md#instant-answers)) das vollständige Sprechen aus der Seitenleiste. Dabei geht sie die Aufgaben unter **Für dich** nacheinander durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „Ausführen“ und „Fehler melden“. Wenn du auf der Uhr eine Aufgabe öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe durchzugehen.

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr wiedergegeben oder, falls verbunden, über Bluetooth-Ohrhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf am Bildschirm ansehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Du musst eindeutig zustimmen. **Rückgängig** zählt auf dem Uhrbildschirm und per Sprache herunter. Zu lange Entwürfe warten auf dem Bildschirm. Auf der Uhr werden **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und der Countdown der letzten Minute angezeigt. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Infos findest du unter [Wear OS-App](wear-os.md).

## Nach Dingen fragen und mit Zustimmung senden

Bitte sie um etwas, zum Beispiel „Schreib eine Antwort, dass Donnerstag passt“. The Machine leitet es an den Chat der Aufgabe weiter, als hättest du es selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Dinge nachschlagen, etwa die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er daran arbeitet, und du kannst währenddessen weitersprechen. Wenn die Antwort fertig ist, sagt The Machine sie dir und nennt die Quelle.

Wenn du einen Entwurf senden möchtest, sag es ihr. The Machine liest ihn vor, einschließlich der Empfänger, aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Dann fragt sie zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- Sie sendet genau den Entwurf, den sie vorgelesen hat. Wenn eine Person, ein Cc- oder Bcc-Empfänger, eine Datei, ein Betrag, ein „nicht“ oder das Linkziel fehlt, wird nichts gesendet und sie sagt dir, was gefehlt hat. Fehlt beim zweiten Versuch noch etwas, wartet der Entwurf auf dich am Bildschirm. Wenn sich der Entwurf ändert, liest sie ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (über 4.000 Zeichen oder mehr als 20 Personen), wartet auf dich am Bildschirm. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutiges Ja wird nichts gesendet. Das Ja muss die Frage zum Senden beantworten: Ein Ja auf „Soll ich es noch einmal vorlesen?“ sendet nichts.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest sie nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Dasselbe gilt für andere Schritte einer Aufgabe: Termine hinzufügen, Personen einladen oder ein Linear-Issue ändern. Sprechen sagt dir, was passieren wird. Mit einem Ja können mehrere Schritte bestätigt werden.
- „Was habe ich gesendet?“ liest die gesendete Nachricht vor.
- Für manches brauchst du weiterhin den Bildschirm, zum Beispiel für eine Anmeldung, das Absenden eines Formulars oder die Übergabe an ein Teammitglied. Sprechen sagt dir vorher Bescheid. Die Schaltfläche findest du auf der Karte.
- Sag „Sende alle, die bereit sind“, und sie nennt alle Empfänger in einer Frage. Ein Ja sendet alles.
- Nach deinem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „Rückgängig“ oder „Warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ Die Aufgabe zeigt **Gesendet an** die Person und die Uhrzeit. Wenn das Senden fehlschlägt, sagt Sprechen dir warum. Frag jederzeit „Wurde es gesendet?“: Sie prüft es, statt zu raten.

Du kannst auch auf **Freigeben** tippen.

Sag „Ausführen“, um The Machine mit der Aufgabe zu starten, wie bei **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Eine Stimme auswählen

Wähle unter **Einstellungen**, **Allgemein** und **Spracheingabe** eine **Stimme** aus und tippe auf „Wiedergabe“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Stimme Cove von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte landet im Chat der Aufgabe unter einer Zeile mit **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert) ist die Ausnahme: Dabei übst du mit einer simulierten Gegenseite. Es wird nichts gespeichert, und die Funktion kann nichts nachschlagen oder senden ([Kalender](calendar.md)).

## Was du brauchst

Auf einer von uns gehosteten Machine funktioniert Live sprechen mit jeder KI. Pro Monat sind 60 Minuten enthalten.

- Beim ersten Mal fragt die App, ob deine Stimme an Microsoft Azure übermittelt werden darf.
- Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du die verbleibenden Minuten. Sprechen sagt dir Bescheid, wenn noch 10 Minuten übrig sind.
- Am 1. Tag des Monats kommen neue Minuten dazu. Bis dahin kannst du weiterhin das Mikrofon in einem Chat verwenden.
- Mit einem eigenen OpenAI-API-Schlüssel kannst du Sprechen weiter nutzen, wenn die Minuten aufgebraucht sind. OpenAI berechnet die Nutzung pro Minute. Die Leiste weist darauf hin.

Auf deinem eigenen Computer braucht deine Machine eine der folgenden Optionen:

- Eine ChatGPT-Anmeldung: in den entsprechenden Abos enthalten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. Die Leiste weist darauf hin. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Nach einem Neustart oder einer neuen Anmeldung kann es ein bis zwei Minuten dauern, bis sie wieder erscheint. Dein Ton wird direkt vom Browser an OpenAI oder für die enthaltenen Minuten an Microsoft Azure übertragen.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine deaktiviert**: Aktiviere es in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht verwendet eine andere App gerade das Mikrofon. Schließe die App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Das Gesagte bleibt im Chat.
- Wenn die App sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder schreib im Chat.
