---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 2ad296f9dfe735eb
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen Skill namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich zugehöriger Nachrichten, müssen in den Work- oder Personal-Zugriff der Verbindung fallen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person: Die KI sieht die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten geschrieben hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch eine geteilte Aufgabenseite und deine Fleet zeigen die Aufgabe als erledigt an, so wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand aussteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie nacheinander abzuarbeiten: zuerst die dringendste, mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 pro Aktion möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 pro Aktion möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Rückgängigmachen bei einer als erledigt markierten Aufgabe verwendest, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. Bei einem Versprechen wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Was sie speichert, ist mit **KI:** und ihrem Namen markiert. Deine Machine behandelt es als Angabe der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen und selbst auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen, mit **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** auf jeder Karte sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

**Ausführen** startet die Aufgabe wie die Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem versandfertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch sagen, was geändert werden soll. The Machine schreibt nur den Text des Entwurfs um und zeigt dir die neue Version. Empfänger und Anhänge bleiben gleich, und du musst weiterhin selbst auf „Senden“ drücken. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach einem Klick zeigt die Karte direkt, was passiert ist, mit **Rückgängig** gleich daneben. Deine eigenen Klicks auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird ein versandfertiger E-Mail-Entwurf mit **Senden** auf der Karte angezeigt. Er wird erst gesendet, wenn du darauf drückst. Danach hast du ein paar Sekunden Zeit für **Rückgängig**. Die KI selbst kann nichts senden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Diese Funktion wird gerade erprobt: Mit `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du sie aktivieren.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** nach passenden Regeln und Fakten suchen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du einer Person kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann nach Bedeutung oder nach exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du **Freigeben** oder **Verwerfen** auswählst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ausgefüllt werden muss, eine erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, geht zur Überarbeitung zurück an die KI. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du ihn nur einmal.

## Eine Verbindung herstellen

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Dann öffnet sich eine Seite in deinem Konto: Prüfe, ob derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt. Dasselbe erledigt `assistant pair` im Terminal.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Kopplung über einen hybriden postquanten-sicheren Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Durchlauf bisher gelesen hat und wann deine ersten Aufgaben ungefähr bereitstehen. Eine leere Liste bedeutet dann nicht, dass nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard aufschiebst, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor die KI etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“, „Skills“ und lade ihn hoch.

Um stattdessen in Claude eine Adresse zu verwenden, öffne „Customize“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Gib der Verbindung den Namen The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App stellt eine Verbindung zu einer gehosteten Machine her und auch zu einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, füg stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Gib ihm den Namen The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Zum ersten Mal hier? Auf derselben Seite, auf der du deine Machine startest, wählst du aus, was Claude oder ChatGPT tun darf. Die KI fragt nicht noch einmal. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, öffnet sich die Seite deines Dashboards. Der Browser muss also mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt, welche KI eine Verbindung anfragt. Kann sie das nicht feststellen, zeigt sie an, woher die Anfrage kommt. Verbinde die KI nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähl aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die deine Machine ausführt, sind zwei verschiedene Dinge. Aufgaben im Hintergrund laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie laufen also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du den Tarif für dieses Modell, pausieren Aufgaben im Hintergrund, bis du dich bei einem anderen anmeldest. Siehe [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was darin steht.

Mit deiner privaten Adresse ist alles durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir ausgewählten Berechtigungen. Unter **Einstellungen** und **Apps** ist bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angegeben.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen geschäftlichen Konten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze im Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, mit der jeweiligen Seite, Überschrift, den Zellen oder der Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Funktion auf der Seite aktivieren, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. Die KI kann nur lesen: Sie sendet, löscht oder markiert niemals etwas.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn sie bei der Suche andere Wörter verwendet. Wenn eine Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Besprechungsnotizen sind Notizen, die du einer Besprechung hinzugefügt hast, die The Machine geschrieben hat oder die aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion stammen. Was du unter **Notizen** einfügst, zählt als Notizen. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Inhalte werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit den Texten. Deine Machine übergibt die Texte als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei ändert sich nichts in deinem Graph, und mit **Rückgängig** machst du die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: zum Beispiel bei einer neuen Aufgabe, einem Briefing für eine Besprechung am nächsten Tag oder einem Versprechen, das am nächsten Tag fällig ist. Jeder Termin ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte. Sie erhält niemals Informationen von davor.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI deaktivierst, wird der Vorgang sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle KIs zu sehen, die sich verbunden haben, jeweils mit Zugriff, Bereich, Ablaufdatum und letzter Verwendung. **Nachrichten** kannst du dort direkt aktivieren oder deaktivieren. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Mit dem Zugriff **Aus** werden auch alle Anmeldungen beendet. Die KI muss sich nach dem erneuten Aktivieren wieder anmelden. Ein Schlüssel funktioniert danach wieder.

Wenn eine Suche nach Ergebnissen anhand der Bedeutung noch läuft oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine die neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird die KI pausiert: Alle Anmeldungen werden beendet, ihr Verlauf bleibt erhalten. Mit **Entfernen** entfernst du sie samt Verlauf.

Unter **Aktivität** werden die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt für immer erhalten, auch nach **Entfernen**: wann der Aufruf stattfand, welche Verbindung genutzt wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und die Berechtigungen. Die gespeicherten Daten enthalten nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, außer die vorherige war deaktiviert, abgelaufen oder mit weniger Zugriff versehen. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Berechtigungen und die Dauer aus (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel gleich, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Mit einer Kopie ihrer Daten lässt sich deshalb nichts öffnen.
