---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, damit deine Machine mit deinem ChatGPT-Abo arbeitet, und importiere deine ChatGPT-Skills.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## Wofür

Melde dich mit ChatGPT an. Deine Machine liest damit deine Mails und erstellt Entwürfe, alles über dein eigenes ChatGPT-Abo. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an OpenAI, über dein Konto und gemäß den Nutzungsbedingungen von OpenAI.

## Anmelden

Wenn deine Machine gehostet wird, tippe auf der Einrichtungsseite auf **Mit ChatGPT anmelden**.

Wirst du später abgemeldet? Tippe oben bei den Aufgaben oder in der entsprechenden E-Mail oder Telegram-Nachricht auf **Erneut anmelden**. Alles läuft in einem Fenster ab: Tippe auf **Code kopieren und OpenAI öffnen**, füge den Code dort ein und kehre zurück. Deine Machine stellt ChatGPT dann eine kurze Frage und sagt dir, ob es funktioniert. Läuft der Code ab, tippe auf **Neuen Code holen**. Du bleibst angemeldet, bis der neue Code bestätigt wurde.

Hast du dich für die enthaltene KI entschieden, erledigt sie weiterhin die Arbeit. Tippe auf **ChatGPT verwenden**, um zu wechseln.

Beim ersten Mal:

**Schritt 1.** Öffne die [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security). Aktiviere ganz unten „Enable device code sign-in for Codex, Excel, PowerPoint, and Word“. Ist die Option bereits aktiviert, fahre mit Schritt 2 fort. Wird sie nicht angezeigt? Dann verwendest du einen Geschäftstarif. Weitere Infos findest du weiter unten.

**Schritt 2.** Tippe auf **Code kopieren und OpenAI öffnen** und füge den Code dort ein. Lehnt OpenAI den Code später ab, findest du unter **OpenAI lehnt den Code ab?** dieselben Schalter. Möchtest du ChatGPT lieber nicht verwenden? Tippe auf **Etwas anderes verwenden**.

Wartest du nach etwa einer Minute immer noch? Überprüfe den Schalter noch einmal in den [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security). Läuft der Code ab, tippe auf **Neuen Code holen**.

Wenn die Seite **Included AI verwenden** anbietet, tippe darauf, um ohne Anmeldung loszulegen. Included AI läuft über Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden. Der Code bleibt unter **Auch ChatGPT verbinden** verfügbar: Bestätige ihn, dann übernimmt ChatGPT. Läuft er ab, läuft Included AI weiter und du kannst einen neuen Code holen.

Auf deinem eigenen Computer tippst du unter **Einstellungen**, **Modell** auf **Mit ChatGPT fortfahren**. Wenn deine Machine dort mit OpenClaw läuft, führe `openclaw models auth login` in einem Terminal aus.

## Geschäftstarife

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Workspace, ob sich Mitglieder mit einem Code anmelden dürfen. Solange das nicht erlaubt ist, fordert dich die OpenAI-Seite auf, dich an die Workspace-Administration zu wenden, und der Code auf deiner Einrichtungsseite läuft ab.

Der Inhaber oder die Administration des Workspace aktiviert die Option in ChatGPT:

1. Öffne [Workspace settings, Permissions & roles](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Workspaces „Codex and Work Local“).
3. Aktiviere „Allow members to use Codex locally“ (oder „Allow members to use Codex and Work Locally“) und „Enable device code authentication for Codex CLI“.

Gib dann den Code ein oder tippe auf **Neuen Code holen**, falls er abgelaufen ist. Bist du nicht Admin? Schick der zuständigen Person diese Schritte. In der Zwischenzeit kannst du mit **Included AI verwenden** ohne Anmeldung loslegen, sofern die Option auf deiner Einrichtungsseite angezeigt wird.

## Nutzungslimits

Ein ChatGPT-Abo hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen**, **Modell** siehst du, wie viel du von beiden Limits verbraucht hast und wann sie zurückgesetzt werden. Hintergrundaufgaben werden lange vor Erreichen eines Limits pausiert, damit genug Spielraum für deine eigenen Chats bleibt. Ist ein Limit erreicht, wird oben im Dashboard angezeigt, wann es zurückgesetzt wird. Weitere Infos findest du unter [Modell](model.md).

## ChatGPT-Skills importieren

Tippe unter **Lernen**, **Skills** auf **Importieren**, wähle **Aus ChatGPT** und tippe auf **Meine Skills finden**. Importiert werden nur die Anweisungen. Weitere Infos findest du unter [Skills](skills.md).

## Verbindung trennen

Wähle auf der Einrichtungsseite ein anderes Modell (oder melde dich auf deinem eigenen Computer auf dieselbe Weise bei einem anderen Anbieter an). Um den Zugriff auf OpenAI-Seite zu widerrufen, melde dich in den ChatGPT-Sicherheitseinstellungen von der Sitzung ab.
