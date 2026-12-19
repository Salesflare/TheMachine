---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, um deine Machine mit deinem ChatGPT-Abo zu nutzen und deine ChatGPT-Skills zu importieren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Deine Machine liest und entwirft dann Texte damit, und zwar über dein eigenes ChatGPT-Abo. Wir trainieren keine KI-Modelle. Anfragen gehen direkt an OpenAI und unterliegen deinem Konto und den Nutzungsbedingungen von OpenAI.

## Anmelden

Wähle auf einer gehosteten Machine auf der Einrichtungsseite **Mit ChatGPT anmelden**. Wenn du dich später abmeldest, wähle **ChatGPT erneut verbinden**.

**Schritt 1.** Öffne die [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Aktiviere ganz unten „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Ist die Option bereits aktiviert, fahre mit Schritt 2 fort. Wird sie nicht angezeigt? Dann nutzt du einen Arbeitsplan. Weiter unten erfährst du mehr.

**Schritt 2.** Wähle **Code kopieren und OpenAI öffnen** und füge den Code dort ein. Möchtest du ChatGPT doch nicht verwenden? Wähle **Etwas anderes verwenden**.

Wartest du nach etwa einer Minute immer noch? Überprüfe den Schalter noch einmal in den [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Ist der Code abgelaufen, wähle **Neuen Code erstellen**.

Wenn die Seite **Included AI verwenden** anbietet, wähle die Option, um ohne Anmeldung loszulegen. Included AI läuft in der EU auf Microsoft Azure OpenAI. Der Code bleibt unter **Auch ChatGPT verbinden** verfügbar. Bestätige ihn, dann übernimmt ChatGPT. Läuft der Code ab, läuft Included AI weiter und du kannst einen neuen Code anfordern.

Führe auf deinem eigenen Computer `openclaw models auth login` in einem Terminal aus.

## Arbeitspläne

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Arbeitsbereich, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, fordert die OpenAI-Seite dich auf, dich an die Verwaltung deines Arbeitsbereichs zu wenden. Außerdem läuft der Code auf deiner Einrichtungsseite ab.

Der Inhaber oder ein Administrator des Arbeitsbereichs aktiviert die Option in ChatGPT:

1. Öffne [Arbeitsbereichseinstellungen, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex and Work Local“).
3. Aktiviere „Mitgliedern die lokale Verwendung von Codex erlauben“ (oder „Mitgliedern die lokale Verwendung von Codex und Work erlauben“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Gib anschließend den Code ein oder wähle **Neuen Code erstellen**, wenn er abgelaufen ist. Bist du kein Administrator? Schick der zuständigen Person diese Schritte. In der Zwischenzeit kannst du mit **Included AI verwenden** ohne Anmeldung loslegen, sofern die Option auf deiner Einrichtungsseite angeboten wird.

## Nutzungslimits

Bei einem ChatGPT-Abo gibt es ein Limit für fünf Stunden und ein Wochenlimit. Unter **Einstellungen** > **Modell** siehst du, wie viel du von beiden Limits verbraucht hast und wann sie zurückgesetzt werden. Aufgaben im Hintergrund werden deutlich vor Erreichen eines Limits angehalten, damit genug Spielraum für deine eigenen Chats bleibt. Wenn du ein Limit erreichst, wird oben im Dashboard angezeigt, wann es zurückgesetzt wird. Weitere Informationen findest du unter [Modell](model.md).

## ChatGPT-Skills importieren

Wähle unter **Lernen** > **Skills** die Option **Importieren**, dann **Aus ChatGPT** und anschließend **Meine Skills finden**. Importiert werden nur die Anweisungen der Skills. Weitere Informationen findest du unter [Skills](skills.md).

## Entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell. Auf deinem eigenen Computer kannst du dich stattdessen auf dieselbe Weise bei einem anderen Anbieter anmelden. Um den Zugriff aufseiten von OpenAI zu widerrufen, melde dich in den Sicherheitseinstellungen von ChatGPT von der Sitzung ab.
