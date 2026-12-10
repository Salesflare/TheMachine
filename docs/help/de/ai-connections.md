---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: cb9160e823a7114e
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen bestimmten Skill zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wird, einschließlich zusammenhängender Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Sie sehen jede Aufgabe dort, wo sie in deiner **Aufgaben**-Liste steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, können sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Sache mit dem Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie als erledigt markiert hat, damit du siehst, dass du es nicht warst. Sie können eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Dasselbe gilt auf deine Bitte für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, zum Beispiel: „Stell die Rechnungssache bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Sie können auch ein Versprechen als erledigt oder nicht nötig markieren, sein Fälligkeitsdatum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen ist eine Verbindung erforderlich, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** und lässt sich mit **Rückgängig** zurücknehmen. Wenn du bei einer als erledigt markierten Aufgabe auf **Rückgängig** drückst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer umbenannten der alte Titel wiederhergestellt und bei einer verschobenen die Verschiebung rückgängig gemacht. Bei einem Versprechen wird es wieder geöffnet. Bei „Nicht nötig“ kannst du die Aktion wie in der App 5 Minuten lang rückgängig machen.

Wie in der App nimmt „Rückgängig“ nicht zurück, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Sie führen keine Datensätze zusammen, löschen oder teilen sie nicht. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI verschickt niemals Nachrichten und erledigt niemals Aufgaben für dich.

## Was die KI von dir lernt

Zu Beginn eines Chats erhält die KI eine kurze Übersicht: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Übersicht nur zu diesem Thema abrufen. Unter **Lernen** kann sie außerdem relevante Regeln und Fakten nachschlagen und sehen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach Bedeutung oder exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat geeinigt habt. Eine Tatsache wird sofort gespeichert und erscheint unter **Aktivität** mit **Rückgängig**. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas ausgefüllt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drücke bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto: Prüfe, ob dort derselbe Code steht, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden benötigen diesen Schritt.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Anmeldedaten für die Kopplung über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert einige Minuten.

Um Claude zu verbinden, drücke auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drücke dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die Verbindung in den Organisationseinstellungen hinzu.

Der Skill von The Machine erklärt Claude, wann deine Machine verwendet werden soll: zuerst die Übersicht, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“, „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Anpassen“ und „Connectors“, drücke auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drücke auf „Weiter“ und dann auf „Hinzufügen“.

Um ChatGPT zu verbinden, drücke auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drücke dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Administrator die Verbindung möglicherweise zuerst erlauben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server erlauben.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wähle diese Machine aus, wenn du mehrere hast, und bestätige die Verbindung anschließend auf der eigenen Seite deiner Machine. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Kann sie das nicht erkennen, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähle aus, was die KI sehen darf. Lege dann fest, wie lange der Zugriff gilt: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die KI ohne Zugriff zurückzuschicken.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was darin steht.

Bei deiner privaten Adresse sind alle Daten bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI die Quellen einer Aufgabe nur anhand von Absender, Betreff und Datum.

Datensätze im Team Graph von Kolleginnen und Kollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Funktion ist zunächst ausgeschaltet. Aktiviere sie entweder auf der Seite, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. Die KI kann nur lesen: Sie versendet, löscht oder markiert nichts.

Die KI kann Nachrichten nach ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den Threads, niemals mit den Nachrichtentexten. Deine Machine übergibt die Texte als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, wartet nicht auf deine Zustimmung: Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für die Besprechung am nächsten Tag oder ein morgen fälliges Versprechen. Jeder Termin ist zunächst ausgeschaltet. Aktiviere ihn unter **Ändern**. Die KI erhält dann den Titel und eine kurze Erklärung, aber keine Informationen, die sie nicht ohnehin bereits lesen könnte, und niemals rückwirkend etwas aus der Vergangenheit.

Die KI kann weiterhin nichts versenden. Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die KI sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede verbundene KI einmal mit ihren Berechtigungen, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Verwendung zu sehen. **Nachrichten** kannst du dort direkt ein- und ausschalten. Drücke auf **Ändern**, um die Berechtigungen, den Bereich oder die Gültigkeitsdauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Wenn du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder eingeschaltet ist.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** entfernst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: wann der Aufruf erfolgte, welche Verbindung ihn hergestellt hat, um welche Art von Aufruf es sich handelte, das Ergebnis und die dabei geltenden Berechtigungen. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, außer die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Berechtigungen. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Drücke unter **Schlüssel hinzufügen** auf **Schlüssel erstellen**, gib dem Schlüssel einen Namen und wähle die Berechtigungen und die Gültigkeitsdauer aus. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie dieser Daten reicht also nicht aus, um sich anzumelden.
