---
title: Spracheingabe
area: cards
summary: Sprich statt zu tippen. Was du sagst, erscheint im Nachrichtenfeld, wo du es prüfen kannst. Es wird nichts gesendet.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: e1ae832497bfb5fc
---
## Sprich statt zu tippen

Tippe im Nachrichtenfeld auf das Mikrofonsymbol: im Chat einer Aufgabe, bei **Neue Aufgabe**, unter **Hilfe** oder im Feld zum Ändern eines Entwurfs. Sprich und tippe dann auf das Häkchen. Oder halte das Mikrofonsymbol gedrückt, während du sprichst, und lass los, wenn du fertig bist.

Während die Aufnahme läuft, zeigt das Feld einen Timer und was bisher erkannt wurde. Tippe auf das Kreuz, um die Aufnahme zu beenden, ohne etwas zu übernehmen. Nach 2 Minuten wird die Aufnahme automatisch beendet.

Der Text erscheint im Feld an der Stelle, an der der Cursor stand. Es wird nichts gesendet: Lies den Text durch, ändere, was du möchtest, und sende ihn selbst.

## Wohin deine Stimme geht

Wähle die Option unter **Einstellungen**, **Allgemein** und **Spracheingabe**. Eine kurze Zeile darunter zeigt, welche Option gerade verwendet wird.

- **Automatisch** (Standardeinstellung): OpenAI wandelt die Aufnahme in Text um, wenn deine Machine OpenAI verwendet, also mit einem OpenAI-Schlüssel oder einem ChatGPT-Tarif, der Audio unterstützt. Andernfalls erledigt deine Machine das selbst, und die Aufnahme verlässt sie nie.
- **Auf dieser Machine**: Die Umwandlung erfolgt immer auf deiner Machine, auch wenn OpenAI eingerichtet ist.
- **Mit OpenAI**: Die Umwandlung erfolgt immer über OpenAI.

Die Aufnahme wird gelöscht, sobald der Text zurück ist.

## Vorbereitung

Damit deine Machine Sprache selbst in Text umwandeln kann, lädt sie zunächst im Hintergrund ein Sprachmodell herunter (150 bis 500 MB), wenn gerade wenig los ist. In den Einstellungen steht währenddessen **Wird im Hintergrund vorbereitet**. Bei Verwendung von OpenAI wird dieser Schritt übersprungen.

Bis dahin nutzt **Automatisch** die Spracherkennung deines Browsers, falls vorhanden. Das wird unter dem Feld angezeigt. Manche Browser senden die Aufnahme an ihren Anbieter. Wenn **Auf dieser Machine** ausgewählt ist, wartet die Aufnahme. Im Feld wird „Spracherkennung wird vorbereitet …“ mit der verbleibenden Zeit angezeigt.

## Einstellungen

- **In Text umgewandelt**: **Automatisch**, **Auf dieser Machine** oder **Mit OpenAI**.
- **Genauigkeit** (nur auf deiner Machine): **Genauer** funktioniert für die meisten Sprachen am besten. **Schneller** geht zügiger, macht aber mehr Fehler. Auf einer Standard-Machine ist diese Option standardmäßig ausgewählt.
- **Sprache**: **Erkennen** funktioniert für alle App-Sprachen. Deine Sprache auszuwählen ist etwas schneller.
- **Deine Stimme** (nur wenn das Experiment mit Sprachkennzeichnungen für [Den ganzen Tag zuhören](wear-os.md#listen-all-day) aktiviert ist): Hier siehst du, was deine Machine aus deinen Clips gelernt hat, damit ihre Notizen erkennen können, was du gesagt hast. Mit **Löschen** wird dieses Wissen gelöscht.

Wenn du stattdessen laut mit The Machine sprechen möchtest, lies [Live sprechen](talk-live.md).

## Wenn es nicht funktioniert

Wenn beim Tippen auf das Mikrofonsymbol nichts passiert, prüfe zuerst die ersten beiden Punkte.

- **Das Mikrofon ist gesperrt**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Einstellungen deines Browsers. In der Handy-App findest du die Berechtigung in den App-Einstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Kein Mikrofon gefunden**: Schließe ein Mikrofon an und versuche es erneut.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht wird es von einer anderen App verwendet. Schließe die App und versuche es erneut.
- **Deine Machine ist nicht erreichbar**: Die Aufnahme bleibt erhalten und wird verschriftlicht, sobald deine Machine wieder erreichbar ist. Um es früher zu versuchen, tippe auf „**Jetzt versuchen**“.
- **Es wurde nichts erkannt**: Sprich näher am Mikrofon oder etwas länger.
