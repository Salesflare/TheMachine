---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, um deine Machine mit deinem ChatGPT-Abo zu nutzen und deine ChatGPT-Skills zu importieren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Deine Machine liest damit Inhalte und erstellt Entwürfe, alles über dein eigenes ChatGPT-Abo. The Machine hat keine eigene KI: Anfragen gehen direkt an OpenAI und unterliegen deinem Konto sowie den Nutzungsbedingungen von OpenAI.

## Anmelden

Drück auf deiner gehosteten Machine auf „Mit ChatGPT anmelden“ auf der Einrichtungsseite und gib den angezeigten Code bei ChatGPT ein. Später abgemeldet? Drück auf „ChatGPT erneut verbinden“.

Lehnt OpenAI den Code ab? Öffne deine [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security), scroll ganz nach unten und aktiviere den Schalter „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Gib den Code dann erneut ein.

Du siehst den Schalter nicht? Du nutzt ein Arbeitsabo: siehe unten.

Führe auf deinem eigenen Computer `openclaw models auth login` in einem Terminal aus.

## Arbeitsabos

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Arbeitsbereich, ob Mitglieder sich mit einem Code anmelden können. Bis diese Option aktiviert ist, fordert dich die OpenAI-Seite auf, dich an die Admins deines Arbeitsbereichs zu wenden, und der Code auf deiner Einrichtungsseite läuft ab.

Der Inhaber oder ein Admin des Arbeitsbereichs aktiviert die Option in ChatGPT:

1. Öffne [Arbeitsbereichseinstellungen, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex and Work Local“).
3. Aktiviere „Mitgliedern die lokale Nutzung von Codex erlauben“ (oder „Mitgliedern die lokale Nutzung von Codex und Work erlauben“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Drück dann auf deiner Einrichtungsseite auf „Neuen Code anfordern“. Kein Admin? Schick ihnen diese Schritte. Drück in der Zwischenzeit unter dem Code auf „Stattdessen enthaltene KI nutzen“ (oder auf „Enthaltene KI nutzen“, wenn der Code abgelaufen ist), um ohne Anmeldung loszulegen. Du kannst später zu ChatGPT wechseln.

## Nutzungslimits

Ein ChatGPT-Abo hat ein 5-Stunden-Limit und ein Wochenlimit. Unter „**Einstellungen**“ und „**Modell**“ siehst du, wie viel du von jedem Limit verbraucht hast und wann es zurückgesetzt wird. Hintergrundaufgaben pausieren schon deutlich vor Erreichen eines Limits, damit genug Spielraum für deine eigenen Chats bleibt. Wenn ein Limit erreicht ist, steht oben im Dashboard, wann es zurückgesetzt wird. Siehe [Modell](model.md).

## ChatGPT-Skills importieren

Geh zu „**Einstellungen**“ > „**Skills**“, drück auf „**Importieren**“, wähl „**Aus ChatGPT**“ und drück auf „**Meine Skills finden**“. Es werden nur die Anweisungen importiert. Siehe [Skills](skills.md).

## Entfernen

Wähl auf deiner Einrichtungsseite ein anderes Modell aus. Auf deinem eigenen Computer kannst du dich auf dieselbe Weise bei einem anderen Anbieter anmelden. Wenn du den Zugriff auf OpenAI-Seite widerrufen möchtest, melde dich in deinen ChatGPT-Sicherheitseinstellungen von der Sitzung ab.
