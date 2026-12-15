---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 0429939625fb6154
---
## Was eine andere KI kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen werden, einschließlich zugehöriger Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten und nicht bei den offenen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet sehen die Aufgabe als erledigt, so wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie als erledigt markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag kann sie höchstens 20 Aufgaben als erledigt markieren.

Dasselbe gilt, wenn du darum bittest: **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App, höchstens 20-mal pro Tag. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich erst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine, höchstens 20-mal pro Tag. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** und lässt sich über **Rückgängig** rückgängig machen. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wieder eingeblendet, beim Umbenennen erhält sie ihren alten Titel zurück und beim Verschieben wird sie zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie nicht und teilt sie nicht. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI sendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald die KI weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** nach relevanten Regeln und Fakten suchen und nachlesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann nach Bedeutung oder genauem Wortlaut nach Regeln und Fakten suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat einigt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst, wie deine Machine selbst arbeitet. Deshalb bleibt sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas ausgefüllt werden muss, eine erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zuerst zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, bekommst du nur einen davon.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Bei beiden gibt es die Schaltfläche **Kopieren**.

Drücke auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Dann öffnet sich eine Seite in deinem Konto: Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsdaten per hybrider Post-Quanten-Schlüsselaushandlung (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse automatisch ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App unter den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bisher beim ersten Durchlauf gelesen hat und ungefähr wann deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet dann nicht, dass es noch nichts für dich gibt.

Der Skill von The Machine erklärt Claude, wann deine Machine verwendet werden soll: zuerst das Briefing, dann deine Regeln und deine Schreibweise, bevor die KI etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne „Anpassen“ und „Connectors“, drücke auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drücke auf „Weiter“ und dann auf „Hinzufügen“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Plugin installieren“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drücke auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähle diese Machine aus und bestätige dann auf der eigenen Seite deiner Machine. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt dir, welche KI anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du diesen Vorgang gerade selbst gestartet hast.

Wähle, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähle aus, was die KI sehen darf. Wähle dann die Dauer: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was sie enthalten.

Mit deiner privaten Adresse ist alles bis zu deiner Machine Ende-zu-Ende-verschlüsselt. Die Cloud leitet es nur weiter und kann es nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir ausgewählten Berechtigungen. Unter **Einstellungen** und **Apps** ist bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angegeben.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Personen aus dem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder gehen niemals an eine externe KI.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einem PDF beziehungsweise einer Office-Datei im Anhang einer E-Mail erhält die KI die Teile, die ihre Frage beantworten, samt der jeweiligen Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie entsprechend.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist ausgeschaltet, bis du die Funktion auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Die KI liest nur: Sie sendet, löscht oder markiert nichts.

Die KI kann eine Nachricht nach ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Die KI liest nur Nachrichten aus ihrem Bereich. Manche Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, muss nicht bestätigt werden: Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** kannst du die Änderung rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT von selbst loslegen, wenn etwas passiert: eine neue Aufgabe, ein Besprechungsbriefing für morgen oder ein morgen fälliges Versprechen. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** und lassen sich mit **Rückgängig** rückgängig machen. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Für jede KI werden ihre Zugriffsrechte, ihr Bereich, das Ablaufdatum und die letzte Verwendung angezeigt. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um die Zugriffsrechte, den Bereich oder die Dauer zu ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Mit **Aus** werden auch alle Anmeldungen beendet. Wenn du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine die neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**: wann der Aufruf erfolgte, um welche Verbindung es ging, welche Art von Aufruf es war, das Ergebnis und welche Zugriffsrechte galten. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn du bei dieser KI bereits angemeldet warst, bleibt die Verbindung mit den neuen Zugriffsrechten bestehen, es sei denn, die vorherige war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Benenne ihn unter **Schlüssel hinzufügen**, wähle die Zugriffsrechte und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine Verbindung, die abgelaufen oder ausgeschaltet ist, wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck für jede Anmeldung. Eine Kopie ihrer Daten lässt sich deshalb nicht öffnen.
