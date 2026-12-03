---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, um deine Machine mit deinem ChatGPT-Abo zu nutzen und deine ChatGPT-Skills zu importieren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Dann liest und erstellt deine Machine damit Entwürfe, und zwar mit deinem eigenen ChatGPT-Abo. The Machine hat keine eigene KI: Anfragen gehen direkt an OpenAI und unterliegen deinem Konto und den Nutzungsbedingungen von OpenAI.

## Anmelden

Klicke auf einer gehosteten Machine auf deiner Einrichtungsseite auf **Mit ChatGPT anmelden** und gib den Code, der dort angezeigt wird, bei ChatGPT ein. Du wurdest später abgemeldet? Klicke auf **ChatGPT erneut verbinden**.

Lehnt OpenAI den Code ab? Öffne deine [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security), scrolle ganz nach unten und aktiviere **„Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“**. Gib den Code anschließend noch einmal ein.

Du siehst diese Option nicht? Dann nutzt du einen Arbeitsplan. Weitere Infos findest du unten.

Führe auf deinem eigenen Computer `openclaw models auth login` in einem Terminal aus.

## Arbeitspläne

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Workspace, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, bittet dich die OpenAI-Seite, dich an deine Workspace-Administration zu wenden, und der Code auf deiner Einrichtungsseite läuft ab.

Ein Workspace-Inhaber oder -Admin aktiviert die Option in ChatGPT:

1. Öffne [Workspace-Einstellungen, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Workspaces „Codex and Work Local“).
3. Aktiviere **„Mitglieder dürfen Codex lokal verwenden“** (oder **„Mitglieder dürfen Codex und Work lokal verwenden“**) und **„Gerätecode-Authentifizierung für Codex CLI aktivieren“**.

Klicke anschließend auf deiner Einrichtungsseite auf **Neuen Code anfordern**. Bist du kein Admin? Schick ihnen diese Schritte. In der Zwischenzeit kannst du im selben Schritt auf **Integrierte KI verwenden** klicken, um ohne Anmeldung loszulegen. Du kannst später zu ChatGPT wechseln.

## Nutzungslimits

Ein ChatGPT-Abo hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen** und **Modell** siehst du, wie viel du von beiden Limits verbraucht hast und wann sie zurückgesetzt werden. Hintergrundaufgaben pausieren lange vor Erreichen eines Limits, damit genug Spielraum für deine eigenen Chats bleibt. Wenn ein Limit erreicht ist, steht oben im Dashboard, wann es zurückgesetzt wird. Weitere Infos findest du unter [Modell](model.md).

## ChatGPT-Skills importieren

Gehe zu **Einstellungen** und **Skills**, klicke auf **Importieren**, wähle **Aus ChatGPT** und klicke auf **Meine Skills finden**. Importiert werden nur die Anweisungen. Weitere Infos findest du unter [Skills](skills.md).

## Entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell aus (oder melde dich auf deinem eigenen Computer auf dieselbe Weise bei einem anderen Anbieter an). Um den Zugriff auf OpenAIs Seite zu beenden, melde dich in deinen ChatGPT-Sicherheitseinstellungen von der Sitzung ab.
