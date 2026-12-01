---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 535c8d1629b98d66
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings sowie die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: Fakten speichern, Details, Felder und Tags korrigieren oder einer Personenübersicht eine Zeile hinzufügen.

Jede Änderung wird unter **Aktivität** angezeigt und kann mit **Rückgängig** rückgängig gemacht werden. Sie führen niemals Datensätze zusammen, löschen oder teilen sie. Gespeicherte Inhalte sind mit **AI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als deren Aussage, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf **Senden** gedrückt hast. Eine verbundene KI versendet nichts und handelt nie in deinem Namen.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Übersicht: wer du bist, welche Regeln dir besonders wichtig sind und was sich seit ihrem letzten Besuch geändert hat. Sie kann auch lesen, was unter **Lernen** gespeichert ist: deine Regeln, allgemeine Fakten und deinen Schreibstil in den einzelnen Kanälen. So schreibt sie wie du.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Ein Fakt wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Deinen Schreibstil ändert sie nie.

Sie kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas fehlt, eine erwähnte, aber nicht vorhandene Datei oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Fragt eine KI zweimal hintereinander nach derselben Aufgabe oder demselben Entwurf, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du mit **Kopieren** kopieren.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch verbunden, ohne Neustart. Das ist bei beiden Methoden nötig.

Danach richtet deine Machine automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf Connect. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine zeigt Claude, wann es deine Machine verwenden soll: zuerst die Übersicht, dann deine Regeln und deinen Schreibstil, bevor es etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Nenne den Connector The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne den Server The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet dich die KI, dich mit deinem Konto bei The Machine anzumelden. Wenn du mehr als eine Machine hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Network (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Verbinde dich nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähle aus, was sie sehen darf. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist die einfachere Lösung: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Mit deiner privaten Adresse sind alle Daten auf dem gesamten Weg zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was sie sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Work-Konten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Einstellung ist zunächst deaktiviert. Du kannst sie beim Verbinden oder später unter **Einstellungen** und **Apps** aktivieren. Die KI kann nur lesen: Sie sendet und löscht nichts und markiert auch nichts.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten in einem Board oder Projekt mit der Einstellung **Nur du**, Unterhaltungen, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit oder Geld), Unterhaltungen, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff wird unter **Aktivität** angezeigt, einschließlich der Anzahl der Nachrichten und der Unterhaltungen, aber ohne deren Inhalt. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange „Nachrichten“ aktiviert ist, musst du Änderungen am Graph einer KI mit **Lesen und Bearbeiten** bestätigen. Drück unter **Aktivität** bei der Änderung auf **Übernehmen** oder **Verwerfen**.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbst aktiv werden, wenn etwas passiert: zum Beispiel bei einer neuen Aufgabe, einem Briefing für ein Meeting am nächsten Tag oder einem Versprechen, das am nächsten Tag fällig ist. Jeder Termin ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen konnte, und keine Informationen aus der Zeit davor.

Die KI kann weiterhin nichts versenden. Ihre Änderungen werden unter **Aktivität** angezeigt und können mit **Rückgängig** rückgängig gemacht werden. Wenn du einen Termin oder die KI deaktivierst, wird sie sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle KIs zu sehen, die sich einmal verbunden haben. Angezeigt werden ihre Zugriffsrechte, ihr Bereich, das Ablaufdatum und die letzte Nutzung. Dort kannst du auch **Nachrichten** ein- und ausschalten. Drück auf **Ändern**, um Zugriffsrechte, Bereich oder Laufzeit anzupassen. Der nächste Zugriff verwendet die neuen Einstellungen. Unter **Aktivität** werden alle Zugriffe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung und ihren Verlauf.

Unter **Aktivität** bleiben die Details jedes Zugriffs 90 Tage lang erhalten. Eine kurze Zeile pro Zugriff bleibt dauerhaft gespeichert, auch nach dem **Entfernen**: wann er stattfand, welche Verbindung verwendet wurde, um welche Art von Zugriff es ging, das Ergebnis und welche Zugriffsrechte galten. Gespeichert werden keine Inhalte, die die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn du bei dieser KI bereits angemeldet bist, bleibt die Verbindung mit den neuen Zugriffsrechten bestehen. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die du 90 Tage lang nicht verwendest, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Zugriffsrechte und die Laufzeit aus und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Zugriff wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten ermöglicht keinen Zugriff.
