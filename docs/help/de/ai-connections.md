---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit Lesen und Bearbeiten können sie außerdem Aufgaben hinzufügen, als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 8e6102f03d24eac0
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings und die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Information speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, können sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **„Erledigt markieren“** in der App: Auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe ebenfalls als erledigt angezeigt, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat. So siehst du, dass du es nicht warst. Sie können eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du bei einer als erledigt markierten Aufgabe auf **Rückgängig** klickst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Wie in der App werden dadurch keine Informationen zurückgenommen, die eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Sie führen Datensätze nie zusammen, löschen oder teilen sie nicht. Gespeicherte Informationen werden mit **KI:** und dem Namen der KI markiert. Deine Machine behandelt sie als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ geklickt hast. Eine verbundene KI sendet niemals Nachrichten und erledigt auch keine Aufgaben für dich.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, welche Regeln für dich besonders wichtig sind und was sich seit ihrem letzten Besuch geändert hat. Sie kann auch lesen, was unter **Lernen** steht: deine Regeln, allgemeine Informationen und wie du in den einzelnen Kanälen schreibst. So schreibt sie in deinem Stil.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat geeinigt habt. Eine Information wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** klickst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ausgefüllt werden muss, eine erwähnte Datei, die nicht angehängt ist, oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, klicke zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto: Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden benötigen diesen Schritt.

Anschließend richtet deine Machine automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude klicke auf **In Claude hinzufügen** oder öffne [The Machine in Claudes Verzeichnis](https://claude.ai/directory/the-machine) und klicke dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine erklärt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Stil, bevor etwas entworfen wird. Klicke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne „Anpassen“ und „Connectors“, klicke auf „+ Add“ und dann auf „Add custom connector“. Nenne ihn The Machine, füge die Adresse ein, klicke auf „Continue“ und dann auf „Add“.

Für ChatGPT klicke auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und klicke dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise erst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, klicke auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und klicke auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto entfernen.

Deine Machine zeigt dir, welche KI eine Anfrage stellt. Wenn sie das nicht feststellen kann, zeigt sie dir, woher die Anfrage kommt. Verbinde sie nur, wenn du die Verbindung gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähle aus, worauf sie zugreifen darf. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Klicke auf **Verbinden** oder auf **Abbrechen**, um die KI ohne Zugriff zurückzuschicken.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse werden alle Daten durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

So oder so entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was sie sehen kann

Eine Verbindung hat nur Zugriff auf ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Work-Konten, Personen, Unternehmen und Projekte aus Work sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Funktion ist ausgeschaltet, bis du sie auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Die KI kann nur lesen. Sie sendet, löscht und markiert nichts.

Sie liest nur Nachrichten aus ihrem jeweiligen Bereich. Bestimmte Nachrichten werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Nachrichten auf einem Board oder in einem Projekt mit der Einstellung **Nur du**, Nachrichtenverläufe, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Nachrichtenverläufe, die du privat gehalten hast, sowie gelöschte Nachrichten.

Jeder Lesezugriff wird unter **Aktivität** angezeigt, mit der Anzahl der Nachrichten und den jeweiligen Nachrichtenverläufen, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgt.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph, die eine KI mit **Lesen und Bearbeiten** vorgenommen hat, auf deine Bestätigung. Klicke in **Aktivität** bei der Änderung auf **Übernehmen** oder **Verwerfen**. Das Markieren einer Aufgabe als erledigt wartet nicht: Es ändert nichts an deinem Graph, und mit **Rückgängig** wird die Aufgabe wieder geöffnet.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing zu einem morgigen Meeting oder ein morgen fälliges Versprechen. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen aus der Vergangenheit.

Sie kann weiterhin nichts versenden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird sie sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle KIs zu sehen, die sich verbunden haben, jeweils mit Zugriff, Bereich, Ablaufdatum und letzter Nutzung. **Nachrichten** kannst du dort ein- und ausschalten. Klicke auf **Ändern**, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Die Änderung gilt beim nächsten Aufruf. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, nachdem du den Zugriff wieder aktiviert hast. Ein Schlüssel funktioniert wieder, sobald du ihn erneut aktivierst.

Unter **Aktivität** findest du alle Aufrufe, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: wann, welche Verbindung, welche Art von Aufruf, das Ergebnis und welche Zugriffsrechte galten. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, außer die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Rechte. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Unter **Schlüssel hinzufügen** gibst du dem Schlüssel einen Namen, wählst die Zugriffsrechte und die Gültigkeitsdauer aus und klickst auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI übermittelt ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten allein ermöglicht keinen Zugriff.
