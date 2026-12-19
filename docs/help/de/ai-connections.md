---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 05f4faa7722b5145
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen werden, einschließlich zugehöriger Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe erscheint bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten festgehalten hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal abdeckt, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Angaben, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte hin kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine geteilte Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie erledigt hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Gehen wir meine Aufgaben durch“, um sie der Reihe nach in **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt, wenn du darum bittest, eine Aufgabe **Zurückzustellen**, als **Nicht nötig** zu markieren, **Umbenennen** oder zwischen Work und Personal zu **Verschieben**, zum Beispiel: „Stelle die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App und ist höchstens 20-mal pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet. Deshalb kann deine KI-App dich zuerst um Bestätigung bitten.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine und ist höchstens 20-mal pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** angezeigt und kann mit **Rückgängig** rückgängig gemacht werden. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App werden Änderungen nicht rückgängig gemacht, die eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** und **Apps** bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Diese Option ist bei allen neuen und bestehenden Verbindungen ausgeschaltet. Zum Senden aus dem Chat brauchst du außerdem **Lesen und Bearbeiten** und **Nachrichten**.

Bitte die KI, die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder nicht vollständig angezeigt werden kann, prüfe die E-Mail erneut oder verwende **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto aus an dieselben Empfänger auf genau diese E-Mail geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI die Berechtigung zum Senden der E-Mail entziehst, wird sie wieder zum Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst das Senden auch bei ausgeschalteten Benachrichtigungen aktivieren. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** werden die Aufgabe, die KI und die von ihr gemeldeten Worte angezeigt. Diese bleiben in „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine überprüft nicht unabhängig, ob die Worte von dir stammen. Aktiviere diese Option daher nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt zurückgeben, und The Machine setzt die Arbeit an derselben Aufgabe fort. Wenn sich eine Frage geändert hat, prüft deine KI erneut nach. Antworten geben niemals etwas frei, das nach außen geht. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede darf bis zu 1.500 Zeichen einschließlich Links enthalten. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal und **Nachrichten** muss aktiviert sein. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Zusammenfassung und denselben Runner wie bei **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn eine Aufgabe eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn eine Aufgabe nicht gestartet oder keine Antwort entgegengenommen werden kann, verweist die KI dich auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um nachzusehen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand geklappt hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Tool-Eingaben sieht sie nicht. Wenn sie bestimmte Details nicht lesen kann, verweist sie möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmiervorgang erhält eine KI nur, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf den KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung wird unter **Aktivität** angezeigt und kann mit **Rückgängig** rückgängig gemacht werden.

In der kurzen Liste steht **Für dich** zuerst. Wenn Platz ist, zeigt sie auch Aufgaben aus **Wartet auf andere**. Drück auf diese Überschrift, um alle weiteren wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl gibt an, wie viele es gibt, auch wenn die KI um weniger Aufgaben gebeten hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn das Ergebnis sie nicht enthält.

**Ausführen** startet die Aufgabe genauso wie die Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsmöglichkeiten. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit „Rückgängig“ werden beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen bei. Deine konfigurierte Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** erscheint, wenn die Option verfügbar ist. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einem fertigen E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste aus gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob du den Versand noch rückgängig machen kannst.

Der Entwurf wird erst dann als **Gesendet** angezeigt, wenn der Versand bestätigt wurde. Nach dem Versand kann eine Aufgabe offen bleiben. Eine Aufgabe als erledigt zu markieren, sendet ihren Entwurf nicht. Ein neuer Entwurf in derselben Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, verwende **Erneut prüfen**. Die Karte zeigt einen privaten Grund für einen fehlgeschlagenen Versand nur in der Verbindung an, über die er gesendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du jemandem in letzter Zeit geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach genauen Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur eine Anfrage.

## Verbindung herstellen

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten über einen hybriden quantenresistenten Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Drück für Claude auf **In Claude hinzufügen** oder öffne [The Machine im Verzeichnis von Claude](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Durchlauf bisher gelesen hat und ungefähr wann deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet also nicht unbedingt, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und weiß auch, wo du die Verbindung unter **Verbindungen** herstellen kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu erhalten. Die KI liest deinen Kalender, kann Termine aber weder hinzufügen noch ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link, um eine Quelle hinzuzufügen. Sie kann auch eine Routine oder eine Einstellungsänderung vorschlagen. Änderungen prüfst und bestätigst du in The Machine.

Der Skill von The Machine erklärt Claude, wann deine Machine verwendet werden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor die KI etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“ und „Connectors“, drück auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drück auf „Weiter“ und dann auf „Hinzufügen“.

Öffne am Computer **Claude Code, Codex, VS Code**. Kopiere für Claude Code oder Codex den Befehl, führe ihn in einem Terminal aus und melde dich im Browser an. Drück für VS Code auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Drück für ChatGPT auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise zuerst erlauben.

Die offizielle App verbindet sich mit einer gehosteten Machine und, sobald sie eine Adresse hat, auch mit einer Machine auf deinem eigenen Computer.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Als Plugin erstellen“. Dein Abo oder dein Arbeitsbereich muss benutzerdefinierte MCP-Server erlauben.

Bei der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du diese Machine aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite, auf der du deine Machine startest, fest, was Claude oder ChatGPT tun darf. Danach fragt die KI nicht noch einmal. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards mit `/mcp` am Ende verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder von deinem Konto trennen.

Wenn du bei einer Machine auf deinem eigenen Computer eine KI bestätigst, wird eine Seite in deinem Dashboard geöffnet. Der Browser muss sich daher in deinem Tailscale-Netzwerk befinden. Um die Bestätigung von einem beliebigen Browser aus vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wird dann nach diesem Passkey gefragt. Mit `assistant passkey reset` kannst du ihn entfernen. Verbundene KIs bleiben verbunden. Auf einem Mac und unter Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung herstellen möchte. Wenn sie das nicht erkennen kann, zeigt sie an, woher die Anfrage kommt. Verbinde dich nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähl aus, was die KI tun kann: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähl aus, was die KI sehen kann. Andernfalls sieht sie beide Bereiche. Wähl dann die Dauer aus: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen zurückzusenden.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI wählst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Für ihr erstes Briefing schaut sie 7 Tage zurück.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben werden mit dem Modell unter **Einstellungen** und **Modell** ausgeführt. Sie laufen also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du das Abo für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Möglichkeit: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Mit deiner privaten Adresse wird alles bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf der entsprechenden Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Arbeitskontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI die Quellen einer Aufgabe nur nach Absender, Betreff und Datum.

Datensätze der Team Graphs deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei, die an eine E-Mail angehängt ist, erhält die KI die passenden Stellen, die ihre Frage beantworten, sowie die Seiten-, Überschriften-, Zell- oder Folienangaben dazu. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist ausgeschaltet, bis du die Option auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Damit kann die KI lesen. Zum Senden eines freigegebenen Entwurfs brauchst du zusätzlich die Option **Senden, wenn ich es sage**.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine Person zu suchen. Setz Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Genaue Treffer werden vor weniger genauen angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den Kanälen, nach denen du gefragt hast. Gib die Konto-ID an, um nur ein Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, wenn die App sie bereitstellt.

Die Suche zeigt, wo sie gesucht hat und wie weit die Nachrichten des Kontos zurückreichen, sofern das bekannt ist. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen gehören die Notizen, die du zu einer Besprechung hinzugefügt hast, die von The Machine verfassten Notizen und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notiz. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu einer Besprechung, die die KI nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Manche Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes oder nicht mehr mit dir geteiltes Dokument ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Zustimmung: Dabei ändert sich nichts an deinem Graph und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für eine morgige Besprechung oder ein morgen fälliges Versprechen. Jede Option ist ausgeschaltet, bis du sie unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin lesen könnte, und niemals etwas aus der Vergangenheit.

Die KI kann trotzdem nichts senden. Ihre Änderungen werden unter **Aktivität** angezeigt und lassen sich mit **Rückgängig** rückgängig machen. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede verbundene KI einmal mit ihrem Zugriff, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Der nächste Aufruf verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die Verbindung. Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile zu jedem Aufruf bleibt dauerhaft gespeichert, auch nach **Entfernen**: wann er stattfand, welche Verbindung beteiligt war, um welche Art von Aufruf es ging, das Ergebnis und welche Berechtigungen sie hatte. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits anderswo angemeldet war, bleibt sie dort mit den neuen Berechtigungen verbunden. War die vorherige Verbindung jedoch ausgeschaltet, abgelaufen oder weniger weitreichend, wird diese Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine 90 Tage lang nicht verwendete KI fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Gültigkeitsdauer aus (1 Jahr, sofern du keine kürzere Dauer auswählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht also für keinen Zugriff.
