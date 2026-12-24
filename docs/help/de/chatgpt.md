---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, damit deine Machine über deinen ChatGPT-Tarif läuft, und importiere deine ChatGPT-Skills.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 93a2ee5fe628f599
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Deine Machine liest damit deine Inhalte und erstellt Entwürfe, und zwar über deinen eigenen ChatGPT-Tarif. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an OpenAI, über dein Konto und gemäß den Nutzungsbedingungen von OpenAI.

## Anmelden

Wähle bei einer gehosteten Machine auf der Einrichtungsseite **Mit ChatGPT anmelden**. Später abgemeldet? Wähle **ChatGPT erneut verbinden**.

**Schritt 1.** Öffne die [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Aktiviere ganz unten „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Ist die Option bereits aktiviert, fahre mit Schritt 2 fort. Wird sie nicht angezeigt? Dann nutzt du einen Work-Tarif. Weiter unten erfährst du mehr.

**Schritt 2.** Wähle **Code kopieren und OpenAI öffnen** und füge den Code dort ein. Möchtest du ChatGPT lieber nicht verwenden? Wähle **Etwas anderes verwenden**.

Wartest du nach etwa einer Minute immer noch? Überprüfe den Schalter erneut in den [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Ist der Code abgelaufen, wähle **Neuen Code erstellen**.

Bietet die Seite **Included AI verwenden** an, wähle diese Option, um ohne Anmeldung loszulegen. Included AI läuft über Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden. Der Code bleibt unter **ChatGPT zusätzlich verbinden** verfügbar: Bestätige ihn, dann übernimmt ChatGPT. Läuft der Code ab, funktioniert Included AI weiter und du kannst einen neuen Code abrufen.

Wähle auf deinem eigenen Computer unter **Einstellungen** und **Modell** die Option **Mit ChatGPT fortfahren**. Wenn deine Machine dort mit OpenClaw läuft, führe `openclaw models auth login` in einem Terminal aus.

## Work-Tarife

Bei ChatGPT Business, Enterprise oder Edu legt der Arbeitsbereich fest, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, fordert die OpenAI-Seite dich auf, den Admin deines Arbeitsbereichs zu kontaktieren, und der Code auf deiner Einrichtungsseite läuft ab.

Der Inhaber oder Admin eines Arbeitsbereichs aktiviert die Option in ChatGPT:

1. Öffne [Einstellungen des Arbeitsbereichs, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex und Work Local“).
3. Aktiviere „Mitgliedern die lokale Nutzung von Codex erlauben“ (oder „Mitgliedern die lokale Nutzung von Codex und Work erlauben“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Gib dann den Code ein oder wähle **Neuen Code erstellen**, wenn er abgelaufen ist. Kein Admin? Schick dem Admin diese Schritte. In der Zwischenzeit kannst du mit **Included AI verwenden** ohne Anmeldung loslegen, sofern die Option auf deiner Einrichtungsseite verfügbar ist.

## Nutzungslimits

Ein ChatGPT-Tarif hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen** und **Modell** siehst du, wie viel von den beiden Limits verbraucht ist und wann sie zurückgesetzt werden. Hintergrundaufgaben werden deutlich vor Erreichen eines Limits pausiert, damit genug Spielraum für deine eigenen Chats bleibt. Ist ein Limit erreicht, wird oben im Dashboard angezeigt, wann es zurückgesetzt wird. Weitere Informationen findest du unter [Modell](model.md).

## ChatGPT-Skills importieren

Wähle unter **Lernen** und **Skills** die Option **Importieren**, dann **Aus ChatGPT** und schließlich **Meine Skills finden**. Importiert werden nur die Anweisungen. Weitere Informationen findest du unter [Skills](skills.md).

## Verbindung trennen

Wähle auf deiner Einrichtungsseite ein anderes Modell. Auf deinem eigenen Computer kannst du dich auf dieselbe Weise bei einem anderen Anbieter anmelden. Um ChatGPT den Zugriff auf OpenAI-Seite zu entziehen, melde dich in den Sicherheitseinstellungen von ChatGPT von der Sitzung ab.
