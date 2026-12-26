---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: f6249e74b461e3b2
---
## Ein Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff auf das Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, den Entwurf und den Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Die Uhrzeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Auf einer von uns gehosteten Machine mit der neueren Stimme spricht sie nur eine Sprache: die unter „Spracheingabe“ eingestellte oder andernfalls die Sprache der App. Bitte sie um eine andere Sprache, wechselt sie. Husten, Geräusche und andere Sprachen lösen keine Antwort aus und erscheinen nicht im Transkript.

In der Leiste gibt es **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute wird ein Countdown angezeigt. Starte einfach ein neues Gespräch, um weiterzumachen.

## Alle deine Aufgaben durchgehen

Tippe in der Seitenleiste auf **Sprechen** (auf einem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** einzeln durch, in der Reihenfolge deiner Liste. Bei einer Aufgabe mit dem Status **Wird vorbereitet…** sagt sie dir Bescheid, sobald sie bereit ist.

Fürs Sprechen gibt es eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**. Während deine Machine an der Aufgabe arbeitet, wird sie unten durch den Roboter dargestellt, darunter steht, woran er gerade arbeitet, zum Beispiel „Entwurf wird geschrieben“.

Bitte The Machine, einen Entwurf vorzulesen, zu ändern, zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu gehen. Was du über eine Aufgabe sagst, kommt in ihren Chat. In einer Gesprächspause weist The Machine auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu …“, um eine Aufgabe hinzuzufügen, ohne deinen Platz zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail mit wenigen Worten und fragt, was sie damit machen soll. Antworte wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, wenn du sie auslassen möchtest. The Machine wiederholt deine Auswahl und speichert sie erst, wenn du eindeutig zustimmst, zum Beispiel mit **Auswahl speichern**. Bis dahin wird nichts geändert.

Ein Schritt, der sich nicht per Sprache erledigen lässt, etwa **Behalten** oder **Abbrechen** bei Abos, eine Anmeldung oder ein Entwurf zum Kopieren, muss am Bildschirm erledigt werden. The Machine sagt dir das und macht weiter. Als erledigt markieren und zurückstellen funktioniert weiterhin.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann die Nachrichten direkt vor und nach einer Nachricht vorlesen oder Nachrichten danach auflisten, wer sie wann gesendet hat. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch Aufgaben unter **Erledigt / verworfen**. Bei allen anderen Fragen gibt sie die Frage an den Chat einer neuen Aufgabe weiter und nennt dir die Antwort.

The Machine merkt sich eure früheren Gespräche. Frag zum Beispiel „Was hatte ich zum Offsite entschieden?“, und sie sagt es dir, einschließlich des Zeitpunkts. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone stoppt es, wenn die App nicht mehr auf dem Bildschirm angezeigt wird.

Wenn du die Seite neu lädst oder schließt, wird das Gespräch beendet. Ist es noch auf einem anderen Gerät geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, die **Sprechen**-Kachel oder die Assistenz-Taste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers)) das vollständige Sprechen über die Seitenleiste. Dabei geht The Machine die Aufgaben unter **Für dich** einzeln durch, bearbeitet Entwürfe und Nachschlagefragen, erinnert sich an frühere Gespräche und führt „ausführen“ sowie „Fehler melden“ aus. Wenn du eine Aufgabe auf der Uhr öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe zu besprechen.

Für den Ton werden das Mikrofon und der Lautsprecher der Uhr verwendet oder, falls verbunden, Bluetooth-Kopfhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr gilt nicht als Entwurf, den du auf dem Bildschirm angesehen hast. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Deine eindeutige Zustimmung ist erforderlich. **Rückgängig** wird auf dem Uhrbildschirm und per Sprache heruntergezählt. Zu lange Entwürfe müssen am Bildschirm bearbeitet werden. Auf der Uhr werden **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und der Countdown der letzten Minute angezeigt. Das Gespräch läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App](wear-os.md).

## Um etwas bitten und mit Zustimmung senden

Bitte The Machine um etwas, zum Beispiel „schreib eine Antwort, dass Donnerstag passt“. The Machine übergibt die Bitte an den Chat der Aufgabe, als hättest du sie selbst eingetippt. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie gerade etwas erledigt, und du kannst weiterreden. Sobald die Antwort fertig ist, sagt The Machine dir Bescheid und nennt dir auch die Quelle.

Sag Bescheid, wenn du einen Entwurf senden möchtest. The Machine liest ihn vor, einschließlich der Empfänger, aller Cc- und Bcc-Empfänger, des Betreffs, möglicher Dateien und des Textes. Dann fragt sie zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Stimme eindeutig zu, zum Beispiel mit „Ja, senden“, und der Entwurf wird gesendet.

- Es wird genau der Entwurf gesendet, den The Machine vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links auslässt, wird nichts gesendet und sie sagt dir, was gefehlt hat. Wird etwas zweimal ausgelassen, wartet der Entwurf am Bildschirm auf dich. Ändert sich der Entwurf, wird er erneut vorgelesen und The Machine fragt noch einmal nach.
- Ein Entwurf, der zu lang zum Vorlesen ist (über 4.000 Zeichen oder über 20 Personen), wartet am Bildschirm auf dich. Wenn du eine Frage nicht innerhalb von 3 Minuten beantwortest, läuft sie ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Das Gleiche gilt für andere Schritte einer Aufgabe, etwa Termine hinzufügen, Personen einladen oder ein Linear-Ticket ändern. The Machine sagt, was passieren wird. Eine Zustimmung kann für mehrere Schritte gelten.
- Auf die Frage „Was habe ich gesendet?“ liest The Machine die gesendete Nachricht vor.
- Für manche Dinge brauchst du weiterhin den Bildschirm, etwa zum Anmelden, Absenden eines Formulars oder Übergeben einer Aufgabe an ein Teammitglied. The Machine sagt dir vorher Bescheid. Die Schaltfläche befindet sich auf der dazugehörigen Karte.
- Sag „alle bereiten senden“, und The Machine nennt alle Empfänger in einer Frage. Mit einer Zustimmung werden alle Entwürfe gesendet.
- Nach deiner Zustimmung zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ und bei der Aufgabe wird **Gesendet an** mit der Person und der Uhrzeit angezeigt. Wenn das Senden fehlschlägt, sagt Sprechen dir warum. Frag jederzeit „Wurde es gesendet?“: The Machine prüft es und rät nicht.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie mit **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Eine Stimme auswählen

Wähle unter **Einstellungen** > **Allgemein** > **Spracheingabe** eine **Stimme** aus und tippe auf „Wiedergabe“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter dem Eintrag **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing ist eine Ausnahme. Diese Vorschau ist standardmäßig deaktiviert. Dabei übst du mit einer simulierten Gesprächsseite. Das Gespräch wird nicht gespeichert und The Machine kann nichts nachschlagen oder senden ([Kalender](calendar.md)).

## Voraussetzungen

Auf einer von uns gehosteten Machine funktioniert Live sprechen mit jeder KI. Pro Monat sind 60 Minuten enthalten.

- Beim ersten Mal fragt The Machine, ob deine Stimme an Microsoft Azure übertragen werden darf.
- Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, wie viele Minuten übrig sind. Wenn noch 10 Minuten übrig sind, sagt The Machine dir Bescheid.
- Am 1. kommen neue Minuten dazu. Bis dahin kannst du weiterhin das Mikrofon in einem Chat verwenden.
- Mit einem eigenen OpenAI-API-Schlüssel läuft Sprechen weiter, sobald die enthaltenen Minuten aufgebraucht sind. OpenAI berechnet die Nutzung pro Minute. Die Leiste weist darauf hin.

Auf deinem eigenen Computer braucht deine Machine eine der folgenden Voraussetzungen:

- Ein ChatGPT-Konto: in den Tarifen enthalten, die es unterstützen.
- Ein OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. Die Leiste weist darauf hin. Wenn beides vorhanden ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Nach einem Neustart oder einer neuen Anmeldung kann es ein bis zwei Minuten dauern, bis sie wieder erscheint. Dein Ton geht direkt vom Browser an OpenAI oder für die enthaltenen Minuten an Microsoft Azure.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in den Einstellungen deines Computers, wenn du die Desktop-App verwendest. Auf einem Mac: Systemeinstellungen > Datenschutz & Sicherheit > Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht wird es von einer anderen App verwendet. Schließe die App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Die Verbindung zu Live sprechen wurde unterbrochen**: Starte das Gespräch noch einmal. Das Gesagte bleibt im Chat.
- The Machine sagt, dass sie dich nicht verstehen konnte: Überprüfe dein Mikrofon oder schreib im Chat.
