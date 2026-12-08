---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 4b66213f942bb116
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings und die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder einer Personenübersicht eine Zeile hinzufügen.

Wenn du sie darum bittest, können sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet sehen sie ebenfalls als erledigt, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie erledigt hat, damit du siehst, dass du es nicht warst. Sie können eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du bei einer als erledigt markierten Aufgabe auf **Rückgängig** klickst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Wie in der App wird dadurch nicht rückgängig gemacht, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Sie führen niemals Datensätze zusammen, löschen sie oder teilen sie. Gespeicherte Inhalte sind mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als Angaben der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen hast und selbst auf „Senden“ drückst. Eine verbundene KI sendet keine Nachricht und erledigt keine Aufgabe für dich.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann außerdem lesen, was unter **Lernen** steht: deine Regeln, allgemeine Fakten und wie du in den einzelnen Kanälen schreibst. So schreibt sie wie du.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat geeinigt habt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine. Sie bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Wie du schreibst, ändert sie nie.

Sie kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit einer noch auszufüllenden Stelle, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse geht zur Überarbeitung zurück an die KI. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet: Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Möglichkeiten erfordern diesen Schritt.

Anschließend richtet deine Machine ihre sichere Adresse selbst ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber sie in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Anpassen“ und „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Nenne ihn The Machine, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App stellt eine Verbindung zu einer gehosteten Machine her und zu einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drücke auf + und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Hinweis und drücke auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wähle diese Machine aus, wenn du mehrere hast, und bestätige die Verbindung auf der eigenen Seite deiner Machine. Bei Verwendung der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder von deinem Konto trennen.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Wenn sie es nicht erkennen kann, zeigt sie, woher die Anfrage kommt: Verbinde sie nur, wenn du sie gerade selbst gestartet hast.

Wähle aus, was sie tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähle aus, auf welche Daten sie zugreifen darf. Wähle dann die Dauer: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse ist alles auf dem gesamten Weg zu deiner Machine verschlüsselt. Die Cloud leitet die Anfragen nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält mit den von dir gewählten Zugriffsrechten Zugriff. Unter **Einstellungen** und **Apps** ist bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** zu sehen.

## Was sie sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus dem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph von Teammitgliedern werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Option ist zunächst ausgeschaltet. Du kannst sie beim Verbinden oder später unter **Einstellungen** und **Apps** aktivieren. Die KI kann nur lesen: Sie sendet, löscht oder markiert nichts.

Sie liest nur Nachrichten aus ihrem jeweiligen Bereich. Bestimmte Inhalte werden nie weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten in einem Board oder Projekt mit **Nur du**, Unterhaltungen, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Geld), Unterhaltungen, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff erscheint unter **Aktivität** der KI, mit der Anzahl der Nachrichten und den jeweiligen Unterhaltungen, aber niemals mit dem Nachrichtentext. Deine Machine kennzeichnet den übergebenen Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgt.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Freigabe. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Das Markieren einer Aufgabe als erledigt muss nicht freigegeben werden: Es ändert nichts an deinem Graph, und mit **Rückgängig** wird die Aufgabe wieder geöffnet.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing zu einem morgigen Termin oder ein morgen fälliges Versprechen. Jeder Termin ist zunächst ausgeschaltet. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht schon lesen konnte, und niemals Informationen von vorher.

Sie kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede verbundene KI einmalig mit ihren Zugriffsrechten, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Nutzung zu sehen. Mit **Nachrichten** kannst du die Funktion direkt dort ein- und ausschalten. Drücke auf **Ändern**, um die Zugriffsrechte, den Bereich oder die Dauer zu ändern. Der nächste Aufruf verwendet dann die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert dann wieder.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** wird die KI samt Verlauf entfernt.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine kurze Zeile zu jedem Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**: wann er stattfand, welche Verbindung genutzt wurde, welche Art von Aufruf es war, das Ergebnis und die Zugriffsrechte. Darin steht nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn du bei dieser KI bereits angemeldet bist, bleibt die Verbindung mit den neuen Zugriffsrechten bestehen, es sei denn, die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Rechte. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Zugriffsrechte und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten ermöglicht deshalb keinen Zugriff.
