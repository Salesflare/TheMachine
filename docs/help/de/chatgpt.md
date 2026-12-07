---
title: ChatGPT
area: connections
summary: Melde dich mit ChatGPT an, damit deine Machine mit deinem ChatGPT-Tarif läuft und du deine ChatGPT-Skills importieren kannst.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## Wofür es gedacht ist

Melde dich mit ChatGPT an. Dann liest und verfasst deine Machine Texte damit und nutzt dafür deinen eigenen ChatGPT-Tarif. Die Machine hat keine eigene KI: Anfragen gehen direkt an OpenAI und unterliegen deinem Konto und den Nutzungsbedingungen von OpenAI.

## Anmelden

Bei einer gehosteten Machine klickst du auf der Einrichtungsseite auf **Mit ChatGPT anmelden** und gibst den angezeigten Code bei ChatGPT ein. Später abgemeldet? Klicke auf **ChatGPT erneut verbinden**.

Ist der Code abgelaufen, bevor du ihn eingegeben hast, oder wurde die Anmeldung unterbrochen? Im KI-Schritt kannst du **Stattdessen Included AI verwenden**. Dafür ist keine Anmeldung nötig. Oder klicke auf **Erneut versuchen**, um einen neuen Code zu erhalten.

Lehnt OpenAI den Code ab? Öffne deine [ChatGPT-Sicherheitseinstellungen](https://chatgpt.com/settings/security), scrolle nach unten und aktiviere den Schalter „Gerätecode-Anmeldung für Codex, Excel, PowerPoint und Word aktivieren“. Gib den Code anschließend noch einmal ein.

Der Schalter ist nicht zu sehen? Du nutzt einen Geschäftstarif. Weitere Informationen findest du unten.

Führe auf deinem eigenen Computer in einem Terminal `openclaw models auth login` aus.

## Geschäftstarife

Bei ChatGPT Business, Enterprise oder Edu entscheidet der Arbeitsbereich, ob Mitglieder sich mit einem Code anmelden können. Solange das nicht erlaubt ist, fordert dich die OpenAI-Seite auf, dich an die Admins deines Arbeitsbereichs zu wenden. Außerdem läuft der Code auf deiner Einrichtungsseite ab.

Ein Inhaber oder Admin des Arbeitsbereichs kann die Anmeldung in ChatGPT aktivieren:

1. Öffne [Einstellungen des Arbeitsbereichs, Berechtigungen und Rollen](https://chatgpt.com/admin/permissions).
2. Suche nach „Codex Local“ (in manchen Arbeitsbereichen „Codex and Work Local“).
3. Aktiviere „Mitgliedern die lokale Nutzung von Codex erlauben“ (oder „Mitgliedern die lokale Nutzung von Codex und Work erlauben“) und „Gerätecode-Authentifizierung für Codex CLI aktivieren“.

Klicke dann auf deiner Einrichtungsseite auf **Neuen Code abrufen**. Kein Admin? Schick den Admins diese Schritte. In der Zwischenzeit kannst du unter dem Code auf **Stattdessen Included AI verwenden** klicken (oder auf **Included AI verwenden**, sobald der Code abgelaufen ist), um ohne Anmeldung loszulegen. Später kannst du zu ChatGPT wechseln.

## Nutzungslimits

Ein ChatGPT-Tarif hat ein 5-Stunden-Limit und ein Wochenlimit. Unter **Einstellungen** > **Modell** siehst du, wie viel du von jedem Limit verbraucht hast und wann es zurückgesetzt wird. Hintergrundaufgaben werden schon deutlich vor Erreichen eines Limits pausiert, damit genug Kapazität für deine eigenen Chats bleibt. Wenn du ein Limit erreichst, wird oben im Dashboard angezeigt, wann es zurückgesetzt wird. Weitere Informationen findest du unter [Modell](model.md).

## ChatGPT-Skills importieren

Öffne **Einstellungen** > **Skills**, klicke auf **Importieren**, wähle **Aus ChatGPT** und klicke auf **Meine Skills finden**. Importiert werden nur die Anweisungen. Weitere Informationen findest du unter [Skills](skills.md).

## Entfernen

Wähle auf deiner Einrichtungsseite ein anderes Modell aus (oder melde dich auf deinem eigenen Computer auf dieselbe Weise bei einem anderen Anbieter an). Um den Zugriff auf OpenAI-Seite zu beenden, melde dich in deinen ChatGPT-Sicherheitseinstellungen von der Sitzung ab.
