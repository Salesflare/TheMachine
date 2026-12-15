---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9c92f2cdab739aad
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen werden, einschließlich dazugehöriger Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt für **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten herausgeschrieben hat, zum Beispiel, wie ein Versprechen eingelöst wurde. Eine Verbindung nur für Work oder Personal sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch eine geteilte Aufgabenseite und deine Fleet zeigen die Aufgabe als erledigt an, genau wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln durchzugehen: zuerst die dringendste, mit ihrem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt, wenn du **Zurückstellen**, **Nicht nötig**, **Umbenennen** oder **Verschieben** zwischen Work und Personal anforderst, zum Beispiel: „Stell die Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App und ist pro Tag auf 20 begrenzt. Änderungen mit **Nicht nötig**, **Umbenennen** und **Verschieben** werden gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine und ist pro Tag auf 20 begrenzt. Routinen erfordern eine Verbindung, die Work und Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Rückgängigmachen bei einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, genau wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer umbenannten der alte Titel wiederhergestellt und bei einer verschobenen die Verschiebung rückgängig gemacht. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Bei **Nicht nötig** ist **Rückgängig** wie in der App 5 Minuten lang verfügbar.

Wie in der App wird dadurch nicht rückgängig gemacht, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI versendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen, mit **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** auf jeder Karte sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Aufforderung an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts versendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine schreibt nur den Text des Entwurfs um und zeigt dir die neue Fassung. Empfänger und Anhänge bleiben unverändert. Du musst weiterhin selbst auf „Senden“ drücken. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach dem Drücken zeigt die Karte, was passiert ist, und **Rückgängig** ist direkt verfügbar. Was du selbst auf der Karte drückst, zählt nicht für das tägliche Limit der KI.

In ChatGPT wird ein bereiter E-Mail-Entwurf mit **Senden** auf der Karte angezeigt. Er wird erst versendet, wenn du darauf drückst. Danach hast du ein paar Sekunden Zeit für **Rückgängig**. Die KI selbst kann nichts versenden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Diese Funktion wird gerade getestet: Mit `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du sie aktivieren.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, wonach du gefragt hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** relevante Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder mit exakten Suchbegriffen finden, auch kurze Begriffe und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat einigt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du **Freigeben** oder **Verwerfen** auswählst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ausgefüllt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, bei dem nur deine eigene Adresse als Empfänger eingetragen ist, geht zuerst zur KI zurück, damit sie ihn korrigiert. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, bekommst du nur eines davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Verbindungsmethoden erfordern diesen Schritt. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsberechtigung mit einem hybriden quantenresistenten Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin auch mit Konten, die Version 1 verwenden.

Danach richtet deine Machine ihre sichere Adresse selbst ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bisher beim ersten Durchsehen gelesen hat und ungefähr wann deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und zeigt dir, wo du die Verbindung unter **Verbindungen** herstellen kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard zurückstellst, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor etwas entworfen wird. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne „Anpassen“ und „Connectors“, drück auf + und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drück auf „Weiter“ und dann auf „Hinzufügen“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Plugin installieren“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf + und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Als Plugin erstellen“. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server unterstützen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl die richtige aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), wie Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. **Diese Machine trennen** findest du unten unter **Einstellungen** und **Konto**. Damit kannst du eine Machine auf deinem eigenen Computer wieder von deinem Konto trennen.

Deine Machine zeigt dir, welche KI eine Anfrage stellt. Wenn sie das nicht erkennen kann, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähl aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähl aus, was sie sehen darf. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die KI ohne Zugriff abzuweisen.

## Eine KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Du kannst mehrere KIs gleichzeitig verwenden oder zu einer anderen wechseln: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer neu fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Zusammenfassung umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Aufgaben im Hintergrund laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie laufen also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Aufgaben im Hintergrund pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfachste Möglichkeit: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals ihren Inhalt.

Bei deiner privaten Adresse sind alle Daten durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

So oder so entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus dem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht die KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Team-Graph-Datensätze deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack, WhatsApp und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei, die an eine E-Mail angehängt ist, erhält die KI die Abschnitte, die ihre Frage beantworten, mit der jeweiligen Seite, Überschrift, den Zellen oder der Folie. Sie findet außerdem frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist standardmäßig ausgeschaltet. Du kannst die Funktion auf der Seite aktivieren, auf der du die KI verbindest, oder später unter **Einstellungen** und **Apps**. Sie ermöglicht nur das Lesen: Die KI versendet, löscht oder markiert niemals etwas.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem Board oder Projekt für **Nur du** verknüpft sind, Threads, die The Machine als vertraulich eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang wird unter **Aktivität** angezeigt, mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit deren Inhalt. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt markieren, zurückstellen, umbenennen oder als nicht nötig markieren erfordert keine Zustimmung: Dadurch wird dein Graph nicht geändert, und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für ein morgiges Meeting oder ein morgen fälliges Versprechen. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von früher.

Die KI kann weiterhin nichts versenden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird der Vorgang sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle verbundenen KIs zu sehen. Jede erscheint einmal mit ihren Berechtigungen, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Nutzung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um die Berechtigungen, den Bereich oder die Dauer anzupassen. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wenn du den Zugriff auf **Aus** setzt, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert wieder, sobald du den Zugriff erneut aktivierst.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge gleichzeitig angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die nicht anhand der neuen Einstellungen geprüft werden können, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird die KI pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** wird die KI samt Verlauf gelöscht.

Unter **Aktivität** bleiben die Details jeder Anfrage 90 Tage lang erhalten. Eine knappe Zeile pro Anfrage bleibt dauerhaft bestehen, auch nach **Entfernen**: wann sie erfolgte, um welche Verbindung es ging, welche Art von Anfrage gestellt wurde, das Ergebnis und welche Berechtigungen galten. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Berechtigungen. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib ihm unter **Schlüssel hinzufügen** einen Namen, leg die Berechtigungen und die Dauer fest (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drück auf **Schlüssel erstellen**. Kopier den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck für jede Anmeldung. Eine Kopie ihrer Daten lässt sich daher nicht öffnen.
