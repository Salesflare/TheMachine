---
title: Live sprechen
area: cards
summary: Ein gesprochenes Gespräch mit The Machine über eine Aufgabe, mit der Stimme von OpenAI. Es findet im Chat der Aufgabe statt. Einen Entwurf sendet The Machine erst, wenn du zustimmst.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c29de216450f0302
---
## Gespräch starten

Tippe im Chat einer Aufgabe auf die Wellen neben dem Mikrofon und erlaube den Zugriff auf das Mikrofon, falls du dazu aufgefordert wirst. Wenn in der Leiste **Live** steht, sprich wie bei einem Anruf. The Machine antwortet laut. Sprich dazwischen, um sie zu unterbrechen.

The Machine kennt diese Aufgabe: ihre Nachrichten, ihren Entwurf und ihren Chat. Außerdem kann sie deine anderen Aufgaben nachschlagen. Sag „als erledigt markieren“, „bis morgen um 9 Uhr zurückstellen“ oder „nicht nötig“, und sie führt es aus. Sag direkt danach „nein, nicht das“, um es rückgängig zu machen. Die Zeiten richten sich nach der Zeitzone deiner [Arbeitszeiten](work-hours.md).

The Machine hört in der Sprache der App und in den Sprachen zu, die dein Browser auflistet. Husten, Geräusche und andere Sprachen bleiben unbeantwortet und erscheinen nicht im Transkript.

In der Leiste findest du **Stummschalten** und **Beenden**. Verabschiede dich, und das Gespräch endet von selbst. Ein Gespräch dauert höchstens 10 Minuten. In der letzten Minute läuft ein Countdown. Starte erneut, um weiterzusprechen.

## Über alle deine Aufgaben sprechen

Tippe in der Seitenleiste auf **Sprechen** (auf dem Handy im Menü). The Machine sagt dir, wie viele Aufgaben anstehen, und geht die Aufgaben unter **Für dich** einzeln durch, in der Reihenfolge, in der sie in deiner Liste angezeigt werden. Sie sagt dir Bescheid, wenn eine Aufgabe mit dem Status **Wird vorbereitet…** bereit ist.

Sprechen hat eine eigene Seite: Die aktuelle Aufgabe steht ganz oben, mit ihrem Entwurf und **Chat öffnen**.

Bitte The Machine, einen Entwurf vorzulesen, zu ändern, eine Aufgabe zurückzustellen, als erledigt zu markieren oder zur nächsten Aufgabe zu gehen. Was du über eine Aufgabe sagst, kommt in ihren Chat. In einer Gesprächspause weist The Machine dich auf neue Aufgaben hin. Sag „füge eine Aufgabe hinzu zu …“, um eine Aufgabe hinzuzufügen, ohne den Überblick zu verlieren.

Frag nach einer Person, Organisation, einem Projekt, einer Besprechung oder einem Versprechen. The Machine sucht danach und zeigt dir die Ergebnisse. Sie kann Aufgaben auch verwerfen, umbenennen oder wieder öffnen, auch solche unter **Erledigt / verworfen**. Bei allen anderen Fragen leitet sie sie an den Chat einer neuen Aufgabe weiter und sagt dir die Antwort.

The Machine erinnert sich an frühere Gespräche mit dir. Frag „Was habe ich zum Offsite entschieden?“, und sie sagt es dir und wann du es gesagt hast. Das geht nur über **Sprechen** in der Seitenleiste.

Du kannst in der Zwischenzeit andere Seiten öffnen. Die Leiste bleibt unten sichtbar, und über **Sprechen** kommst du zurück. Dieses Gespräch dauert höchstens 30 Minuten. Auf Computern und Android läuft es im Hintergrund weiter. Auf dem iPhone endet es, sobald die App nicht mehr auf dem Bildschirm ist.

## Um Dinge bitten und mit Zustimmung senden

Bitte The Machine um etwas, zum Beispiel: „Schreib eine Antwort, dass Donnerstag passt.“ Sie leitet deine Bitte an den Chat der Aufgabe weiter, als hättest du sie dort eingegeben. Für den Chat gelten die üblichen Regeln.

Der Chat kann auch Informationen nachschlagen, zum Beispiel die Öffnungszeiten eines Geschäfts. Er zeigt dir, dass er gerade etwas nachschlägt, während du weiterreden kannst. Sobald die Antwort bereit ist, sagt The Machine dir Bescheid und nennt dir die Quelle.

Sag Bescheid, wenn du einen Entwurf senden möchtest. The Machine liest ihn laut vor, einschließlich Empfänger, aller Cc- und Bcc-Empfänger, Betreff, Dateien und Text, und fragt zum Beispiel: „Diese Antwort per E-Mail an Sam senden?“ Das funktioniert auch, wenn dein Handy in der Tasche ist. Sag eindeutig Ja, zum Beispiel „Ja, senden“, und der Entwurf wird gesendet.

- The Machine sendet genau den Entwurf, den sie vorgelesen hat. Wenn sie eine Person, einen Cc- oder Bcc-Empfänger, eine Datei, einen Betrag, ein „nicht“ oder den Verweis auf einen Link ausgelassen hat, wird nichts gesendet. Sie sagt dir, was gefehlt hat. Fehlt etwas zweimal, wartet der Entwurf auf dem Bildschirm auf dich. Ändert sich der Entwurf, liest The Machine ihn erneut vor und fragt wieder nach.
- Ein Entwurf, der zu lang zum Vorlesen ist (mehr als 4.000 Zeichen oder mehr als 20 Personen), wartet auf dem Bildschirm auf dich. Eine Frage, die du nicht innerhalb von 3 Minuten beantwortest, läuft ab.
- Ohne ein eindeutiges Ja wird nichts gesendet.
- Einen Entwurf, den du bereits gesehen oder gehört hast, liest The Machine nicht erneut vor. Sie fragt nur, zum Beispiel: „An Pat senden?“.
- Sag „alle bereiten Entwürfe senden“, und The Machine nennt alle Empfänger in einer Frage. Mit einem Ja sendet sie alle Entwürfe.
- Nach deinem Ja zeigt Sprechen **Rückgängig** mit einem Countdown an. Tippe darauf oder sag „rückgängig“ oder „warte“.
- Nach dem Senden sagt Sprechen „Gesendet.“ und bei der Aufgabe wird **Gesendet an** die betreffende Person mit der Uhrzeit angezeigt. Falls das Senden fehlschlägt, sagt Sprechen warum. Frag jederzeit „Wurde es gesendet?“. The Machine prüft es und rät nie.

Du kannst auch auf **Freigeben** tippen.

Sag „ausführen“, um The Machine mit der Aufgabe zu starten, wie mit **Ausführen**. Sag „Fehler melden“, um einen Fehlerbericht zu senden, wie über **Fehler melden** in der Hilfe.

## Stimme auswählen

Wähle in **Einstellungen** unter **Allgemein** bei **Spracheingabe** eine **Stimme** aus und tippe auf „Abspielen“, um sie anzuhören. **Cedar** ist die Standardstimme. Die Cove-Stimme von ChatGPT ist nicht verfügbar.

## Ein Eintrag im Chat

Alles Gesagte erscheint im Chat der Aufgabe unter der Zeile **Live gesprochen**, damit du es später nachlesen kannst.

## Voraussetzungen

Live sprechen verwendet die Stimme von OpenAI. Deine Machine benötigt daher eine der folgenden Optionen:

- Eine Anmeldung bei ChatGPT: in den Tarifen enthalten, die sie anbieten.
- Einen OpenAI-API-Schlüssel: OpenAI berechnet die Nutzung pro Minute. In der Leiste wird darauf hingewiesen. Wenn beides eingerichtet ist, verwendet deine Machine den Schlüssel.

Unter **Einstellungen** > **Allgemein** > **Spracheingabe** siehst du, ob Live sprechen bereit ist. Ohne OpenAI wird das Wellensymbol nicht angezeigt. Deine Audiodaten gehen direkt von deinem Browser an OpenAI.

## Wenn etwas nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Browsereinstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Das Mikrofon konnte nicht gestartet werden**: Möglicherweise verwendet eine andere App das Mikrofon. Schließe diese App und versuche es erneut.
- **Live sprechen konnte nicht gestartet werden**: Überprüfe deine ChatGPT-Anmeldung oder deinen OpenAI-Schlüssel und versuche es erneut.
- **Der Start von Live sprechen hat zu lange gedauert** oder die KI auf deiner Machine **antwortet nicht**: Versuche es in einer Minute noch einmal.
- **Live sprechen hat die Verbindung verloren**: Starte erneut. Was gesagt wurde, bleibt im Chat.
- Wenn The Machine sagt, dass sie dich nicht verstehen kann, überprüfe dein Mikrofon oder schreib im Chat.
