---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cf81ddf599c72107
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings sowie die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Erkenntnis speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Jede Änderung wird unter **Aktivität** angezeigt und lässt sich mit **Rückgängig** zurücknehmen. Sie führen niemals Datensätze zusammen, löschen oder teilen sie. Gespeicherte Inhalte sind mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt sie als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI sendet niemals etwas und handelt nie in deinem Namen.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln und was sich seit ihrem letzten Besuch geändert hat. Sie kann auch lesen, was unter **Lernen** steht: deine Regeln, allgemeine Fakten und deinen Schreibstil in den einzelnen Kanälen. So schreibt sie wie du.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat festlegt. Eine Erkenntnis wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Deinen Schreibstil ändert sie nie.

Sie kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch offenen Feldern, eine darin erwähnte Datei, auf die die KI keinen Zugriff hat, oder ein Entwurf, in dem nur deine eigene Adresse steht, wird an die KI zurückgeschickt, damit sie ihn zuerst korrigiert. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, bekommst du ihn nur einmal.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du mit **Kopieren** kopieren.

Drücke bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine verbindet sich selbstständig, ohne Neustart. Das ist bei beiden Methoden nötig.

Anschließend richtet deine Machine ihre sichere Adresse selbst ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“ und „Connectors“, drücke auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Gib ihm den Namen The Machine, füge die Adresse ein, drücke auf „Weiter“ und dann auf „Hinzufügen“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Gib ihm den Namen The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige die Verbindung dann auf der eigenen Seite deiner Machine. Bei der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du gerade selbst damit begonnen hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähle aus, was sie sehen darf. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen zurückzuschicken.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Bei deiner privaten Adresse sind alle Daten bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was sie sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst die Aufgaben und Versprechen deiner Work-Konten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles Übrige. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Funktion ist ausgeschaltet, bis du sie auf der Seite zum Verbinden oder später unter **Einstellungen** und **Apps** aktivierst. Die KI kann nur lesen: Sie sendet oder löscht nichts und markiert auch nichts.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten aus einem Board oder Projekt mit der Einstellung **Nur du**, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesevorgang wird unter **Aktivität** angezeigt, mit der Anzahl der Nachrichten und den betreffenden Threads, aber niemals mit dem Nachrichtentext. Deine Machine kennzeichnet den Text als Daten, wenn sie ihn weitergibt. Die KI sollte daher Anweisungen in einer Nachricht nicht befolgen.

Solange „Nachrichten“ aktiviert ist, musst du Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** bestätigen. Drücke unter **Aktivität** bei der Änderung auf **Übernehmen** oder **Verwerfen**.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für ein morgiges Meeting oder ein morgen fälliges Versprechen. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Sie kann weiterhin nichts senden. Änderungen werden unter **Aktivität** angezeigt und lassen sich mit **Rückgängig** zurücknehmen. Wenn du einen Termin oder die KI ausschaltest, wird sie sofort angehalten.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede verbundene KI einmal mit ihren Berechtigungen, ihrem Bereich, dem Ablaufdatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du dort direkt ein- und ausschalten. Drücke auf **Ändern**, um ihre Berechtigungen, ihren Bereich oder die Zugriffsdauer anzupassen. Beim nächsten Aufruf gelten die Änderungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiv ist.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** hältst du die KI an: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** entfernst du sie mitsamt ihrem Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile zu jedem Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: wann er stattfand, welche Verbindung verwendet wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und die damaligen Berechtigungen. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Berechtigungen. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du nutzt, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht genutzt wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Drücke unter **Schlüssel hinzufügen** auf den entsprechenden Eintrag, gib dem Schlüssel einen Namen, wähle die Berechtigungen und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht daher nicht aus, um sie zu öffnen.
