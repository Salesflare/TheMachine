---
title: Wähle deine KI auf deinem eigenen Computer
area: getting-started
summary: Dein ChatGPT-Abo, dein Claude-Abo oder ein API-Schlüssel auf einer Machine, die du selbst betreibst.
covers: self-hosted
code: machine/engine/own_ai.py, machine/app/own_ai.py, dashboard/settings-own-ai.js
order: 3
translated: 4e92441e62c97326
---
Auf deinem eigenen Computer ohne OpenClaw wählst du unter **Einstellungen** bei **Modell** die KI aus. Solange keine ausgewählt ist, steht im Dashboard **KI auswählen**.

- **Mit ChatGPT fortfahren**: dein ChatGPT-Abo. Aktiviere auch **Auch für Aufgaben, die sie selbst erledigt**. Ohne diese Option wird nichts für dich geprüft oder vorbereitet.
- **Claude verwenden**: dein Claude-Abo über Claude Code auf dem Computer deiner Machine. Installiere Claude Code dort und melde dich zuerst an.
- **API-Schlüssel**: von Anthropic, OpenAI, Google Gemini, Mistral oder OpenRouter. Wähle den Anbieter aus, füge den Schlüssel ein und klicke auf **Diesen Schlüssel verwenden**. Du bezahlst den Anbieter für die Nutzung deiner Machine. Der Schlüssel bleibt auf diesem Computer und wird dir nie wieder angezeigt.

Deine Machine testet eine neue Auswahl zuerst mit einer kurzen Frage. Wenn keine Antwort kommt, erklärt sie warum und behält die bisherige KI bei.

Im Terminal macht `assistant ai` dasselbe.
