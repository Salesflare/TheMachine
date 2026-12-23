---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, damit deine Machine mit deinem ChatGPT-Tarif läuft. Importiere außerdem deine ChatGPT-Skills.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Deine Machine liest dann damit deine Mails und erstellt Entwürfe, alles über deinen eigenen ChatGPT-Tarif. Wir trainieren keine KI-Modelle: Anfragen gehen direkt an OpenAI, über dein Konto und gemäß den Nutzungsbedingungen von OpenAI.

## Anmelden

Auf einer gehosteten Machine drückst du auf der Einrichtungsseite **„Mit ChatGPT anmelden“**. Später abgemeldet? Drücke auf **„ChatGPT erneut verbinden“**.

**Schritt 1.** Öffne die [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Aktiviere ganz unten „Enable device code sign-in for Codex, Excel, PowerPoint, and Word“. Ist die Option bereits aktiviert, fahre mit Schritt 2 fort. Wird sie nicht angezeigt? Dann nutzt du einen Geschäftstarif. Weiter unten erfährst du mehr.

**Schritt 2.** Drücke auf **„Code kopieren und OpenAI öffnen“** und füge den Code dort ein. Möchtest du ChatGPT doch nicht verwenden? Drücke auf **„Etwas anderes verwenden“**.

Wartest du nach etwa einer Minute immer noch? Überprüfe den Schalter noch einmal in den [Sicherheitseinstellungen von ChatGPT](https://chatgpt.com/settings/security). Ist der Code abgelaufen, drücke auf **„Neuer Code“**.

Wenn die Seite **Included AI verwenden** anbietet, drücke darauf, um ohne Anmeldung loszulegen. Included AI läuft über Microsoft Azure OpenAI. Anfragen können auch außerhalb der EU verarbeitet werden. Die Code-Seite bleibt unter **„Auch ChatGPT verbinden“** geöffnet: Bestätige den Code, und ChatGPT übernimmt. Läuft der Code ab, läuft Included AI weiter und du kannst einen neuen Code anfordern.

Führe auf deinem eigenen Computer `openclaw models auth login` in einem Terminal aus.

## Geschäftstarife

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Arbeitsbereich, ob sich Mitglieder mit einem Code anmelden dürfen. Bis das erlaubt ist, fordert dich die OpenAI-Seite auf, dich an den Admin deines Arbeitsbereichs zu wenden. Der Code auf deiner Einrichtungsseite läuft in der Zwischenzeit ab.

Ein Inhaber oder Admin des Arbeitsbereichs kann die Option in ChatGPT aktivieren:

1. Öffne [Arbeitsbereichseinstellungen, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex and Work Local“).
3. Aktiviere „Allow members to use Codex locally“ (oder „Allow members to use Codex and Work Locally“) und „Enable device code authentication for Codex CLI“.

Gib dann den Code ein oder drücke auf **„Neuer Code“**, falls er abgelaufen ist. Bist du kein Admin? Schick dem Admin diese Schritte. Bis dahin kannst du mit **Included AI verwenden** ohne Anmeldung loslegen, sofern die Option auf deiner Einrichtungsseite angeboten wird.

## Nutzungslimits

Ein ChatGPT-Tarif hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen** und **Modell** siehst du, wie viel davon verbraucht ist und wann die Limits zurückgesetzt werden. Hintergrundaufgaben pausieren lange vor Erreichen eines Limits, damit genug Spielraum für deine eigenen Chats bleibt. Wird ein Limit erreicht, steht oben im Dashboard, wann es zurückgesetzt wird. Weitere Infos findest du unter [Modell](model.md).

## ChatGPT-Skills importieren

Drücke unter **Lernen** und **Skills** auf **Importieren**, wähle **Aus ChatGPT** und drücke auf **Meine Skills finden**. Importiert werden nur die Anweisungen. Weitere Infos findest du unter [Skills](skills.md).

## Entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell aus. Auf deinem eigenen Computer kannst du dich stattdessen genauso bei einem anderen Anbieter anmelden. Wenn du den Zugriff aufseiten von OpenAI beenden möchtest, melde dich in den Sicherheitseinstellungen von ChatGPT von der Sitzung ab.
