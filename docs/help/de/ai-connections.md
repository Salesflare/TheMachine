---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 630f9099602c1512
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wurde, einschließlich zugehöriger Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten und nicht bei den offenen Aufgaben.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI außerdem, was deine Machine aus deinen Nachrichten festgehalten hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: Fakten speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann die KI eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer gemeinsamen Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt, so wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Außerdem gilt ein Tageslimit von 20 Aufgaben.

Sag „Gehen wir meine Aufgaben durch“, um sie nacheinander durchzugehen: zuerst die dringendste, mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt, wenn du **Zurückstellen**, **Nicht nötig**, **Umbenennen** oder **Verschieben** zwischen Work und Personal anforderst, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion gilt ein Tageslimit von 20. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen markiert, damit deine KI-App dich erst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion gilt ein Tageslimit von 20. Für Routinen braucht es eine Verbindung, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du **Rückgängig** für eine als erledigt markierte Aufgabe verwendest, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. **Rückgängig** öffnet auch ein Versprechen wieder. Bei **Nicht nötig** ist **Rückgängig** wie in der App 5 Minuten lang verfügbar.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen markiert. Deine Machine behandelt es als Angabe der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen, jeweils mit **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Limits, und jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt.

**Ausführen** startet die Aufgabe so wie die Schaltfläche in The Machine. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange er noch läuft.

Nach dem Drücken zeigt die Karte, was passiert ist, mit **Rückgängig** direkt daneben. Deine eigenen Aktionen auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird eine fertige E-Mail mit **Senden** auf der Karte angezeigt. Sie wird erst gesendet, wenn du darauf drückst. Danach hast du ein paar Sekunden Zeit, um **Rückgängig** zu drücken. Die KI selbst kann nichts senden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Diese Funktion wird gerade getestet: Mit `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schaltest du sie ein.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder anhand genauer Wörter suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat klärt. Ein Fakt wird sofort gespeichert und unter **Aktivität** mit **Rückgängig** angezeigt. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb wartet sie unter **Lernen**, bis du **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur einen davon.

## Eine Verbindung einrichten

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide lassen sich mit **Kopieren** kopieren.

Wenn deine Machine auf deinem eigenen Computer läuft, drück zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code steht, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch verbunden, ein Neustart ist nicht nötig. Beide Methoden erfordern diesen Schritt. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Verbindungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Verbindung mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Verbindung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Überblick bisher gelesen hat und wann deine ersten Aufgaben ungefähr bereitstehen. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und sagt dir, wo du sie unter **Verbindungen** verbinden kannst. Sie erwähnt das höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard zurückgestellt hast, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne „Customize“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise erst zulassen.

Die offizielle App stellt eine Verbindung zu einer gehosteten Machine her und auch zu einer Machine auf deinem eigenen Computer, sobald sie ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, füg stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne den Server The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei Verwendung der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Verbinde dich nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähle aus, was die KI sehen darf. Lege dann die Dauer fest: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen zurückzuweisen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Ein Fakt, den du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Das erste Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die auf deiner Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Deshalb werden sie fortgesetzt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif kündigst, den dieses Modell nutzt, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was darin steht.

Bei Verwendung deiner privaten Adresse sind alle Daten bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI als Nachrichtenquelle einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Kolleginnen und Kollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, samt der Seiten, Überschriften, Zellen oder Folien, aus denen sie stammen. Sie findet auch frühere KI-Ergebnisse, die entsprechend gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist deaktiviert, bis du die Einstellung auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Die KI kann nur lesen. Sie sendet, löscht oder markiert niemals etwas.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn die Suche andere Wörter verwendet. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Schlüsselwörtern.

Die KI liest nur Nachrichten in ihrem Bereich. Manche Nachrichten werden niemals weitergegeben: einmalige Bestätigungscodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, rechtliche Angelegenheiten, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den betroffenen Threads angezeigt, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, wartet nicht auf deine Bestätigung: Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT von selbst starten, wenn etwas passiert: wenn eine neue Aufgabe erstellt wird, ein Briefing für eine Besprechung am nächsten Tag ansteht oder ein Versprechen am nächsten Tag fällig ist. Jeder Termin ist deaktiviert, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte. Frühere Informationen erhält sie niemals.

Sie kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird der Vorgang sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede verbundene KI einmal mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung zu sehen. **Nachrichten** kannst du dort direkt ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden außerdem alle Anmeldungen beendet. Die KI muss sich erneut anmelden, nachdem du den Zugriff wieder aktiviert hast. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder aktivierst.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden die Antworten nicht weitergegeben. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** entfernst du sie samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**: wann der Aufruf stattfand, welche Verbindung verwendet wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und welche Zugriffsrechte galten. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die frühere. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, außer die frühere Freigabe war deaktiviert, abgelaufen oder erlaubte weniger Zugriff. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Zugriffsrechte und die Dauer (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht daher nicht aus, um etwas zu öffnen.
