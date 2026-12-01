---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es läuft im Chat der Aufgabe. Einen Entwurf sendet The Machine erst, wenn du zustimmst.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: eff30f82125089cc
---
## Ein Gespräch starten

Tippe im Chat einer Aufgabe auf die Welle neben dem Mikrofon und erlaube den Zugriff aufs Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Telefonat. The Machine antwortet laut. Sprich einfach dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, den Entwurf und den Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und The Machine führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Die Zeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört auf die Sprache der App und auf die Sprachen, die dein Browser aufführt. Husten, Geräusche und andere Sprachen werden nicht beantwortet und erscheinen nicht im Transkript.

Die Leiste enthält **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert höchstens 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Alle deine Aufgaben durchsprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** nacheinander durch, in der Reihenfolge deiner Liste. Sie sagt dir Bescheid, wenn eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Sprechen hat eine eigene Seite: Die aktuelle Aufgabe steht oben, zusammen mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen oder zu ändern, die Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu wechseln. Was du über eine Aufgabe sagst, erscheint in ihrem Chat. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu …“, um eine hinzuzufügen, ohne deine Stelle zu verlieren.

Frag nach einer Person, Organisation, einem Projekt, Meeting oder Versprechen, und The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann Aufgaben auch verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allen anderen Fragen übergibt sie diese an den Chat einer neuen Aufgabe und nennt dir die Antwort.

The Machine erinnert sich an frühere Gespräche mit dir. Frag „Was habe ich zum Offsite entschieden?“, und sie sagt es dir und wann du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst währenddessen andere Seiten öffnen: Die Leiste bleibt unten, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone wird es beendet, sobald die App nicht mehr auf dem Bildschirm ist.

## Aufgaben stellen und erst nach Zustimmung senden

Bitte The Machine um etwas, zum Beispiel „Schreib eine Antwort, dass Donnerstag passt“. Sie leitet deine Bitte an den Chat der Aufgabe weiter, als hättest du sie selbst eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. The Machine zeigt an, dass sie daran arbeitet, und du kannst weiterreden. Sobald die Antwort fertig ist, sagt The Machine dir Bescheid und zeigt, wo sie die Information gefunden hat.

Sag, wenn du einen Entwurf senden möchtest. The Machine liest ihn laut vor, einschließlich Empfänger, Betreff und Text, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird verschickt.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sich der Entwurf ändert, liest sie ihn erneut vor und fragt noch einmal. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne eindeutiges Ja wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht noch einmal vor. Sie fragt nur, zum Beispiel: „An Pat senden?“
- Sag „Alle bereiten Entwürfe senden“, und The Machine nennt alle Empfänger in einer Frage. Ein Ja sendet alle Entwürfe.
- Nach deinem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „Rückgängig“ oder „Warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ und bei der Aufgabe wird **Gesendet an** die entsprechende Person samt Uhrzeit angezeigt. Falls das Senden fehlgeschlagen ist, nennt Sprechen den Grund. Frag jederzeit „Wurde es gesendet?“: The Machine prüft es und rät nie.

Du kannst auch auf **Freigeben** tippen.

Sag „Ausführen“, um The Machine mit der Aufgabe zu beauftragen, so wie über **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Eine Stimme auswählen

Wähle unter **Einstellungen**, **Allgemein** und **Spracheingabe** eine **Stimme** aus und tippe auf Wiedergabe, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter einer Zeile mit **Live gesprochen**, damit du es später nachlesen kannst.

## Was du brauchst

Live sprechen verwendet die Stimme von OpenAI. Deine Machine braucht dafür eine der folgenden Optionen:

- Eine Anmeldung bei ChatGPT: in den Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. Die Leiste zeigt das an. Wenn beides eingerichtet ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen**, **Allgemein** und **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird die Welle nicht angezeigt. Dein Audio geht direkt von deinem Browser an OpenAI.

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Mikrofonzugriff für diese Website in den Einstellungen deines Browsers.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise wird es von einer anderen App verwendet. Schließe diese App und versuche es noch einmal.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es noch einmal.
- **Der Start von Sprechen hat zu lange gedauert** oder **die KI auf deiner Machine antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Was gesagt wurde, bleibt im Chat.
- The Machine sagt, dass sie dich nicht versteht: Überprüfe dein Mikrofon oder tippe deine Nachricht im Chat ein.
