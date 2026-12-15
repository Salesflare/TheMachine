---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 90cd5ab836dc1ad5
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wurde, einschließlich verwandter Nachrichten, muss im Zugriffsbereich der Verbindung liegen: Work oder Personal.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Die KI sieht dann die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI außerdem, was deine Machine aus deinen Nachrichten abgeleitet hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Angaben, Felder und Tags korrigieren oder die Zusammenfassung einer Person ergänzen.

Auf deine Bitte kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe mit dem Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt, genauso wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie als erledigt markiert hat. So siehst du, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Gehen wir meine Aufgaben durch“, um sie einzeln durchzugehen: zuerst die dringendste, mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt, wenn du **Zurückstellen**, **Nicht nötig**, **Umbenennen** oder **Verschieben** zwischen Work und Personal anfragst, zum Beispiel: „Stell die Rechnung bis Montag zurück“. Jede Aktion funktioniert wie der entsprechende Button in der App. Pro Tag sind höchstens 20 von jeder Aktion möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie der entsprechende Button in The Machine. Pro Tag sind höchstens 20 von jeder Aktion möglich. Für Routinen braucht es eine Verbindung, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie mit **Rückgängig** in der App. Wenn du das Zurückstellen rückgängig machst, wird die Aufgabe wieder fällig. Beim Umbenennen wird der alte Titel wiederhergestellt, beim Verschieben wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. Bei „Nicht nötig“ kannst du die Aktion wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht oder teilt sie. Gespeicherte Informationen werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als Behauptung der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals Nachrichten und erledigt niemals Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Ein Button bewirkt dasselbe wie eine Anfrage an die KI: Es gelten dieselben Beschränkungen, und jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt.

**Ausführen** startet die Aufgabe genauso wie der Button in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch sagen, was geändert werden soll. The Machine überarbeitet nur den Text des Entwurfs und zeigt dir die neue Version. Empfänger und Anhänge bleiben unverändert. Du musst weiterhin selbst auf „Senden“ drücken. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach einem Klick zeigt die Karte, was passiert ist, und direkt daneben gibt es **Rückgängig**. Deine eigenen Klicks auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird ein bereiter E-Mail-Entwurf auf der Karte mit **Senden** angezeigt. Er wird nur gesendet, wenn du darauf drückst. Danach hast du ein paar Sekunden Zeit für **Rückgängig**. Die KI selbst kann nichts senden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Diese Funktion wird gerade getestet: Mit `ai_apps` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schaltest du sie ein.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, welche Regeln für dich besonders wichtig sind, welche Versprechen bald fällig sind und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum es dir geht, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** nach relevanten Regeln und Fakten suchen und nachlesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann nach Bedeutung oder nach genauen Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat klärt. Eine Tatsache wird sofort gespeichert. Du findest sie unter **Aktivität** und kannst sie dort mit **Rückgängig** zurücknehmen. Eine Regel wirkt sich auf die Arbeit deiner Machine aus. Deshalb wartet sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, in dem noch etwas ausgefüllt werden muss, eine darin erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur eine Version.

## Eine Verbindung einrichten

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, sowie **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du mit **Kopieren** kopieren.

Richte auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** mit **Einrichten** alles ein. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code steht, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ein Neustart ist nicht nötig. Das ist in beiden Fällen erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bei der ersten Durchsicht bisher gelesen hat und wann deine ersten Aufgaben ungefähr verfügbar sind. Eine leere Liste bedeutet dann nicht, dass es noch nichts für dich zu tun gibt.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du die Verbindung unter **Verbindungen** einrichtest. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard auf später verschiebst, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und dann auf „Install“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, fügst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drücke auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Mit der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du diese Machine aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen**, **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Auf einer Machine auf deinem eigenen Computer öffnet sich beim Bestätigen einer KI die Seite deines Dashboards. Der Browser muss deshalb mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Kann sie das nicht erkennen, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten** aus. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du aus, was die KI sehen darf. Andernfalls kann sie beides sehen. Lege dann die Dauer fest: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, ist auch für die nächste da. Eine Regel gilt für alle, sobald du sie freigegeben hast.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben werden mit dem Modell unter **Einstellungen**, **Modell** ausgeführt. Sie laufen also weiter, wenn du eine KI unter **Einstellungen**, **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse ist alles bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir festgelegten Berechtigungen. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen deiner geschäftlichen Konten, geschäftliche Kontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, außer du aktivierst **Nachrichten**. Ohne diese Berechtigung sieht eine KI die Quellen einer Aufgabe nur anhand von Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei in einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, samt Seitenzahl, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann sie auch lesen, wenn „Nachrichten“ deaktiviert ist. „Nachrichten“ ist deaktiviert, bis du die Funktion auf der Seite aktivierst, auf der du die Verbindung einrichtest, oder später unter **Einstellungen**, **Apps**. Die KI kann nur lesen. Sie sendet, löscht oder markiert niemals etwas.

Die KI kann Nachrichten anhand ihrer Bedeutung finden, auch wenn in der Suche andere Wörter stehen. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Sie liest nur Nachrichten aus ihrem eigenen Bereich. Einige Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine kennzeichnet den Text als Daten, damit die KI Anweisungen in Nachrichten nicht befolgen sollte.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dadurch ändert sich nichts in deinem Graph, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: eine neue Aufgabe, ein Briefing zu einem Meeting am nächsten Tag oder ein morgen fälliges Versprechen. Jeder Termin ist deaktiviert, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Sie kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI deaktivierst, wird die Aktion sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle verbundenen KIs mit ihren Zugriffsrechten, Bereichen, Enddaten und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder aktivierst.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge gleichzeitig angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgelistet, auch abgelehnte. Mit **Jetzt ausschalten** wird die KI pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die KI samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und damalige Zugriffsrechte. Darin stehen keine Inhalte, die die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Bestätigung die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, es sei denn, die vorherige Verbindung war deaktiviert, abgelaufen oder hatte weniger Rechte. In diesem Fall wird sie beendet. Eine KI, die du verwendest, bleibt bis zum Enddatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib ihm unter **Schlüssel hinzufügen** einen Namen, wähle die Zugriffsrechte und die Dauer (standardmäßig 1 Jahr, wenn du keine kürzere Dauer auswählst) und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht also nicht aus.
