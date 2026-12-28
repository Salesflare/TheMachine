---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, um deine Machine mit deinem ChatGPT-Tarif zu betreiben und deine ChatGPT-Skills zu importieren.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Deine Machine liest damit und erstellt Entwürfe, alles über deinen eigenen ChatGPT-Tarif. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an OpenAI, über dein Konto und gemäß den Nutzungsbedingungen von OpenAI.

## Anmelden

Drücke auf einer gehosteten Machine auf deiner Einrichtungsseite auf „**Mit ChatGPT anmelden**“.

Später abgemeldet? Drücke oben bei den Aufgaben oder in der dazugehörigen E-Mail- oder Telegram-Nachricht auf „**Erneut anmelden**“. Alles läuft in einem Fenster ab: Drücke auf „**Code kopieren und OpenAI öffnen**“, füge den Code dort ein und kehre zurück. Deine Machine stellt ChatGPT dann eine kurze Frage und teilt dir mit, ob es funktioniert. Läuft der Code ab, drücke auf „**Neuen Code holen**“. Deine bisherige Anmeldung bleibt bestehen, bis die neue bestätigt ist.

Fordert dich eine Karte oben bei den Aufgaben auf, **Mit ChatGPT anmelden** zu drücken? Dieser Weg kommt ohne Code aus. In der App von The Machine bestätigst du auf der ChatGPT-Seite und kehrst zurück. In einem Browser landest du am Ende auf einer Seite, die sich nicht öffnen lässt: Kopiere ihre Adresse, kehre zurück und drücke auf **Adresse einfügen**. Dafür brauchst du einen kostenpflichtigen Tarif.

Wenn du Included AI ausgewählt hast, wird die Arbeit damit fortgesetzt. Drücke auf „**Dein ChatGPT verwenden**“, um zu wechseln.

Bei der ersten Anmeldung:

**Schritt 1.** Öffne die [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Aktiviere ganz unten „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Ist die Option bereits aktiviert, fahre mit Schritt 2 fort. Sie wird nicht angezeigt? Dann nutzt du einen Arbeitstarif. Weiter unten findest du mehr dazu.

**Schritt 2.** Drücke auf „**Code kopieren und OpenAI öffnen**“ und füge den Code dort ein. Lehnt OpenAI den Code später ab? Unter „**OpenAI lehnt den Code ab?**“ findest du dieselben Optionen. Möchtest du ChatGPT lieber nicht verwenden? Drücke auf „**Etwas anderes verwenden**“.

Wartest du nach etwa einer Minute immer noch? Überprüfe die Option noch einmal in den [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Läuft der Code ab, drücke auf „**Neuen Code holen**“.

Wenn auf der Seite „**Enthaltene KI verwenden**“ angezeigt wird, kannst du damit ohne Anmeldung loslegen. Included AI läuft über Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden. Der Code bleibt unter „**Auch ChatGPT verbinden**“ verfügbar: Bestätige ihn, und ChatGPT übernimmt. Läuft der Code ab, wird Included AI weiter ausgeführt und du kannst einen neuen Code holen.

Auf deinem eigenen Computer drückst du unter „**Einstellungen**“ und „**Modell**“ auf „**Mit ChatGPT fortfahren**“. Wenn deine Machine dort mit OpenClaw läuft, führe `openclaw models auth login` in einem Terminal aus.

## Arbeitstarife

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Workspace, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, fordert dich die OpenAI-Seite auf, dich an die Admins deines Workspace zu wenden, und der Code auf deiner Einrichtungsseite läuft ab.

In ChatGPT können Inhaber oder Admins des Workspace die Anmeldung aktivieren:

1. Öffne [Workspace-Einstellungen, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Workspaces „Codex and Work Local“).
3. Aktiviere „Mitgliedern die lokale Nutzung von Codex erlauben“ (oder „Mitgliedern die lokale Nutzung von Codex und Work erlauben“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Gib dann den Code ein oder drücke auf „**Neuen Code holen**“, falls er abgelaufen ist. Bist du kein Admin? Schick den Admins diese Schritte. In der Zwischenzeit kannst du mit „**Enthaltene KI verwenden**“ ohne Anmeldung loslegen, sofern es auf deiner Einrichtungsseite angeboten wird.

## Nutzungslimits

Ein ChatGPT-Tarif hat ein 5-Stunden-Limit und ein Wochenlimit. Unter „**Einstellungen**“ und „**Modell**“ siehst du, wie viel du jeweils genutzt hast und wann das Limit zurückgesetzt wird. Hintergrundaufgaben pausieren schon deutlich vor Erreichen eines Limits, damit genug Spielraum für deine eigenen Chats bleibt. Sobald ein Limit erreicht ist, zeigt das Dashboard oben an, wann es zurückgesetzt wird. Siehe [Modell](model.md).

## ChatGPT-Skills importieren

Drücke unter „**Lernen**“ und „**Skills**“ auf „**Importieren**“, wähle „**Aus ChatGPT**“ und drücke auf „**Meine Skills finden**“. Importiert werden nur die Anweisungen. Siehe [Skills](skills.md).

## Entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell (oder melde dich auf deinem eigenen Computer auf dieselbe Weise bei einem anderen Anbieter an). Um den Zugriff bei OpenAI zu beenden, melde dich in den Sicherheitseinstellungen von ChatGPT von der Sitzung ab.
