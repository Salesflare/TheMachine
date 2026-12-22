---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit Lesen und Bearbeiten können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a347fee16fbe064a
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung gelesen hat, einschließlich verwandter Nachrichten, muss in den Work- oder Personal-Zugriff der Verbindung fallen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe erscheint bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten geschrieben hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Angaben, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann die KI eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe dann ebenfalls als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. Die Aufgabe zeigt, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie in der Reihenfolge von **Für dich** einzeln durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt auf deine Bitte für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Von jeder Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich erst um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Von jeder Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Wenn du eine Zurückstellung rückgängig machst, wird die Aufgabe wiederhergestellt. Bei einer Umbenennung wird der alte Titel wieder eingesetzt, bei einer Verschiebung wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. Bei „Nicht nötig“ ist **Rückgängig** wie in der App 5 Minuten lang verfügbar.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** die **Apps**, dann **Ändern** für die verbundene KI und aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist die Option ausgeschaltet. Zum Senden aus dem Chat müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die gesamte E-Mail anzuzeigen oder vorzulesen, einschließlich Von, An, Betreff, Nachricht, Signatur und etwaiger zitierter Antworten. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder nicht vollständig angezeigt werden kann, prüfe die E-Mail noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine dieselbe E-Mail bereits vom selben Konto an dieselben Empfänger beantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI die Berechtigung zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, sofern der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden vormerken.

Mit **Ergebnisse und Fragen** unter „Benachrichtigungen“ legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und den Wortlaut, den sie gemeldet hat. Dieser Wortlaut bleibt in „Aktivität“ und in der vollständigen Sicherung gespeichert. The Machine prüft nicht unabhängig, ob der Wortlaut tatsächlich von dir stammt. Aktiviere diese Option daher nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn für eine Aufgabe eine Antwort nötig ist, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt übermitteln, und The Machine macht bei derselben Aufgabe weiter. Wenn sich eine Frage geändert hat, prüft deine KI sie erneut. Mit Antworten wird niemals etwas freigegeben, das versendet wird. Eine private Notiz startet die Arbeit nicht erneut.

## Kontext hinzufügen oder Arbeit übergeben

Sag „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu“. Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede darf einschließlich Links bis zu 1.500 Zeichen lang sein. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei zusammen mit der Notiz zu speichern. Wenn die KI die Datei nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB aus. Jeder Upload wird als eine Notiz gezählt.

Tippe auf das Bild, um eine Vorschau zu öffnen, oder auf den Dateinamen, um die Datei herunterzuladen. Mit **Datei entfernen** bleibt der Notiztext erhalten. The Machine kann die Datei lesen, wenn sie bei dieser Aufgabe hilft. Private Dateien werden nie mit ausgehenden E-Mails versendet.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal und **Nachrichten** muss aktiviert sein. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Job eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn ein Job nicht starten oder keine Antwort entgegennehmen kann, verweist dich die KI auf die Aufgabe oder auf „Einstellungen“.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierjob läuft, wie die letzte Vorbereitung lief oder ob ein Schritt oder Versand geklappt hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle oder Tool-Eingaben sieht sie nicht. Wenn sie bestimmte Details nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmierlauf erhält eine KI nur, wenn sie das gesamte Quellenmaterial der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben als eigene Karten von The Machine im Chat anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen**, **Nicht nötig** und **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der kurzen Liste wird zuerst **Für dich** angezeigt. Wenn Platz ist, erscheinen auch Aufgaben unter **Wartet auf andere**. Tippe auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl zeigt, wie viele es gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, falls sie nicht im Ergebnis enthalten waren.

**Ausführen** startet die Aufgabe genauso wie die Schaltfläche in The Machine. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange die Aufgabe noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** (unter „Mehr“) kurze Änderungsoptionen. Oder schreib im Chat, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit **Rückgängig** wird beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Deine eingerichtete Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Hast du nur eine einzelne Aufgabe geöffnet, bleibt sie offen und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, wenn die Funktion verfügbar ist. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einem fertigen E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf zeigt erst dann **Gesendet** an, wenn der Versand bestätigt wurde. Eine Aufgabe kann nach dem Versand offen bleiben. Wenn du eine Aufgabe als erledigt markierst, wird ihr Entwurf nicht gesendet. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, verwende **Erneut prüfen**. Die Karte zeigt einen privaten Fehlergrund nur bei der Verbindung an, über die gesendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** nach relevanten Regeln und Fakten suchen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem in letzter Zeit geschrieben hast, damit ein Entwurf an die Person nach dir klingt.

Die KI kann nach Regeln und Fakten anhand ihrer Bedeutung oder genauer Formulierungen suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat geeinigt habt. Eine Tatsache wird sofort gespeichert. Unter **Aktivität** kannst du sie mit **Rückgängig** entfernen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie verändert niemals deinen Schreibstil.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch auszufüllenden Angaben, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse als Empfänger wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, bekommst du nur einen.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** und **Nutze The Machine in deiner KI.** findest du **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, sowie **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsberechtigung mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse selbstständig ein. Das dauert ein paar Minuten.

Um The Machine mit Claude zu verbinden, drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), drück auf „Add“ und verbinde The Machine anschließend unter „Connectors“. Bei Team und Enterprise fügt ein Inhaber sie unter „Organization settings“ hinzu.

Um The Machine mit Le Chat zu verbinden, drück auf **In Le Chat hinzufügen**. Dadurch wird die Adresse der offiziellen App kopiert und „Connectors“ in Le Chat geöffnet. Drück auf „New connector“ und dann auf „Add custom connector“, füge die Adresse unter „Server“ ein, nenne die Verbindung The Machine und drück auf „Add connector“. Danach fordert Le Chat dich auf, dich anzumelden.

Mit **In Claude hinzufügen** werden auch die Skills von The Machine hinzugefügt. Sie teilen Claude mit, wann deine Machine verwendet werden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Stil, bevor etwas entworfen wird.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten die erste Durchsicht bisher gelesen hat und wann ungefähr deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und sagt dir, wo du die Verbindung unter **Verbindungen** herstellen kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard aufgeschoben hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir meine Zusammenfassung vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu erhalten. Sie liest deinen Kalender, kann Termine aber nicht hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Einstellungsänderung vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und dann „Connectors“, drück auf „+ Add“ und anschließend auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein und drück auf „Continue“ und dann auf „Add“. Einem benutzerdefinierten Connector fehlen die Skills. Drück unter **Oder per Adresse hinzufügen** auf **Skill herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Öffne am Computer **Claude Code, Codex, VS Code**. Kopiere für Claude Code oder Codex den Befehl, führe ihn im Terminal aus und melde dich im Browser an. Drück bei VS Code auf **In VS Code hinzufügen** und anschließend dort auf „Install“.

Um ChatGPT zu verbinden, drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück auf „Install plugin“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Create as a plugin“. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Mit der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige sie dann auf ihrer eigenen Seite. Wenn du neu bist, legst du auf derselben Seite, auf der du deine Machine startest, fest, was Claude oder ChatGPT tun dürfen. Die Abfrage wird dann nicht wiederholt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** am Ende von **Einstellungen** unter **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du eine KI auf einer Machine auf deinem eigenen Computer bestätigst, wird die Dashboard-Seite geöffnet. Der Browser muss deshalb mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wird dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähle aus, was die KI sehen kann. Andernfalls kann sie beides sehen. Lege dann fest, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Zugriff abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie kann dann mit derselben Machine arbeiten.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI wählst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie werden also weiter ausgeführt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du den Tarif für dieses Modell, pausieren Hintergrundaufgaben, bis du dich bei einem anderen Modell anmeldest. Siehe [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse sind alle Daten bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir ausgewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird eine KI, die über die offizielle App verbunden ist, mit **Offizielle App** gekennzeichnet.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht die KI bei einer Aufgabe nur Absender, Betreff und Datum ihrer Quellen.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und anderen Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer PDF- bzw. Office-Datei im Anhang einer E-Mail erhält die KI die Teile, die ihre Frage beantworten, einschließlich der jeweiligen Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann sie auch dann lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Seite aktivieren, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. Mit **Nachrichten** kann die KI lesen. Um einen freigegebenen Entwurf zu senden, muss zusätzlich **Senden, wenn ich es sage** aktiviert sein.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht mit den Antworten in ihrer Nähe und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder der Seite einer Person oder eines Unternehmens folgen. Bei jedem Zugriff werden deine aktuellen Einstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kleineren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Genaue Treffer werden zuerst angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den angefragten Kanälen. Nenne die Konto-ID, um nur ein Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität abgeglichen, sofern die App diese bereitstellt.

Die Suche zeigt an, wo sie gesucht hat und wie weit zurück die Nachrichten des Kontos gelesen wurden, sofern diese Angaben bekannt sind. Handy-Benachrichtigungen werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie dafür freigegeben hast.

Besprechungsnotizen umfassen Notizen, die du einer Besprechung hinzugefügt hast, die von The Machine verfassten Notizen sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notiz. Ein Transkript wird niemals weitergegeben. Auch Notizen einer Besprechung, die die KI nicht sehen darf, werden nicht weitergegeben.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Inhalte werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Zugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit deren Inhalt. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in Nachrichten nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt markieren, zurückstellen, umbenennen oder als nicht nötig markieren wartet nicht auf deine Zustimmung: Es ändert nichts an deinem Graph, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: etwa wenn eine neue Aufgabe hinzukommt, wenn für morgen eine Besprechungszusammenfassung ansteht oder wenn morgen ein Versprechen fällig ist. Jede Aktion ist zunächst ausgeschaltet. Du kannst sie unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen könnte, und niemals Informationen von davor.

Die KI kann weiterhin nichts senden. Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird die Aktion sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede KI-Verbindung einmal mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Mit **Ändern** kannst du den Zugriff, den Bereich oder die Dauer ändern. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert dann wieder.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht weitergegeben. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

**Aktivität** bewahrt die Details jeder Anfrage 90 Tage lang auf. Eine einfache Zeile pro Anfrage bleibt dauerhaft erhalten, auch nach **Entfernen**: wann sie erfolgte, welche Verbindung beteiligt war, um welche Art Anfrage es sich handelte, was dabei herauskam und welche Berechtigungen galten. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Verbindung war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesen Fällen wird die Anmeldung beendet. Eine von dir verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plug-in meldet sich auf einer eigenen Seite an, auf der nur die Dauer festgelegt wird. Er kann nichts lesen. Drück anschließend bei ihm auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude-Code- und Codex-Chats von diesem Computer werden dann als Notizen importiert, die nur du sehen kannst. Sie helfen dir, frühere Unterhaltungen nachzuvollziehen, erstellen oder schließen aber niemals eine Aufgabe und gelten nicht als Versprechen.

Wenn Claude-Code- oder Codex-Chats auf The Machine ausgeschaltet sind oder du dort einen Chat gelöscht hast, sendet dieser Computer sie nicht.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Wähle unter **Schlüssel hinzufügen** einen Namen, den Zugriff und die Dauer aus (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jede Anfrage wird protokolliert, auch abgelehnte. Anfragen von abgelaufenen oder ausgeschalteten Verbindungen werden abgelehnt, bis du die Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten gewährt daher keinen Zugriff.
