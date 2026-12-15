---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 077a7d6eec828b50
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich zugehöriger Nachrichten, müssen zum Arbeits- oder Privatbereich der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person: Die KI sieht dann die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten festgehalten hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur den Arbeits- oder Privatbereich sieht, bekommt nur diesen Teil zu sehen. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Vertragssache als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine geteilte Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie als erledigt markiert hat, damit du weißt, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln durchzugehen: zuerst die dringendste, samt vollständigem Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt, wenn du darum bittest, eine Aufgabe **Zurückzustellen**, als **Nicht nötig** zu markieren, **Umbenennen** oder zwischen Arbeit und Privat zu **Verschieben**, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. Nicht nötig, Umbenennen und Verschieben werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht es eine Verbindung, die sowohl Arbeit als auch Privat sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du bei einer als erledigt markierten Aufgabe auf **Rückgängig** klickst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. Bei einem Versprechen wird es wieder geöffnet. Für „Nicht nötig“ ist **Rückgängig** fünf Minuten lang verfügbar, wie in der App.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Gespeicherte Inhalte werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als deren Aussage, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst liest und auf „Senden“ klickst. Eine verbundene KI sendet niemals Nachrichten und erledigt niemals Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Grenzen und jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt.

**Ausführen** startet die Aufgabe so wie die entsprechende Schaltfläche in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange er noch läuft.

Nach dem Klick zeigt die Karte, was passiert ist, und direkt dort gibt es **Rückgängig**. Deine eigenen Klicks auf der Karte zählen nicht zum Tageslimit der KI.

Diese Funktion wird gerade getestet: `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schaltet sie ein.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Übersicht: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Übersicht nur zu diesem Thema abrufen. Unter **Lernen** kann sie außerdem passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach genauen Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** klickst. Sie verändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas fehlt, eine darin erwähnte Datei, die nicht vorhanden ist, oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, klicke zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Dasselbe geht im Terminal mit `assistant pair`.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, übermittelt es deiner Machine die Anmeldedaten für die Kopplung mithilfe eines hybriden quantensicheren Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude klicke auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und klicke dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Du hast deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Durchlauf bisher gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst die Übersicht, dann deine Regeln und deinen Schreibstil, bevor die KI etwas entwirft. Klicke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“ und „Connectors“, klicke auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, klicke auf „Weiter“ und dann auf „Hinzufügen“.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code klicke auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Für ChatGPT klicke auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und klicke dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise erst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, klicke auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und klicke auf „Als Plugin erstellen“. Dein Abo oder dein Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App wirst du von der KI aufgefordert, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige sie dann auf der eigenen Seite deiner Machine. Noch nicht eingerichtet? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht erneut gefragt. Bei einer privaten Adresse wird die KI direkt mit deiner Machine verbunden.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), wie Claude Code oder Cursor, können auch die Adresse deines Dashboards mit angehängtem `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen**, **Konto** kannst du eine Machine auf deinem eigenen Computer wieder von deinem Konto trennen.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Stelle nur dann eine Verbindung her, wenn du den Vorgang gerade selbst gestartet hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Arbeits- als auch Privatkonten hast, wählst du aus, was die KI sehen kann. Lege dann fest, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Klicke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI wählst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Die erste Übersicht der neuen KI umfasst die letzten sieben Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die auf deiner Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen**, **Modell**. Deshalb laufen sie weiter, wenn du eine KI unter **Einstellungen**, **Apps** entfernst. Wenn du das Abo für dieses Modell kündigst, pausieren die Hintergrundaufgaben, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Bei einer privaten Adresse ist alles bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Arbeit umfasst Aufgaben und Versprechen deiner Arbeitskonten, berufliche Kontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Privat umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht die KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus den Team Graphs deiner Teammitglieder werden niemals an eine externe KI übermittelt.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einem PDF- oder Office-Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, samt Seitenzahl, Überschrift, Zellen oder Folie, aus denen sie stammen. Sie findet außerdem frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist deaktiviert, bis du die Funktion auf der Verbindungsseite oder später unter **Einstellungen**, **Apps** aktivierst. Die KI kann nur lesen: Sie sendet und löscht nichts und markiert auch nichts.

Die KI kann eine Nachricht nach ihrer Bedeutung finden, auch wenn die Suche andere Wörter verwendet. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Die KI liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem Board oder Projekt **Nur du** verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesezugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den betroffenen Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine übermittelt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Klicke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, muss nicht bestätigt werden: Dabei wird nichts in deinem Graph geändert, und mit **Rückgängig** machst du die Änderung rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig aktiv werden, wenn etwas passiert: eine neue Aufgabe, eine Besprechungsübersicht für morgen oder ein morgen fälliges Versprechen. Alle Termine sind zunächst deaktiviert. Du kannst sie unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen könnte, und niemals Informationen von davor.

Die KI kann weiterhin nichts versenden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI deaktivierst, wird der Vorgang sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle verbundenen KIs jeweils einmal mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung zu sehen. **Nachrichten** lässt sich direkt dort ein- und ausschalten. Klicke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Die Änderung gilt beim nächsten Aufruf. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, sobald du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder einschaltest.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine vor der Rückgabe der Antworten deine neuen Einstellungen. Wenn du den Zugriff ausschaltest, werden die Antworten nicht mehr mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft, auch nach **Entfernen**: wann der Aufruf stattfand, welche Verbindung verwendet wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und die damaligen Zugriffsrechte. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Bestätigung die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, außer die vorherige Verbindung war deaktiviert, abgelaufen oder hatte weniger Zugriff. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Klicke unter **Schlüssel hinzufügen** auf **Schlüssel hinzufügen**, gib dem Schlüssel einen Namen und wähle den Zugriff und die Dauer aus (standardmäßig ein Jahr, wenn du keine kürzere Dauer wählst). Klicke dann auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten allein reicht also nicht aus, um auf sie zuzugreifen.
