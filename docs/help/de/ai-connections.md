---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0167c1e2be5d1b71
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps mit MCP-Unterstützung für Prompts können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wurde, einschließlich verwandter Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt **Nur du** verknüpft ist.

Sie sehen jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person, und die KI sieht die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten abgeleitet hat, zum Beispiel, wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **„Als erledigt markieren“** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird sie als erledigt angezeigt, genau wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein Versand geplant ist. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe geschieht.

Dasselbe gilt, wenn du **„Zurückstellen“**, **„Nicht nötig“**, **„Umbenennen“** oder **„Verschieben“** zwischen Work und Personal anforderst, zum Beispiel: „Stell die Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 von jeder Aktion möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Fälligkeitsdatum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 von jeder Aktion möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **„Aktivität“** mit **„Rückgängig“** angezeigt. Wenn du das Rückgängigmachen bei einer als erledigt markierten Aufgabe verwendest, wird sie wieder geöffnet, genau wie mit **„Rückgängig“** in der App. Beim Zurückstellen wird sie wiederhergestellt, beim Umbenennen der alte Titel und beim Verschieben der vorherige Bereich. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. „Nicht nötig“ lässt sich wie in der App fünf Minuten lang rückgängig machen.

Wie in der App kannst du nicht rückgängig machen, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Gespeicherte Angaben werden mit **KI** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als deren Aussage, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals eine Nachricht und erledigt niemals eine Aufgabe für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **„Ausführen“**, **„Als erledigt markieren“**, **„Zurückstellen“** und **„Nicht nötig“** sowie **„In The Machine öffnen“**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Anfrage an die KI: Es gelten dieselben Grenzen, und jede Änderung wird unter **„Aktivität“** mit **„Rückgängig“** angezeigt.

In der Kurzliste steht **„Für dich“** ganz oben. Wenn Platz ist, werden auch Aufgaben aus **„Wartet auf andere“** angezeigt. Drück auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zahlen zeigen, wie viele Aufgaben es gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **„Alle“**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **„Später“**, **„Erledigt“** oder weitere Aufgaben, wenn sie nicht im Ergebnis enthalten sind.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch beschreiben, was geändert werden soll. The Machine formuliert nur den Text des Entwurfs neu und zeigt dir die neue Version. Empfänger und Anhänge bleiben gleich. Senden musst du weiterhin selbst. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach einem Klick zeigt die Karte, was passiert ist, und **Rückgängig** ist direkt verfügbar. Deine eigenen Klicks auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird ein bereiter E-Mail-Entwurf mit **„Senden“** auf der Karte angezeigt. Er wird erst gesendet, wenn du darauf drückst. Danach hast du einige Sekunden Zeit, um auf **„Rückgängig“** zu drücken. Die KI selbst kann nichts senden. In Claude öffnet **„Prüfen und senden“** den Entwurf in The Machine.

## Was die KI von dir lernt

Zu Beginn eines Chats erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **„Lernen“** nach passenden Regeln und Fakten suchen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **„Nachrichten“** aktiviert ist, kann sie auch nachsehen, was du einer Person kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach dem genauen Wortlaut suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **„Lesen und Bearbeiten“** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und unter **„Aktivität“** mit **„Rückgängig“** angezeigt. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **„Lernen“**, bis du auf **„Freigeben“** oder **„Verwerfen“** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch auszufüllenden Angaben, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse wird zur Überarbeitung an die KI zurückgegeben. Fragt eine KI zweimal hintereinander nach derselben Aufgabe oder demselben Entwurf, erhältst du ihn nur einmal.

## Eine Verbindung herstellen

Öffne **„Einstellungen“** und **„Apps“**. Unter **„Die Apps von The Machine“** findest du **„In ChatGPT hinzufügen“** und **„In Claude hinzufügen“**. Unter **„Oder per Adresse hinzufügen“** stehen die offizielle App-Adresse für alle Machines, `https://mcp.themachine.computer/mcp`, und **„Deine Adresse“**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **„Kopieren“**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **„Adresse holen“** auf **„Einrichten“**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code steht, bestätige ihn und gib einen Namen ein. Deine Machine wird automatisch verbunden, ohne Neustart. Beides ist erforderlich. Dasselbe erreichst du im Terminal mit `assistant pair`.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin auch mit Konten, die Version 1 verwenden.

Deine Machine richtet dann automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchsehen bisher gelesen wurden und wann deine ersten Aufgaben ungefähr bereitstehen. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und kann dir sagen, wo du die Verbindung unter **„Verbindungen“** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard zurückstellst, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst. Oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link, um eine Quelle hinzuzufügen. Sie kann auch eine Routine oder eine Änderung an einer Einstellung vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Der Skill von The Machine erklärt Claude, wann deine Machine zum Einsatz kommen soll: zuerst das Briefing, dann deine Regeln und dein Schreibstil, bevor die KI etwas entwirft. Drück neben **„Claude-Skill“** auf **„Herunterladen“**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden willst, öffne „Customize“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Öffne am Computer **„Claude Code, Codex, VS Code“**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst erlauben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen einen benutzerdefinierten MCP-Server in ChatGPT hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Abo oder dein Workspace muss benutzerdefinierte MCP-Server erlauben.

Bei der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wähl diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Bist du neu? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei einer privaten Adresse wird die KI direkt mit deiner Machine verbunden.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **„Diese Machine trennen“** unten unter **„Einstellungen“** und **„Konto“** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du eine KI auf einer Machine auf deinem eigenen Computer bestätigst, wird eine Seite auf deinem Dashboard geöffnet. Der Browser muss deshalb mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung in einem beliebigen Browser durchzuführen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage stammt. Verbinde dich nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle den Zugriff **„Lesen“** oder **„Lesen und Bearbeiten“**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähl aus, was die KI sehen darf. Andernfalls kann sie beides sehen. Wähl dann aus, wie lange der Zugriff gelten soll: **„1 Tag“**, **„7 Tage“**, **„30 Tage“** oder **„1 Jahr“** (Standardeinstellung). Drück auf **„Verbinden“** oder auf **„Abbrechen“**, um die Anfrage ohne Änderungen abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Stell wie oben beschrieben eine Verbindung her. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Gültigkeitsdauer erneut fest. Eine neue KI übernimmt diese Einstellungen nicht von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und das Modell, auf dem deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **„Einstellungen“** und **„Modell“** weiter, auch wenn du eine KI unter **„Einstellungen“** und **„Apps“** entfernst. Wenn du das Abo für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse ist alles bis zu deiner Machine verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Zugriff erhält nur eine KI, die du auf der zugehörigen Seite bestätigt hast, und nur mit dem von dir gewählten Zugriff. Unter **„Einstellungen“** und **„Apps“** wird bei einer KI, die über die offizielle App verbunden ist, **„Offizielle App“** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus dem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Team-Graph-Datensätze deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- beziehungsweise Office-Datei im E-Mail-Anhang erhält sie die Abschnitte, die ihre Frage beantworten, zusammen mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Außerdem findet sie frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann sie auch lesen, wenn „Nachrichten“ deaktiviert ist. „Nachrichten“ ist standardmäßig deaktiviert. Du kannst die Einstellung auf der Verbindungsseite oder später unter **„Einstellungen“** und **Apps** aktivieren. Die KI kann nur lesen. Sie sendet, löscht oder markiert niemals etwas.

Die KI kann Nachrichten anhand ihrer Bedeutung finden, selbst wenn die Suche andere Wörter verwendet. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Zu den Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, die The Machine geschrieben hat sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notiz. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu einer Besprechung, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem jeweiligen Bereich. Bestimmte Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads zu einem Board oder Projekt mit der Einstellung **Nur du**, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht verfügbar.

Jeder Lesevorgang wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads aufgeführt, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph durch eine KI mit **„Lesen und Bearbeiten“** auf deine Bestätigung. Drück bei der Änderung unter **„Aktivität“** auf **„Übernehmen“** oder **„Verwerfen“**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung. Dabei wird nichts in deinem Graph geändert und mit **„Rückgängig“** kannst du die Aktion zurücknehmen.

## Termine

Mit **„Termine“** kann eine KI wie ChatGPT von selbst starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für eine Besprechung am nächsten Tag oder ein morgen fälliges Versprechen. Jeder Termin ist deaktiviert, bis du ihn unter **„Ändern“** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht bereits lesen könnte, und niemals etwas aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **„Aktivität“** mit **„Rückgängig“** angezeigt. Wenn du einen Termin oder die KI deaktivierst, wird der Vorgang sofort gestoppt.

## In den Einstellungen

Öffne **„Einstellungen“** und **„Apps“**, um alle verbundenen KIs jeweils mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung zu sehen. **„Nachrichten“** kannst du dort direkt ein- und ausschalten. Drück auf **„Ändern“**, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Mit dem Zugriff **„Aus“** werden auch alle Anmeldungen beendet. Wenn du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche nach Ergebnissen anhand der Bedeutung noch läuft oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden keine Antworten mehr geteilt, die deine Daten enthalten. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht mit den neuen Einstellungen abgleichen lassen, auf deiner Machine.

Unter **„Aktivität“** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **„Jetzt ausschalten“** pausierst du die Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **„Entfernen“** löschst du die Verbindung samt Verlauf.

Unter **„Aktivität“** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile zu jedem Aufruf bleibt dauerhaft bestehen, auch nach dem **„Entfernen“**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und gewährter Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die frühere. Wo diese KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, es sei denn, die vorherige Freigabe war deaktiviert, abgelaufen oder hatte weniger Zugriff. In diesen Fällen wird die Anmeldung beendet. Eine von dir verwendete KI bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Gib unter **„Schlüssel hinzufügen“** einen Namen ein, wähl den Zugriff und die Gültigkeitsdauer (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drück auf **„Schlüssel erstellen“**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie dieser Daten reicht also nicht aus, um etwas zu öffnen.
