---
title: Spracheingabe
area: cards
summary: Sprich, statt zu tippen. Was du sagst, erscheint im Nachrichtenfeld, damit du es prüfen kannst. Gesendet wird nichts.
covers: voice-input
code: voice_input.py, voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2286de272ef11d1e
---
## Sprich, statt zu tippen

Tippe in einem Nachrichtenfeld auf das Mikrofon: im Chat einer Aufgabe, bei **Neue Aufgabe**, **Hilfe** oder im Feld zum Ändern eines Entwurfs. Sprich und tippe dann auf das Häkchen. Oder halte das Mikrofon beim Sprechen gedrückt und lass es los, wenn du fertig bist.

Während die Aufnahme läuft, zeigt das Feld einen Timer und den bisher erkannten Text. Tippe auf das Kreuz, um die Aufnahme zu beenden, ohne etwas zu übernehmen. Nach 2 Minuten wird die Aufnahme automatisch beendet.

Der Text erscheint im Feld an der Stelle, an der dein Cursor war. Gesendet wird nichts: Lies den Text durch, ändere, was du möchtest, und sende ihn selbst.

## Wohin deine Stimme geht

Wähle die Option unter **Einstellungen**, **Allgemein**, **Spracheingabe**. Dort steht kurz, welche Option gerade verwendet wird.

- **Automatisch** (Standardeinstellung): OpenAI wandelt die Aufnahme in Text um, wenn deine Machine OpenAI verwendet (einen OpenAI-Schlüssel oder einen ChatGPT-Tarif, der Audio unterstützt). Andernfalls erledigt deine Machine das selbst, und die Aufnahme verlässt sie nie.
- **Auf dieser Machine**: immer auf deiner Machine, auch wenn OpenAI eingerichtet ist.
- **Mit OpenAI**: immer über OpenAI.

Die Aufnahme wird gelöscht, sobald der Text wieder da ist.

## Vorbereitung

Damit deine Machine Sprache selbst in Text umwandeln kann, lädt sie zunächst im Hintergrund ein Sprachmodell herunter (150 bis 500 MB), wenn gerade wenig los ist. In den Einstellungen steht währenddessen **Wird vorbereitet (im Hintergrund)**. Wenn OpenAI verwendet wird, wird dieser Schritt übersprungen.

Bis dahin verwendet **Automatisch** die Spracherkennung deines Browsers, sofern vorhanden, und weist unter dem Feld darauf hin. Manche Browser senden die Aufnahme an ihren Anbieter. Wenn **Auf dieser Machine** ausgewählt ist, wartet deine Aufnahme, und im Feld steht „Spracheingabe wird vorbereitet …“ mit der verbleibenden Zeit.

## Einstellungen

- **In Text umgewandelt**: **Automatisch**, **Auf dieser Machine** oder **Mit OpenAI**.
- **Genauigkeit** (nur auf deiner Machine): **Genauer** funktioniert für die meisten Sprachen am besten. **Schneller** ist zügiger, macht aber mehr Fehler. Auf einer Standard-Machine ist diese Option standardmäßig ausgewählt.
- **Sprache**: **Erkennen** funktioniert mit jeder App-Sprache. Wenn du deine Sprache auswählst, geht es etwas schneller.

Wenn du stattdessen laut mit The Machine sprechen möchtest, lies [Live sprechen](talk-live.md).

## Wenn es nicht funktioniert

- **Das Mikrofon ist gesperrt**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Browsereinstellungen. In der Handy-App findest du die Einstellung unter den App-Berechtigungen.
- **Das Mikrofon ist für The Machine deaktiviert**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Kein Mikrofon gefunden**: Schließe ein Mikrofon an und versuche es noch einmal.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht wird es gerade von einer anderen App verwendet. Schließe diese App und versuche es noch einmal.
- **Deine Machine ist nicht erreichbar**: Deine Aufnahme bleibt erhalten und wird transkribiert, sobald deine Machine wieder erreichbar ist. Wenn du es früher versuchen möchtest, tippe auf **Jetzt versuchen**.
- **Ich habe nichts verstanden**: Sprich näher ans Mikrofon oder etwas länger.
