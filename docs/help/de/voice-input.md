---
title: Spracheingabe
area: cards
summary: Sprich statt zu tippen. Deine Worte erscheinen im Nachrichtenfeld, damit du sie prüfen kannst. Gesendet wird nichts.
covers: voice-input
code: machine/voice/voice_input.py, machine/voice/voice_worker.py, dashboard.html
order: 7
keywords: voice, dictate, dictation, speak, talk, microphone, mic, speech, transcribe
translated: 2643a776bdb3c086
---
## Sprich statt zu tippen

Tippe im Nachrichtenfeld auf das Mikrofon: im Chat einer Aufgabe, bei **Neue Aufgabe**, unter **Hilfe** oder im Feld zum Bearbeiten eines Entwurfs. Sprich und tippe dann auf das Häkchen. Oder halte das Mikrofon gedrückt, während du sprichst, und lass los, wenn du fertig bist.

Während die Aufnahme läuft, zeigt das Feld einen Timer und was bisher erkannt wurde. Tippe auf das Kreuz, um die Aufnahme zu beenden, ohne etwas zu übernehmen. Nach 2 Minuten stoppt sie automatisch.

Der Text erscheint im Feld an der Stelle, an der dein Cursor war. Gesendet wird nichts: Lies den Text, ändere, was du möchtest, und sende ihn selbst.

## Wohin deine Stimme geht

Wähle die Einstellung unter **Einstellungen**, **Allgemein**, bei **Spracheingabe**. Dort steht kurz, welche Option gerade verwendet wird.

- **Automatisch** (Standardeinstellung): OpenAI wandelt die Aufnahme in Text um, wenn deine Machine OpenAI nutzt (einen OpenAI-Schlüssel oder einen ChatGPT-Tarif, der Audio unterstützt). Andernfalls übernimmt deine Machine die Umwandlung selbst, und die Aufnahme verlässt sie nie.
- **Mit Microsoft Azure**: Auf einer gehosteten Machine ohne OpenAI oder mit deinem eigenen Azure-Schlüssel für Live sprechen fragt **Automatisch** möglicherweise einmal, ob das, was du sagst, zur Umwandlung in Text an Microsoft Azure gesendet werden darf. Wir speichern die Aufnahme nicht. Sprachnachrichten an deinen eigenen Telegram-Bot und WhatsApp-Sprachnachrichten werden dann genauso verarbeitet, bis zu 300 Minuten im Monat. Danach übernimmt deine Machine die Umwandlung bis zum 1. Mit deinem eigenen Schlüssel gibt es keine solche Begrenzung. Wähle **Auf dieser Machine lassen**, und nichts wird dorthin gesendet. Bei [Den ganzen Tag zuhören](wear-os.md#listen-all-day) geschieht das nie.
- **Auf dieser Machine**: Die Umwandlung erfolgt immer auf deiner Machine, auch wenn OpenAI eingerichtet ist. Das gilt auch für Sprachnachrichten an [deinen eigenen Telegram-Bot](telegram.md).
- **Mit OpenAI**: Die Umwandlung erfolgt immer durch OpenAI.

Ohne OpenClaw wird zuerst ein Sprach-zu-Text-Modell verwendet, das du für deine eigene KI-Adresse angegeben hast, sobald es eine kurze Testaufnahme transkribiert hat. Ein ChatGPT-Tarif allein reicht dann nicht aus, also übernimmt deine Machine die Umwandlung.

Die Aufnahme wird gelöscht, sobald der Text zurück ist.

## Vorbereitung

Damit deine Machine Sprache selbst in Text umwandelt, lädt sie zuerst im Hintergrund ein Sprachmodell herunter (40 bis 500 MB), wenn sie gerade wenig zu tun hat. Unter **Einstellungen** steht währenddessen **Wird vorbereitet (im Hintergrund)**. Wenn OpenAI verwendet wird, entfällt dieser Schritt.

Bis dahin verwendet **Automatisch** die Spracherkennung deines Browsers, sofern vorhanden. Darauf wird unter dem Feld hingewiesen. Manche Browser senden die Aufnahme an ihren Hersteller. Wenn **Auf dieser Machine** ausgewählt ist, wartet deine Aufnahme, und im Feld steht „Sprache wird vorbereitet …“ mit der verbleibenden Zeit.

## Einstellungen

- **In Text umgewandelt**: **Automatisch**, **Auf dieser Machine** oder **Mit OpenAI**.
- **Genauigkeit** (auf deiner Machine, wenn mehrere Modelle verfügbar sind): **Genauer** funktioniert für die meisten Sprachen am besten. **Schneller** ist schneller, macht aber mehr Fehler und ist auf einer Machine mit der Sicherheitsstufe Standard die Standardeinstellung.
- **Sprache**: **Erkennen** funktioniert mit allen App-Sprachen. Wenn du deine Sprache auswählst, geht es etwas schneller.
- **Deine Stimme** (nur wenn das Experiment mit Stimmkennzeichnungen für [Den ganzen Tag zuhören](wear-os.md#listen-all-day) aktiviert ist): Hier siehst du, was deine Machine aus deinen Aufnahmen gelernt hat, damit ihre Notizen erkennen, was du gesagt hast. Mit **Löschen** vergisst sie es.

Wenn du stattdessen laut mit The Machine sprechen möchtest, lies [Live sprechen](talk-live.md).

## Wenn es nicht funktioniert

Wenn beim Tippen auf das Mikrofon nichts passiert, prüfe zuerst die ersten beiden Punkte.

- **Das Mikrofon ist gesperrt**: Erlaube den Zugriff auf das Mikrofon für diese Website in den Browsereinstellungen. In der Handy-App findest du die Berechtigung in den App-Einstellungen.
- **Das Mikrofon ist für The Machine deaktiviert**: Aktiviere es in der Desktop-App in den Einstellungen deines Computers. Auf einem Mac: Systemeinstellungen, Datenschutz & Sicherheit, Mikrofon.
- **Kein Mikrofon gefunden**: Schließe ein Mikrofon an und versuche es noch einmal.
- **Das Mikrofon konnte nicht gestartet werden**: Vielleicht wird es gerade von einer anderen App verwendet. Schließe diese App und versuche es noch einmal.
- **Deine Machine ist nicht erreichbar**: Deine Aufnahme bleibt erhalten und wird transkribiert, sobald deine Machine wieder erreichbar ist. Tippe auf **Jetzt versuchen**, wenn du es früher versuchen möchtest.
- **Es wurde nichts erkannt**: Sprich näher ans Mikrofon oder etwas länger.
