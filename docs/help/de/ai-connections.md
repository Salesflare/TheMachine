---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 52594f2ed23b6ba5
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings sowie die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe erscheint bei den erledigten, nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Erkenntnis speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte können sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Vertragsaufgabe als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet sehen sie ebenfalls als erledigt, genau wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Sie können eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Das Gleiche gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. Änderungen mit **Nicht nötig**, **Umbenennen** und **Verschieben** werden gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Sie können ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht es eine Verbindung, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** und lässt sich **Rückgängig** machen. Wenn du das Rückgängigmachen bei einer als erledigt markierten Aufgabe verwendest, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Für „Nicht nötig“ gibt es wie in der App 5 Minuten lang die Möglichkeit zum Rückgängigmachen.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Datensätze werden niemals zusammengeführt, gelöscht oder geteilt. Gespeicherte Inhalte sind mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als deren Angaben, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI versendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch lesen, was unter **Lernen** steht: deine Regeln, allgemeine Fakten und wie du in den einzelnen Kanälen schreibst. So schreibt sie in deinem Stil.

Mit **Lesen und Bearbeiten** kann die KI speichern, worauf ihr euch im Chat geeinigt habt. Eine Erkenntnis wird sofort gespeichert und lässt sich unter **Aktivität** **Rückgängig** machen. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb wartet sie unter **Lernen**, bis du sie **Freigibst** oder **Verwirfst**. Sie ändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit einer noch auszufüllenden Stelle, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse wird zuerst zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, bekommst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du über **Kopieren** kopieren.

Drücke auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code steht, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Das ist bei beiden Verbindungsmethoden nötig.

Anschließend richtet deine Machine automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App unter den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“, „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Customize“ und „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Gib als Namen The Machine ein, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht mit dem Network verbunden ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Add custom MCP server“. Gib als Namen The Machine ein, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du die gewünschte aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt dir, welche KI eine Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage kommt. Verbinde dich nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle aus, was die KI tun kann: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wählst du aus, worauf die KI zugreifen kann. Wähle dann aus, wie lange die Verbindung bestehen soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Verbindung abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Bei deiner privaten Adresse ist alles bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar nur mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was sie sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Arbeitskontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, es sei denn, du aktivierst **Nachrichten**. Andernfalls sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Team-Graph-Datensätze von Teammitgliedern werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack, WhatsApp und andere Chats durchsuchen und lesen. Die Funktion ist deaktiviert, bis du sie auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Die KI liest nur: Sie versendet, löscht oder markiert niemals etwas.

Sie liest nur Nachrichten in ihrem Bereich. Einige Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten in einem Board oder Projekt mit der Einstellung **Nur du**, von The Machine als sensibel eingestufte Threads (Geschäfte, HR, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit deren Text. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke in **Aktivität** bei der Änderung auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Zustimmung: Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: zum Beispiel, wenn eine neue Aufgabe hinzukommt, ein Briefing für ein morgiges Meeting ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist deaktiviert, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vor dem Ereignis.

Die KI kann weiterhin nichts versenden, und ihre Änderungen erscheinen unter **Aktivität** und lassen sich **Rückgängig** machen. Wenn du einen Termin oder die KI ausschaltest, wird die Aktion sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede einmal verbundene KI mit ihren Berechtigungen, ihrem Bereich, ihrem Enddatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um die Berechtigungen, den Bereich oder die Dauer anzupassen. Beim nächsten Zugriff gelten die Änderungen. Mit **Aus** werden auch alle Anmeldungen beendet. Wenn du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Unter **Aktivität** stehen alle Zugriffe, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Die Details zu jedem Zugriff bleiben unter **Aktivität** 90 Tage lang erhalten. Eine einzelne Zeile pro Zugriff bleibt dauerhaft bestehen, auch nach dem **Entfernen**: wann er stattfand, welche Verbindung genutzt wurde, um welche Art von Zugriff es ging, was dabei geschah und welche Berechtigungen galten. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Verbindung war deaktiviert, abgelaufen oder hatte weniger Berechtigungen. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Enddatum angemeldet. Wenn du eine KI 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib ihm unter **Schlüssel hinzufügen** einen Namen, wähle die Berechtigungen und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Zugriff wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie der Daten ermöglicht daher keinen Zugriff.
