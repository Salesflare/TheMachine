---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 0dc851a2fcac51b7
---
## Ein Gespräch beginnen

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff auf das Mikrofon, wenn du dazu aufgefordert wirst. Sobald in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

Sie kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „Als erledigt markieren“, „Bis morgen um 9 Uhr zurückstellen“ oder „Nicht nötig“, und sie führt es aus. Sag direkt danach „Nein, nicht das“, um es rückgängig zu machen. „Morgen“ bedeutet morgen, auch am Wochenende, und The Machine nennt dir den Tag, an dem die Aufgabe wiederkommt. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

Sie hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Auf einer von uns gehosteten Machine mit der neueren Stimme spricht sie eine Sprache: die für Spracheingabe festgelegte Sprache oder, falls keine festgelegt ist, die Sprache der App. Bitte sie um eine andere Sprache, und sie wechselt. Auf Husten, Geräusche und andere Sprachen antwortet sie nicht. Sie erscheinen auch nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert höchstens 10 Minuten. In der letzten Minute wird die verbleibende Zeit heruntergezählt. Starte erneut, um weiterzusprechen.

## Alle Aufgaben durchgehen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** der Reihe nach durch, so wie sie in deiner Liste stehen. Bei einer Aufgabe mit dem Status **Wird vorbereitet…** sagt sie dir Bescheid, sobald sie bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, mit ihrem Entwurf und **Chat öffnen**. Während deine Machine an der Aufgabe arbeitet, wird der Roboter unten angezeigt. Darunter steht, was er gerade tut, zum Beispiel „Entwurf wird geschrieben“.

Bitte sie, einen Entwurf vorzulesen, zu ändern oder zurückzustellen, eine Aufgabe als erledigt zu markieren oder zur nächsten zu wechseln. Was du über eine Aufgabe sagst, landet in ihrem Chat. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „Füge eine Aufgabe hinzu …“, um eine hinzuzufügen, ohne den Überblick zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt sie jede E-Mail mit wenigen Worten und fragt, was sie tun soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, wenn du sie nicht bearbeiten möchtest. Sie liest deine Auswahl vor und speichert sie erst, wenn du eindeutig zustimmst, zum Beispiel mit **Auswahl speichern**. Davor ändert sich nichts.

Wenn ein Schritt nicht per Sprache erledigt werden kann, etwa „Behalten“ oder „Abbrechen“ bei Abos, eine Anmeldung oder ein Entwurf, den du kopieren musst, sagt sie, dass du dafür den Bildschirm brauchst, und macht weiter. Als erledigt markieren und zurückstellen geht trotzdem.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann auch vorlesen, was direkt vor und nach einer Nachricht kam, oder Nachrichten nach Absender und Zeitpunkt auflisten. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch Aufgaben unter **Erledigt / verworfen**. Bei allem anderen übergibt sie deine Frage an den Chat einer neuen Aufgabe und nennt dir die Antwort.

Sie erinnert sich an frühere Gespräche mit dir. Frag zum Beispiel „Was hatte ich zum Offsite entschieden?“, und sie sagt es dir samt Zeitpunkt. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone endet es, sobald die App nicht mehr angezeigt wird.

Wenn du die Seite neu lädst oder schließt, endet das Gespräch. Ist es auf einem anderen Gerät noch geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startest du das vollständige Sprechen aus der Seitenleiste über **Sprechen** auf dem Hauptbildschirm, die Kachel **Sprechen** oder die Assistant-Taste der Uhr durch langes Drücken (nach den [Sofortantworten](wear-os.md#instant-answers)). The Machine geht die Aufgaben unter **Für dich** einzeln durch, bearbeitet Entwürfe und Nachschlagen, erinnert sich an frühere Gespräche und führt „Ausführen“ sowie „Fehler melden“ aus. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe zu besprechen.

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr wiedergegeben oder, falls verbunden, über Bluetooth-Ohrhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Wenn das Handy nicht verbunden ist, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr gilt nicht als Entwurf auf dem Bildschirm ansehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Du musst eindeutig zustimmen. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe musst du auf dem Bildschirm bearbeiten. Auf der Uhr werden **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und der Countdown der letzten Minute angezeigt. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Infos findest du unter [Wear OS-App](wear-os.md).

## Dinge anfragen und nach Zustimmung senden

Bitte The Machine um etwas, zum Beispiel „Schreib eine Antwort, dass Donnerstag passt“, und sie leitet deine Anfrage so an den Chat der Aufgabe weiter, als hättest du sie dort eingetippt. Für den Chat gelten seine üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. Er zeigt an, dass er gerade arbeitet, und du kannst weiterreden. Sobald die Antwort bereit ist, sagt The Machine dir Bescheid und nennt dir die Quelle.

Sag Bescheid, wenn du einen Entwurf senden möchtest. The Machine liest ihn vor, einschließlich Empfänger, aller Cc- und Bcc-Empfänger, Betreff, Dateien und Text, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- Es wird genau der Entwurf gesendet, den The Machine vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet. Sie sagt dir, was gefehlt hat. Wenn etwas zweimal fehlt, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest sie ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutiges Ja wird nichts gesendet. Dein Ja muss sich auf die Frage zum Senden oder zum Ereignis oder Thema beziehen. Ein Ja auf „Soll ich es noch einmal vorlesen?“ bewirkt nichts.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Dasselbe gilt für andere Schritte einer Aufgabe, etwa Ereignisse hinzufügen, Personen einladen oder ein Linear-Issue ändern. The Machine sagt dir, was passieren wird. Ein Ja kann für mehrere Schritte gelten.
- Frag „Was habe ich gesendet?“, und The Machine liest die gesendete Nachricht vor.
- Für Folgendes brauchst du den Bildschirm: der letzte Schritt auf einer Website (ein Formular absenden, buchen, bezahlen, Bedingungen akzeptieren), eine Anmeldung oder die Übergabe an ein Teammitglied. The Machine weist dich darauf hin, und die Schaltfläche befindet sich auf der Karte. Frag nach dem Grund, und sie erklärt es dir.
- Ereignisse und Issues lassen sich mit der neueren Stimme per Sprache bearbeiten. Ein Ereignis an einem Ort mit eigener Zeitzone wartet auf dem Bildschirm auf dich. Bei allen anderen Zeiten gilt deine Zeitzone.
- Bei einem Ereignis oder Issue stellt The Machine eine vollständige Frage: was, wann, wo, welche Notiz und wer. Wenn sie dieselbe Frage anders formuliert, fragt sie noch einmal. Danach sagt sie „Bitte gib das auf dem Bildschirm frei“ und öffnet es dort.
- Sag „Sende alle bereiten“, und The Machine nennt in einer Frage alle Empfänger. Ein Ja sendet alles.
- Nach deinem Ja zeigt „Sprechen“ **Rückgängig** samt Countdown an. Tippe darauf oder sag „Rückgängig“ oder „Warte“. Sobald sicher ist, dass der Vorgang abgebrochen wurde, sagt The Machine „Abgebrochen“. Andernfalls sagt sie, dass es zu spät war.
- Wenn der Anruf endet, bevor „Sprechen“ weiß, ob etwas gesendet wurde, sagt The Machine dir Bescheid. Du siehst den Status auch in der Aufgabe.
- Nach dem Senden sagt „Sprechen“ „Gesendet.“ In der Aufgabe steht bei **Gesendet an** der Empfänger und der Zeitpunkt. Ist etwas fehlgeschlagen, nennt The Machine den Grund. Frag jederzeit „Wurde es gesendet?“, und sie prüft es, statt zu raten.

Du kannst stattdessen auch auf **Freigeben** tippen.

Sag „Ausführen“, damit The Machine mit der Aufgabe beginnt, wie bei **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie mit **Fehler melden** unter „Hilfe“.

## Stimme auswählen

Wähle unter **Einstellungen** > **Allgemein** > **Spracheingabe** eine **Stimme** aus und tippe auf Wiedergabe, um sie anzuhören. Cedar ist die Standardstimme. Die Stimme Cove von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter einer Zeile mit **Live gesprochen**, damit du es später nachlesen kannst.

## Voraussetzungen

Auf einer von uns gehosteten Machine funktioniert Live sprechen mit jeder KI. Pro Monat sind 60 Minuten enthalten.

- Beim ersten Mal fragt die App, ob deine Stimme an Microsoft Azure übertragen werden darf.
- Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, wie viele Minuten noch übrig sind. Bei 10 Minuten weist The Machine dich darauf hin.
- Neue Minuten gibt es jeweils am 1. Bis dahin kannst du weiterhin das Mikrofon in einem Chat verwenden.
- Mit einem eigenen OpenAI-API-Schlüssel läuft Live sprechen weiter, sobald die enthaltenen Minuten aufgebraucht sind. OpenAI berechnet die Nutzung pro Minute. In der Leiste wird darauf hingewiesen.

Auf deinem eigenen Computer braucht deine Machine eine der folgenden Optionen:

- Eine ChatGPT-Anmeldung: in den Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. In der Leiste wird darauf hingewiesen. Wenn beides eingerichtet ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Nach einem Neustart oder einer neuen Anmeldung kann es ein oder zwei Minuten dauern, bis sie wieder erscheint. Dein Audio wird direkt von deinem Browser an OpenAI oder für die enthaltenen Minuten an Microsoft Azure übertragen.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Schalte es in der Desktop-App in den Einstellungen deines Computers ein. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht wird es von einer anderen App verwendet. Schließe die App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von „Sprechen“ hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **„Sprechen“ wurde von selbst beendet**: Der Sprachdienst hat den Anruf beendet. Du hörst zwei kurze Töne. The Machine sagt dir, ob noch etwas gesendet wird. Starte erneut, um weiterzusprechen.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder schreib im Chat.
