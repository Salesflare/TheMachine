---
title: Spracheingabe
area: cards
summary: Sprich statt zu tippen. Deine Worte erscheinen zum Prüfen im Nachrichtenfeld. Gesendet wird nichts.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 9dc9d7a919be8e9e
---
## Sprich statt zu tippen

Tippe im Nachrichtenfeld auf das Mikrofon: im Chat einer Aufgabe, bei **Neue Aufgabe**, **Hilfe** oder im Feld zum Bearbeiten eines Entwurfs. Sprich und tippe dann auf das Häkchen. Oder halte das Mikrofon gedrückt, während du sprichst, und lass los, wenn du fertig bist.

Während die Aufnahme läuft, zeigt das Feld einen Timer und was bisher erkannt wurde. Tippe auf das Kreuz, um die Aufnahme zu beenden, ohne etwas zu übernehmen. Nach 2 Minuten wird sie automatisch beendet.

Der Text erscheint an der Stelle im Feld, an der dein Cursor stand. Es wird nichts gesendet: Lies den Text durch, ändere, was du möchtest, und sende ihn selbst.

## Wo deine Stimme verarbeitet wird

Wähle die Einstellung unter **Einstellungen**, **Allgemein** und **Spracheingabe**. Dort steht kurz, welche Option gerade verwendet wird.

- **Automatisch** (Standardeinstellung): OpenAI wandelt die Aufnahme in Text um, wenn deine Machine OpenAI nutzt (mit einem OpenAI-Schlüssel oder einem ChatGPT-Abo, das Audio unterstützt). Andernfalls erledigt deine Machine das selbst und die Aufnahme verlässt sie nie.
- **Auf dieser Machine**: Die Aufnahme wird immer auf deiner Machine verarbeitet, auch wenn OpenAI eingerichtet ist.
- **Mit OpenAI**: Die Aufnahme wird immer von OpenAI verarbeitet.

Die Aufnahme wird gelöscht, sobald der Text zurück ist.

## Vorbereitung

Damit deine Machine Sprache selbst in Text umwandeln kann, lädt sie zunächst im Hintergrund ein Sprachmodell herunter (150 bis 500 MB), wenn gerade wenig los ist. Währenddessen steht in den Einstellungen **Wird im Hintergrund vorbereitet**. Wenn OpenAI verwendet wird, wird dieser Schritt übersprungen.

Bis dahin nutzt **Automatisch** die Spracherkennung deines Browsers, falls vorhanden. Das wird unter dem Feld angezeigt. Manche Browser senden die Aufnahme an den jeweiligen Anbieter. Wenn **Auf dieser Machine** ausgewählt ist, wartet deine Aufnahme und im Feld steht „Sprache wird vorbereitet …“ mit der verbleibenden Zeit.

## Einstellungen

- **In Text umgewandelt**: **Automatisch**, **Auf dieser Machine** oder **Mit OpenAI**.
- **Genauigkeit** (nur auf deiner Machine): **Genauer** funktioniert für die meisten Sprachen am besten. **Schneller** ist flotter, macht aber mehr Fehler und ist die Standardeinstellung auf einer Standard-Machine.
- **Sprache**: **Erkennen** funktioniert mit allen App-Sprachen. Wenn du deine Sprache auswählst, geht es etwas schneller.
- **Deine Stimme** (nur mit aktiviertem Experiment für Sprachlabels bei [Den ganzen Tag zuhören](wear-os.md#listen-all-day)): Das hat deine Machine aus deinen Clips gelernt, damit ihre Notizen erkennen, was du gesagt hast. Mit **Löschen** wird dieses Wissen entfernt.

Wenn du stattdessen laut mit The Machine sprechen möchtest, lies [Live sprechen](talk-live.md).

## Wenn es nicht funktioniert

Wenn beim Tippen auf das Mikrofon nichts passiert, prüfe zuerst die ersten beiden Punkte.

- **Das Mikrofon ist blockiert**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Browsereinstellungen. In der Handy-App findest du die Berechtigung in den App-Einstellungen.
- **Das Mikrofon ist für The Machine ausgeschaltet**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf dem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Kein Mikrofon gefunden**: Schließe ein Mikrofon an und versuche es noch einmal.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht wird es gerade von einer anderen App verwendet. Schließe die App und versuche es noch einmal.
- **Deine Machine ist nicht erreichbar**: Deine Aufnahme bleibt gespeichert und wird in Text umgewandelt, sobald deine Machine wieder erreichbar ist. Wenn du es früher versuchen möchtest, tippe auf **Jetzt versuchen**.
- **Ich habe nichts verstanden**: Sprich näher ans Mikrofon oder etwas länger.
