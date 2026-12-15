---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: d486f1023aaa4903
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich zusammengehöriger Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Sie sehen jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** können sie außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Information speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte können sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird sie als erledigt angezeigt, genauso wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du weißt, dass du es nicht warst. Sie können eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App dich vorher um Bestätigung bitten kann.

Sie können außerdem ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht es eine Verbindung, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wieder eingeblendet, beim Umbenennen wird der alte Titel wiederhergestellt und beim Verschieben wird sie zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. Bei „Nicht nötig“ ist **Rückgängig** wie in der App 5 Minuten lang verfügbar.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KIs führen niemals Datensätze zusammen, löschen sie oder teilen sie. Gespeicherte Informationen werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als Angaben der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI sendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann außerdem unter **Lernen** nach relevanten Regeln und Fakten suchen und nachlesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat einigt. Fakten werden sofort gespeichert und lassen sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie verändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch auszufüllenden Angaben, einer darin erwähnten, aber nicht vorhandenen Datei oder nur deiner eigenen Adresse geht zur Überarbeitung zurück an die KI. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse, die für jede Machine gleich ist: `https://mcp.themachine.computer/mcp`. Außerdem findest du dort **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Für beide gibt es die Schaltfläche **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto: Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine verbindet sich automatisch, ohne Neustart. Beide Methoden erfordern diesen Schritt.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten über einen hybriden Post-Quantum-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf Connect. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es vorangeht. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie beim ersten Durchsehen bisher gelesen hat und wann ungefähr deine ersten Aufgaben angezeigt werden. Eine leere Liste bedeutet dann nicht, dass noch nichts deine Aufmerksamkeit braucht.

Der Skill von The Machine erklärt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und „Connectors“, drücke auf + Add und dann auf Add custom connector. Nenne ihn The Machine, füge die Adresse ein, drücke auf Continue und dann auf Add.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf Install plugin. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, fügst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drücke auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf Create as a plugin. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wähle diese Machine aus, wenn du mehrere hast, und bestätige die Verbindung auf der eigenen Seite deiner Machine. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Kann sie das nicht erkennen, zeigt sie dir, woher die Anfrage kommt. Verbinde sie nur, wenn du gerade selbst damit angefangen hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähle aus, was sie sehen kann. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die KI ohne Zugriff abzuweisen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Information, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Für jede KI wählst du den Zugriff, die für sie sichtbaren Inhalte, **Nachrichten** und die Dauer erneut aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Aufgaben im Hintergrund laufen mit dem Modell unter **Einstellungen** und **Modell** weiter, auch wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was darin steht.

Bei deiner privaten Adresse ist alles bis zu deiner Machine Ende-zu-Ende verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles Übrige. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im E-Mail-Anhang erhält die KI die Abschnitte, die ihre Frage beantworten, samt Seiten-, Überschriften-, Zellen- oder Folienangabe. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Funktion auf der Seite aktivieren, auf der du die KI verbindest, oder später unter **Einstellungen** und **Apps**. Sie kann nur lesen: Niemals werden Nachrichten gesendet, gelöscht oder markiert.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn die Suche andere Wörter verwendet. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Sie liest nur Nachrichten aus ihrem Bereich. Manche Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalangelegenheiten, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesezugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, sie zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei wird nichts in deinem Graph geändert, und **Rückgängig** macht die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT von selbst aktiv werden, wenn etwas passiert: eine neue Aufgabe, ein Briefing für eine Besprechung am nächsten Tag oder ein am nächsten Tag fälliges Versprechen. Jeder Termin ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird der Vorgang sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede KI zu sehen, die eine Verbindung hergestellt hat. Jede wird einmal mit ihrem Zugriff, Bereich, Ablaufdatum und letzter Verwendung aufgeführt. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert danach wieder.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mehr mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die KI und ihren Verlauf.

Unter **Aktivität** bleiben die Einzelheiten jeder Anfrage 90 Tage lang erhalten. Eine kurze Zeile pro Anfrage bleibt dauerhaft, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und verwendeter Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Anmeldung war deaktiviert, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Drücke unter **Schlüssel hinzufügen** auf **Schlüssel erstellen**, gib dem Schlüssel einen Namen und wähle den Zugriff und die Dauer aus. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgewiesen, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten öffnet also nichts.
