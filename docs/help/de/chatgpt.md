---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, damit deine Machine mit deinem ChatGPT-Tarif läuft, und importiere deine ChatGPT-Skills.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f4047f1564407303
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Deine Machine liest damit und erstellt Entwürfe, alles über deinen eigenen ChatGPT-Tarif. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an OpenAI, über dein Konto und gemäß deren Bedingungen.

## Anmelden

Drücke auf einer gehosteten Machine auf der Einrichtungsseite **Mit ChatGPT anmelden**. Später abgemeldet? Drücke auf **ChatGPT erneut verbinden**.

**Schritt 1.** Öffne die [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Aktiviere unten „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Ist die Option bereits aktiviert, gehe zu Schritt 2. Wird sie nicht angezeigt? Du nutzt einen Arbeitstarif. Weiter unten findest du mehr dazu.

**Schritt 2.** Drücke auf **Code kopieren und OpenAI öffnen** und füge den Code dort ein. Möchtest du ChatGPT lieber nicht verwenden? Drücke auf **Etwas anderes verwenden**.

Wartest du nach etwa einer Minute immer noch? Überprüfe die Option noch einmal in den [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Ist der Code abgelaufen, drücke auf **Neuer Code**.

Wenn auf der Seite **Included AI verwenden** angeboten wird, drücke darauf, um ohne Anmeldung loszulegen. Included AI läuft über Microsoft Azure OpenAI in der EU. Der Code bleibt unter **Auch ChatGPT verbinden** verfügbar: Bestätige ihn, und ChatGPT übernimmt. Läuft der Code ab, wird Included AI weiter verwendet und du kannst einen neuen Code anfordern.

Führe auf deinem eigenen Computer `openclaw models auth login` in einem Terminal aus.

## Arbeitstarife

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Arbeitsbereich, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, fordert dich die OpenAI-Seite auf, den Admin des Arbeitsbereichs zu kontaktieren, und der Code auf deiner Einrichtungsseite läuft ab.

Der Inhaber oder ein Admin des Arbeitsbereichs aktiviert die Funktion in ChatGPT:

1. Öffne [Einstellungen des Arbeitsbereichs, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex and Work Local“).
3. Aktiviere „Mitglieder dürfen Codex lokal verwenden“ (oder „Mitglieder dürfen Codex und Work lokal verwenden“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Gib anschließend den Code ein. Ist er abgelaufen, drücke auf **Neuer Code**. Bist du kein Admin? Schicke dem Admin diese Schritte. In der Zwischenzeit kannst du mit **Included AI verwenden** ohne Anmeldung loslegen, sofern die Option auf deiner Einrichtungsseite angeboten wird.

## Nutzungslimits

Ein ChatGPT-Tarif hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen** und **Modell** siehst du, wie viel du von beiden Limits verbraucht hast und wann sie zurückgesetzt werden. Hintergrundaufgaben werden lange vor Erreichen eines Limits pausiert, damit genug Spielraum für deine eigenen Chats bleibt. Ist ein Limit erreicht, zeigt das Dashboard oben an, wann es zurückgesetzt wird. Weitere Informationen findest du unter [Modell](model.md).

## Deine ChatGPT-Skills importieren

Drücke unter **Einstellungen** und **Skills** auf **Importieren**, wähle **Aus ChatGPT** und drücke auf **Meine Skills finden**. Importiert werden nur die Anweisungen. Weitere Informationen findest du unter [Skills](skills.md).

## Entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell aus. Auf deinem eigenen Computer kannst du dich stattdessen wie zuvor bei einem anderen Anbieter anmelden. Um den Zugriff auf OpenAI-Seite zu beenden, melde dich in den Sicherheitseinstellungen von ChatGPT von der Sitzung ab.
