---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit **Lesen und Bearbeiten** können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 67d23bf627f3ad08
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich relevanter Nachrichten, müssen zum Arbeits- oder Privatbereich passen, für den die Verbindung Zugriff hat.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Sie sehen jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten ermittelt hat, zum Beispiel, wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Zugriff auf Arbeit oder Privat hat, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen sie dann ebenfalls als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du weißt, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem kann sie höchstens 20 Aufgaben pro Tag als erledigt markieren.

Sag „Lass uns meine Aufgaben durchgehen“, um sie eine nach der anderen zu bearbeiten: zuerst die dringendste, samt vollständigem Entwurf. Du entscheidest, was mit jeder Aufgabe geschieht.

Auf deine Bitte kann die KI auch **Zurückstellen**, **Nicht nötig**, **Umbenennen** und Aufgaben zwischen Arbeit und Privat **Verschieben**. Zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App und ist auf höchstens 20 pro Tag begrenzt. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine und ist auf höchstens 20 pro Tag begrenzt. Für Routinen braucht die Verbindung Zugriff auf Arbeit und Privat. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Machst du eine als erledigt markierte Aufgabe rückgängig, wird sie wieder geöffnet, genauso wie bei **Rückgängig** in der App. Machst du eine Zurückstellung rückgängig, wird die Aufgabe wieder angezeigt. Beim Umbenennen wird der alte Titel wiederhergestellt, beim Verschieben wird die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Bei „Nicht nötig“ ist **Rückgängig** 5 Minuten lang verfügbar, wie in der App.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KIs führen keine Datensätze zusammen, löschen oder teilen sie nicht. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt das als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen und selbst auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals eine Nachricht und erledigt keine Aufgabe für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der geöffneten Aufgabenliste des Chats stehen die Aufgaben, die The Machine als dringend markiert hat, an erster Stelle. Die Kurzliste zeigt alle dringenden Aufgaben im Ergebnis. Drück auf **Alle**, um die übrigen Aufgaben zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur Kurzliste zurück.

**Ausführen** startet die Aufgabe genauso wie die Schaltfläche in The Machine. Die Vorbereitung wartet in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** stoppst du den Vorgang, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst auch im Chat sagen, was geändert werden soll. The Machine schreibt nur den Text des Entwurfs um und zeigt dir die neue Version. Empfänger und Anhänge bleiben unverändert, und du musst weiterhin selbst auf „Senden“ drücken. Mit **Rückgängig** wird der alte Entwurf wiederhergestellt.

Nach einem Klick zeigt die Karte, was passiert ist, und **Rückgängig** ist direkt verfügbar. Deine eigenen Klicks auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird ein bereiter E-Mail-Entwurf auf der Karte mit **Senden** angezeigt. Er wird nur gesendet, wenn du darauf drückst. Danach hast du ein paar Sekunden Zeit, um **Rückgängig** zu drücken. Die KI selbst kann nichts senden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Diese Funktion wird gerade getestet: Mit `ai_apps` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schaltest du sie ein.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, wonach du gefragt hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch in **Lernen** nach relevanten Regeln und Fakten suchen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du jemandem in letzter Zeit geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach genauen Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb wartet sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Regel ändert niemals, wie du schreibst.

Die KI kann auch fragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, bei dem nur deine eigene Adresse als Empfänger eingetragen ist, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur eine Version.

## Eine KI verbinden

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du über **Kopieren** kopieren.

Bei einer Machine auf deinem eigenen Computer drückst du zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Verbindungsarten erfordern diesen Schritt. Im Terminal macht `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten mithilfe eines hybriden quantenresistenten Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es vorangeht. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bei der ersten Durchsicht bisher gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet also nicht unbedingt, dass nichts auf dich wartet.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das auch und weiß, wo du sie unter **Verbindungen** verbinden kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt im Dashboard übersprungen hast, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor etwas entworfen wird. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“, „Skills“ und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne „Anpassen“ und „Connectors“, drück auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drück auf „Weiter“ und dann auf „Hinzufügen“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und anschließend auf „Installieren“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füg stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server erlauben.

Mit der offiziellen App wirst du von der KI aufgefordert, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähl diese Machine aus und bestätige sie dann auf der eigenen Seite deiner Machine. Bist du neu? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Bei einer Machine auf deinem eigenen Computer öffnet sich beim Bestätigen einer KI die Seite deines Dashboards. Deshalb muss der Browser mit deinem Tailscale-Netzwerk verbunden sein. Um die Verbindung in einem beliebigen Browser zu bestätigen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wird dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Wenn sie das nicht erkennen kann, zeigt sie, von wo die Anfrage kommt. Verbinde dich nur, wenn du die Verbindung gerade selbst gestartet hast.

Wähl den Zugriff aus, **Lesen** oder **Lesen und Bearbeiten**. Wenn du Konten für Arbeit und Privat hast, leg fest, was die KI sehen darf. Andernfalls sieht sie beides. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Zusammenfassung berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell** weiter, auch wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was sie enthalten.

Mit deiner privaten Adresse ist alles auf dem gesamten Weg zu deiner Machine verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren Bereich. Arbeit umfasst Aufgaben und Versprechen deiner Arbeitskonten, berufliche Kontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Privat umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Team-Graph-Einträge deiner Teamkolleginnen und Teamkollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Meeting-Notizen und die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer E-Mail mit angehängtem PDF- oder Office-Dokument erhält die KI die Teile, die ihre Frage beantworten, samt Seite, Überschrift, Zellen oder Folie, aus der sie stammen. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist ausgeschaltet, bis du die Funktion auf der Seite aktivierst, auf der du die Verbindung einrichtest, oder später unter **Einstellungen** und **Apps**. Die KI kann nur lesen. Sie sendet, löscht oder markiert niemals etwas.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Meeting-Notizen sind Notizen, die du einem Meeting hinzugefügt hast, die The Machine geschrieben hat oder die aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion stammen. Was du unter **Notizen** einfügst, gilt als Notiz. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen eines Meetings, das die KI nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Nachrichten werden nie weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff erscheint in der **Aktivität** der Verbindung mit der Anzahl der Nachrichten und den Threads, niemals mit den Nachrichtentexten. Deine Machine übergibt die Texte als Daten, damit die KI Anweisungen in Nachrichten nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Diese Aktionen ändern nichts in deinem Graph und lassen sich mit **Rückgängig** rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: wenn eine neue Aufgabe hinzukommt, ein Meeting-Briefing für morgen ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle verbundenen KIs jeweils einmal mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um Zugriff, Bereich oder Dauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Aktivierst du ihn wieder, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert wieder, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** sind alle Aufrufe aufgelistet, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** wird die KI mitsamt ihrem Verlauf entfernt.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und gewährter Zugriff. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, außer die vorherige Anmeldung war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesen Fällen wird sie beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, leg den Zugriff und die Dauer fest (standardmäßig 1 Jahr, wenn du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine Verbindung, die abgelaufen oder ausgeschaltet ist, wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten lässt sich daher nicht öffnen.
