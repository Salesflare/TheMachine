---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt und sendet einen Entwurf erst, wenn du zustimmst.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 2a4d5d30276a673f
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff aufs Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Für Uhrzeiten gilt die Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die in deinem Browser aufgeführt sind. Auf einer gehosteten Machine mit der neueren Stimme spricht sie eine Sprache: die für die Spracheingabe eingestellte Sprache oder, falls keine eingestellt ist, die Sprache der App. Bitte sie um eine andere Sprache, und sie wechselt. Husten, Geräusche und andere Sprachen bleiben unbeantwortet und werden nicht transkribiert.

Die Leiste enthält **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert bis zu 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine nennt die Anzahl der wartenden Aufgaben und geht sie einzeln durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, sobald eine mit **Wird vorbereitet…** markierte Aufgabe bereit ist.

Sprechen hat eine eigene Seite: Die aktuelle Aufgabe steht oben, mit ihrem Entwurf und **Chat öffnen**. Während deine Machine an der Aufgabe arbeitet, wird sie unten als Roboter angezeigt, darunter steht, was sie gerade tut, zum Beispiel „Entwurf wird geschrieben“.

Bitte sie, einen Entwurf vorzulesen oder zu ändern, eine Aufgabe zurückzustellen oder als erledigt zu markieren oder zur nächsten Aufgabe zu gehen. Was du über eine Aufgabe sagst, landet in ihrem Chat. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „eine Aufgabe hinzufügen: …“, um eine hinzuzufügen, ohne deine Stelle zu verlieren.

Beim Aufräumen von Spam oder Newslettern nennt The Machine jede E-Mail mit ein paar Worten und fragt, was sie tun soll. Antworte einfach wie einer Person: „alles Spam“, „die zweite behalten“ oder „überspringen“, wenn du sie so lassen möchtest. The Machine liest deine Auswahl vor und speichert sie erst, wenn du eindeutig zustimmst, zum Beispiel mit **Auswahl speichern**. Vorher wird nichts geändert.

Bei Schritten, die sich nicht per Sprache erledigen lassen, zum Beispiel Behalten oder Abbrechen bei Abos, eine Anmeldung oder ein zu kopierender Entwurf, sagt The Machine, dass du dafür den Bildschirm brauchst, und macht weiter. Aufgaben lassen sich weiterhin als erledigt markieren oder zurückstellen.

Frag nach einer Person, Organisation, einem Projekt, einem Meeting oder einem Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann auch vorlesen, was direkt vor oder nach einer Nachricht kam, oder Nachrichten nach Absender und Zeitpunkt auflisten. Außerdem kann sie Aufgaben verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei anderen Fragen übergibt sie sie dem Chat einer neuen Aufgabe und sagt dir die Antwort.

The Machine erinnert sich an frühere Gespräche mit dir. Frag „Was hatte ich zum Offsite entschieden?“, und sie sagt es dir und wann du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Währenddessen kannst du andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert bis zu 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, sobald die App nicht mehr auf dem Bildschirm ist.

Wenn du die Seite neu lädst oder schließt, wird Sprechen beendet. Ist es auf einem anderen Gerät noch geöffnet, wähle **Dort beenden und hier starten**.

## Auf deiner Uhr

Auf einer gekoppelten Wear OS-Uhr startet **Sprechen** auf dem Hauptbildschirm, über die **Sprechen**-Kachel oder mit der Assistententaste der Uhr (nach den [Sofortantworten](wear-os.md#instant-answers)) das vollständige Sprechen aus der Seitenleiste. Dabei geht The Machine die Aufgaben unter **Für dich** einzeln durch und kümmert sich um Entwürfe, Nachschlagen, frühere Gespräche, „ausführen“ und „Fehler melden“. Wenn du auf der Uhr eine Aufgabe öffnest, kannst du außerdem **Sprechen** wählen, um nur diese Aufgabe durchzugehen.

Der Ton wird über das Mikrofon und den Lautsprecher der Uhr wiedergegeben oder, falls verbunden, über Bluetooth-Ohrhörer. Die Live-Sitzung läuft in der gekoppelten Handy-App. Ist das Handy nicht verbunden, zeigt die Uhr **Handy nicht verbunden** an und startet nicht.

Sprechen auf der Uhr zählt nicht als Entwurf auf dem Bildschirm angesehen. Wenn du einen Entwurf selbst lesen möchtest, öffne ihn auf deinem Handy oder Computer.

Beim Senden gelten genau dieselben Regeln: Entwürfe werden vollständig vorgelesen, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes. Eine eindeutige Zustimmung ist erforderlich. **Rückgängig** zählt auf dem Bildschirm der Uhr und per Sprache herunter. Zu lange Entwürfe warten auf dem Bildschirm. Auf der Uhr werden **Live**, die aktuelle Aufgabe, **Stummschalten**, **Beenden** und der Countdown für die letzte Minute angezeigt. Sprechen läuft bei ausgeschaltetem Bildschirm weiter und endet, wenn du dich verabschiedest. Weitere Informationen findest du unter [Wear OS-App](wear-os.md).

## Dinge anfragen und mit Zustimmung senden

Bitte um etwas, zum Beispiel „Schreib eine Antwort, dass Donnerstag passt“, und The Machine gibt die Anfrage an den Chat der Aufgabe weiter, als hättest du sie selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Dinge nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie gerade sucht, während du weiterreden kannst. Sobald die Antwort bereit ist, nennt sie dir die Antwort und die Quelle.

Wenn du einen Entwurf senden möchtest, sag es. The Machine liest ihn vor (an wen er geht, einschließlich aller Cc- und Bcc-Empfänger, des Betreffs, der Dateien und des Textes) und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder das Ziel eines Links ausgelassen hat, wird nichts gesendet. Sie sagt dir, was ihr entgangen ist. Wird etwas zweimal übersehen, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest The Machine ihn erneut vor und fragt noch einmal.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4,000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutige Zustimmung wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“.
- Das gilt auch für andere Schritte einer Aufgabe, etwa Termine hinzufügen, Personen einladen oder ein Linear-Issue ändern. The Machine sagt, was passieren wird. Eine Zustimmung kann mehrere Schritte abdecken.
- Auf die Frage „Was habe ich gesendet?“ liest The Machine die gesendete Nachricht vor.
- Für ein paar Dinge brauchst du weiterhin den Bildschirm, zum Beispiel für eine Anmeldung, das Absenden eines Formulars oder die Übergabe an ein Teammitglied. The Machine sagt dir vorher Bescheid, und die Schaltfläche befindet sich auf der Karte.
- Sag „alle bereiten senden“, und The Machine nennt alle Empfänger in einer Frage. Mit einer Zustimmung sendet sie alle Entwürfe.
- Nach deiner Zustimmung zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ und die Aufgabe zeigt **Gesendet an** mit der Person und dem Zeitpunkt. Wenn das Senden fehlgeschlagen ist, sagt Sprechen warum. Frag jederzeit „Ist es gesendet?“. The Machine prüft es nach und rät nicht.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie bei **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle unter **Einstellungen**, **Allgemein** und **Spracheingabe** eine **Stimme** aus und tippe auf „Wiedergabe“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte landet im Chat der Aufgabe unter der Zeile **Live gesprochen**, damit du es später nachlesen kannst.

**Per Sprache üben** bei einem Meeting-Briefing (eine frühe Vorschau, standardmäßig deaktiviert) ist die Ausnahme: Dabei übst du mit einer simulierten Gegenseite. Es wird nichts gespeichert, und es lässt sich nichts nachschlagen oder senden ([Kalender](calendar.md)).

## Was du brauchst

Für Live sprechen wird die Stimme von OpenAI verwendet. Deine Machine braucht daher eine der folgenden Optionen:

- Eine ChatGPT-Anmeldung: in den Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute, und die Leiste weist darauf hin. Wenn beides eingerichtet ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Dein Audio wird direkt von deinem Browser an OpenAI übertragen.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Einstellungen deines Browsers.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise verwendet eine andere App das Mikrofon. Schließe diese App und versuche es erneut.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es erneut.
- **Der Start von Sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Gesagtes bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder schreib im Chat.
