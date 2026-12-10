---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 41653e248bd5f7cc
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings und die Personen und Unternehmen in deinem Graph lesen.

Sie sehen jede Aufgabe an derselben Stelle wie in deiner Liste **Aufgaben** und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten und nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Information speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, können sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet sehen sie dann ebenfalls als erledigt, so wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du weißt, dass du es nicht warst. Sie können eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Wenn du darum bittest, können sie Aufgaben auch **Zurückstellen**, als **Nicht nötig** markieren, **Umbenennen** und zwischen Work und Personal **Verschieben**. Zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich erst um Bestätigung bitten kann.

Sie können auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht es eine Verbindung, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, so wie mit **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer umbenannten der alte Titel wiederhergestellt und bei einer verschobenen die Verschiebung rückgängig gemacht. Das Rückgängigmachen eines Versprechens öffnet es wieder. Bei „Nicht nötig“ hast du wie in der App 5 Minuten lang die Möglichkeit, die Aktion rückgängig zu machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KIs führen niemals Datensätze zusammen, löschen sie oder geben sie weiter. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Angabe der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, welche Regeln für dich besonders wichtig sind, welche Versprechen bald fällig sind und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch lesen, was unter **Lernen** steht: deine Regeln, allgemeine Informationen und wie du in den einzelnen Kanälen schreibst. So schreibt sie in deinem Stil.

Mit **Lesen und Bearbeiten** kann die KI speichern, worauf ihr euch im Chat geeinigt habt. Eine Information wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb wartet sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Deinen Schreibstil ändert sie nie.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas fehlt, eine darin erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, bekommst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drücke auf einer Machine, die auf deinem eigenen Computer läuft, zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Überprüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne dass sie neu gestartet werden muss. Beide Methoden erfordern diesen Schritt.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsdaten über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse selbst ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf Connect. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine teilt Claude mit, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude Customize und Skills und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne Customize und Connectors, drücke auf + Add und dann auf Add custom connector. Gib als Namen The Machine ein, füge die Adresse ein, drücke auf Continue und dann auf Add.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf Install plugin. Bei Business und Enterprise muss ein Admin die App möglicherweise erst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf + und dann auf Add custom MCP server. Gib als Namen The Machine ein, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drücke auf Create as a plugin. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server unterstützen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du diese Machine aus und bestätigst die Verbindung auf der eigenen Seite deiner Machine. Bei Verwendung der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder von deinem Konto trennen.

Deine Machine zeigt dir, welche KI eine Anfrage stellt. Wenn sie das nicht feststellen kann, zeigt sie dir, woher die Anfrage kommt. Verbinde sie nur, wenn du gerade selbst damit begonnen hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du aus, was sie sehen darf. Lege dann fest, wie lange die Verbindung bestehen soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen zurückzuschicken.

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was darin steht.

Bei deiner privaten Adresse sind alle Daten durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden wurde, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Option ist standardmäßig deaktiviert. Du kannst sie auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivieren. Die KI kann nur lesen, niemals Nachrichten senden oder löschen oder etwas als erledigt markieren.

Sie liest nur Nachrichten aus ihrem jeweiligen Bereich. Bestimmte Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten aus einem Board oder Projekt mit der Einstellung **Nur du**, Threads, die The Machine als vertraulich eingestuft hat (Geschäfte, Personal, rechtliche Angelegenheiten, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff wird unter **Aktivität** angezeigt, zusammen mit der Anzahl der Nachrichten und den betroffenen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange „Nachrichten“ aktiviert ist, musst du Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** bestätigen. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung. Diese Aktionen ändern nichts in deinem Graph und lassen sich mit **Rückgängig** rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig aktiv werden, wenn etwas passiert, zum Beispiel wenn eine neue Aufgabe erstellt wird, ein Briefing für eine Besprechung am nächsten Tag ansteht oder ein Versprechen am nächsten Tag fällig ist. Jeder Termin ist standardmäßig deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI deaktivierst, wird der Vorgang sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die eine Verbindung hergestellt haben. Jede wird einmal aufgeführt, zusammen mit ihren Berechtigungen, ihrem Bereich, dem Enddatum und der letzten Nutzung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um die Berechtigungen, den Bereich oder die Laufzeit anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du die Berechtigung auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Einschalten muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald du ihn wieder aktiviert hast.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**. Sie enthält den Zeitpunkt, die Verbindung, die Art des Aufrufs, das Ergebnis und die dafür geltenden Berechtigungen. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn du bei dieser KI bereits angemeldet warst, bleibt sie mit den neuen Berechtigungen verbunden, außer die vorherige Verbindung war deaktiviert, abgelaufen oder hatte weniger Berechtigungen. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Enddatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Benenne ihn unter **Schlüssel hinzufügen**, wähle die Berechtigungen und die Laufzeit aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du die Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten reicht also nicht aus, um Zugriff zu erhalten.
