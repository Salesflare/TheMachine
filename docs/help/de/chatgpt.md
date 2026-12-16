---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, damit deine Machine mit deinem ChatGPT-Abo läuft. Importiere außerdem deine ChatGPT-Skills.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Dann liest und entwirft deine Machine mit ChatGPT und deinem eigenen ChatGPT-Abo. The Machine hat keine eigene KI: Anfragen gehen direkt an OpenAI und unterliegen deinem Konto und den Nutzungsbedingungen von OpenAI.

## Anmelden

Bei einer gehosteten Machine wählst du auf der Einrichtungsseite **Mit ChatGPT anmelden**. Du hast dich später abgemeldet? Wähle **ChatGPT erneut verbinden**.

**Schritt 1.** Öffne die [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security). Aktiviere ganz unten „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Ist die Option bereits aktiviert, fahre mit Schritt 2 fort. Wird sie nicht angezeigt? Dann nutzt du ein Arbeitsabo. Weiter unten findest du mehr dazu.

**Schritt 2.** Wähle **Code kopieren und OpenAI öffnen** und füge den Code dort ein. Möchtest du ChatGPT lieber nicht nutzen? Wähle **Etwas anderes verwenden**.

Wartest du nach etwa einer Minute immer noch? Überprüfe die Option noch einmal in den [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security). Ist der Code abgelaufen, wähle **Neuen Code erstellen**.

Wenn die Seite **Included AI verwenden** anbietet, wähle diese Option, um ohne Anmeldung loszulegen. Der Code bleibt unter **Auch ChatGPT verbinden** geöffnet: Bestätige ihn, und ChatGPT übernimmt. Läuft er ab, läuft Included AI weiter und du kannst einen neuen Code anfordern.

Führe auf deinem eigenen Computer `openclaw models auth login` in einem Terminal aus.

## Arbeitsabos

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Arbeitsbereich, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, fordert die OpenAI-Seite dich auf, dich an die Admins deines Arbeitsbereichs zu wenden, und der Code auf deiner Einrichtungsseite läuft ab.

Ein Inhaber oder Admin des Arbeitsbereichs aktiviert die Option in ChatGPT:

1. Öffne [Einstellungen des Arbeitsbereichs, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex and Work Local“).
3. Aktiviere „Mitgliedern die lokale Nutzung von Codex erlauben“ (oder „Mitgliedern die lokale Nutzung von Codex und Work erlauben“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Gib dann den Code ein oder wähle **Neuen Code erstellen**, falls er abgelaufen ist. Bist du kein Admin? Schick den Admins diese Schritte. In der Zwischenzeit kannst du mit **Included AI verwenden** ohne Anmeldung loslegen, falls diese Option auf deiner Einrichtungsseite angezeigt wird.

## Nutzungslimits

Ein ChatGPT-Abo hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen** und **Modell** siehst du, wie viel von jedem Limit verbraucht ist und wann es zurückgesetzt wird. Hintergrundaufgaben werden schon lange vor Erreichen eines Limits pausiert, damit genug Spielraum für deine eigenen Chats bleibt. Ist ein Limit erreicht, zeigt das Dashboard oben an, wann es zurückgesetzt wird. Siehe [Modell](model.md).

## ChatGPT-Skills importieren

Wähle unter **Einstellungen** und **Skills** **Importieren**, dann **Aus ChatGPT** und anschließend **Meine Skills finden**. Importiert werden nur die Anweisungen der Skills. Siehe [Skills](skills.md).

## Verbindung entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell. Auf deinem eigenen Computer kannst du dich stattdessen wie zuvor bei einem anderen Anbieter anmelden. Um den Zugriff auf OpenAI-Seite zu widerrufen, melde dich in deinen ChatGPT-Sicherheitseinstellungen von der Sitzung ab.
