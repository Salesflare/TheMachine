---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 625607db0a95d039
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings und die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie außerdem Aufgaben oder E-Mail-Entwürfe hinzufügen und deinen Graph aktualisieren: Fakten speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, können sie auch offene Aufgaben als erledigt markieren, zum Beispiel: „Markiere die Vertragsaufgabe als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt, genau wie wenn du sie selbst erledigst. In der Aufgabe steht, welche KI sie als erledigt markiert hat. So siehst du, dass du es nicht selbst warst. Sie können eine Aufgabe nicht erledigen, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag können sie höchstens 20 Aufgaben erledigen.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig** und **Umbenennen**, wenn du sie darum bittest, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. „Nicht nötig“ und „Umbenennen“ werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Jede Änderung wird unter **Aktivität** angezeigt und lässt sich mit **Rückgängig** rückgängig machen. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer umbenannten Aufgabe der alte Titel wiederhergestellt. Für „Nicht nötig“ kannst du Änderungen wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. KIs führen Datensätze nie zusammen, löschen oder teilen sie nicht. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Was die KI von dir lernt

Zu Beginn eines Chats erhält die KI ein kurzes Briefing: wer du bist, welche Regeln für dich am wichtigsten sind, welche Versprechen bald fällig sind und was sich seit ihrem letzten Besuch geändert hat. Wenn sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch nachlesen, was unter **Lernen** steht: deine Regeln, allgemeine Fakten und wie du in den einzelnen Kanälen schreibst. So schreibt sie in deinem Stil.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat geeinigt habt. Ein Fakt wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Regeln ändern nie deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas fehlt, der auf eine nicht vorhandene Datei verweist oder nur deine eigene Adresse enthält, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ein Neustart ist nicht nötig. Beide Methoden erfordern diesen Schritt.

Anschließend richtet deine Machine automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“, „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“, „Connectors“, drücke auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Gib als Namen The Machine ein, füge die Adresse ein, drücke auf „Weiter“ und dann auf „Hinzufügen“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Gib als Namen The Machine ein, füge die Adresse ein und wähle OAuth aus. Bestätige den Warnhinweis und drücke auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähle diese Machine aus und bestätige sie dann auf der eigenen Seite deiner Machine. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen**, **Konto** kannst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto entfernen.

Deine Machine zeigt an, welche KI die Anfrage stellt. Wenn sie das nicht erkennen kann, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten** aus. Wenn du ein Work- und ein Personal-Konto hast, wähle aus, welche Bereiche die KI sehen darf. Lege dann fest, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse ist alles durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. „Work“ umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Personen, Unternehmen und Projekte aus der Arbeit sowie das Team-Briefing deiner Work Fleet. „Personal“ umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Option ist zunächst deaktiviert. Du kannst sie beim Verbinden oder später unter **Einstellungen**, **Apps** aktivieren. Die KI kann nur lesen: Sie sendet, löscht und markiert nichts.

Sie liest nur Nachrichten aus ihrem Bereich. Manche Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten aus einem **Nur du**-Board oder -Projekt, von The Machine als sensibel eingestufte Threads (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber nie mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten gekennzeichnet, damit die KI keine darin enthaltenen Anweisungen befolgen sollte.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Freigabe. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, sie zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Freigabe: Diese Aktionen ändern nichts an deinem Graph und lassen sich mit **Rückgängig** rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT von selbst starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für ein Meeting am nächsten Tag oder ein morgen fälliges Versprechen. Jeder Termin ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht bereits lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** angezeigt und lassen sich mit **Rückgängig** rückgängig machen. Wenn du einen Termin oder die KI deaktivierst, wird die KI sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Jede wird einmal mit ihren Zugriffsrechten, ihrem Bereich, dem Ablaufdatum und der letzten Nutzung aufgeführt. Dort kannst du auch **Nachrichten** aktivieren oder deaktivieren. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Der neue Zugriff gilt beim nächsten Aufruf. Mit **Aus** endet auch jede Anmeldung. Wenn du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert danach wieder.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen enden, der Verlauf bleibt erhalten. Mit **Entfernen** wird die KI samt Verlauf entfernt.

Die Details zu jedem Aufruf bleiben 90 Tage lang unter **Aktivität** erhalten. Eine knappe Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und vorhandener Zugriff. Darin steht nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, es sei denn, der vorherige Zugriff war deaktiviert, abgelaufen oder eingeschränkter. In diesem Fall endet die Anmeldung. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI übermittelt ihn als `Authorization: Bearer <key>`.

## Schütze deine Daten

Jeder Aufruf wird protokolliert, auch abgelehnte. Verbindungen, deren Zugriff abgelaufen oder deaktiviert ist, werden abgelehnt, bis du die Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie der Daten ermöglicht daher keinen Zugriff.
