---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit Lesen und Bearbeiten können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9145d745fbc67c97
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung liest, einschließlich zugehöriger Nachrichten, muss in den Work- oder Personal-Zugriff der Verbindung fallen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, etwa wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Zugriff auf Work oder Personal hat, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet sehen die Aufgabe als erledigt, genau wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du weißt, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich erst um eine Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Wenn du das Zurückstellen rückgängig machst, wird die Aufgabe wieder fällig. Beim Umbenennen wird der alte Titel wiederhergestellt, beim Verschieben der vorherige Bereich. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App lässt sich nicht rückgängig machen, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI kann Datensätze weder zusammenführen noch löschen oder teilen. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** den Bereich **Apps**, wähle bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist die Option deaktiviert. Zum Senden aus dem Chat müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die gesamte E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die E-Mail nicht vollständig angezeigt werden kann, prüfe sie noch einmal oder nutze **Senden** in The Machine.

Wenn deine Machine dieselbe E-Mail bereits vom selben Konto an dieselben Empfänger beantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Solange der Versand noch nicht begonnen hat, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter Aktivität oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zum Entwurf, sofern der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Versand vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** werden die Aufgabe, die KI und die von ihr gemeldeten Worte angezeigt. Diese Worte bleiben unter „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine überprüft nicht unabhängig, ob die Worte von dir stammen. Aktiviere die Option deshalb nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt weitergeben. The Machine nimmt die Arbeit an derselben Aufgabe wieder auf. Wenn sich eine Frage geändert hat, prüft die KI noch einmal nach. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag zum Beispiel: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI pro offener Aufgabe bis zu fünf private Notizen speichern, jeweils mit bis zu 1.500 Zeichen einschließlich Links. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Die Links werden nicht geöffnet, es wird keine Arbeit begonnen und ein Entwurf wird nicht geändert. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei mit der Notiz zu speichern. Wenn die KI die Datei nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB. Jeder Upload verbraucht eine Notiz.

Tippe auf das Bild, um eine Vorschau zu öffnen, oder auf den Dateinamen, um die Datei herunterzuladen. **Datei entfernen** lässt den Notiztext bestehen. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehende E-Mails aufgenommen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Für Notizen anderer Verbindungen braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele weitere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn eine Aufgabe eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn eine Aufgabe nicht gestartet oder keine Antwort entgegennehmen kann, verweist dich die KI auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Tool-Eingaben sieht sie nicht. Für Details, die sie nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Die KI erhält nur dann einen direkten Link zum Programmierlauf, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf den KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen**, **Nicht nötig** und **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Einschränkungen und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der kurzen Liste steht **Für dich** ganz oben. Wenn Platz ist, werden auch Aufgaben unter **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um im Ergebnis alle übrigen Aufgaben anzuzeigen, die auf andere warten. Die angezeigten Zahlen geben die Gesamtzahl an, auch wenn die KI nach weniger Aufgaben gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

Mit **Ausführen** wird die Aufgabe gestartet, wie mit der entsprechenden Schaltfläche in The Machine. Die Vorbereitung wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ wird die Aufgabe gestoppt, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird sie ebenfalls aktualisiert. Mit „Rückgängig“ werden beides wiederhergestellt.

Im E-Mail-Entwurf bleiben die Grußformel und dein Vorname erhalten. Deine eingerichtete Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, wenn die Aktion rückgängig gemacht werden kann. Die Karte prüft, ob es Änderungen gibt, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT drückst du bei einer fertigen E-Mail auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die Wartezeit von 10 Sekunden bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf wird erst als **Gesendet** angezeigt, wenn der Versand bestätigt wurde. Eine E-Mail kann versendet werden, obwohl die Aufgabe offen bleibt. Wenn du eine Aufgabe als erledigt markierst, wird ihr Entwurf nicht gesendet. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, nutze **Erneut prüfen**. Die Karte zeigt einen privaten Fehlergrund nur bei der Verbindung an, über die gesendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald die KI weiß, wonach du gefragt hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach Bedeutung oder nach genauen Wörtern suchen, einschließlich kurzer Begriffe und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat geeinigt habt. Eine Tatsache wird sofort gespeichert. Unter **Aktivität** kannst du sie mit **Rückgängig** entfernen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals deine Schreibweise.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf mit noch offenen Platzhaltern, eine darin erwähnte, aber fehlende Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zuerst zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, bekommst du nur eines davon.

## Eine KI verbinden

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** und **Nutze The Machine in deiner KI.** findest du **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ein Neustart ist nicht nötig. Beide Möglichkeiten benötigen diesen Schritt. Im Terminal bewirkt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Kopplung mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend selbstständig ihre sichere Adresse ein. Das dauert einige Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory). Drück auf „Add“ und verbinde The Machine anschließend unter „Connectors“. Bei Team und Enterprise fügt ein Inhaber die App unter „Organization settings“ hinzu.

Für Le Chat drück auf **In Le Chat hinzufügen**. Dadurch wird die Adresse der offiziellen App kopiert und der Bereich „Connectors“ in Le Chat geöffnet. Drück auf „New connector“ und dann auf „Add custom connector“. Füge die Adresse unter „Server“ ein, nenne den Connector The Machine und drück auf „Add connector“. Danach fordert Le Chat dich auf, dich anzumelden.

Mit **In Claude hinzufügen** werden auch die Skills von The Machine hinzugefügt. Sie zeigen Claude, wann es deine Machine verwenden soll: zuerst die Zusammenfassung und dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet also nicht, dass es noch nichts für dich zu tun gibt.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und zeigt dir, wo du sie unter **Verbindungen** verbinden kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir meine Zusammenfassung vor“, um dir eine kurze gesprochene Version deiner morgendlichen Zusammenfassung anzuhören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link zum Hinzufügen einer Quelle. Sie kann dir auch eine Routine oder eine Änderung der Einstellungen vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Wenn du stattdessen in Claude eine Adresse verwenden willst, öffne „Customize“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Nenne den Connector The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“. Bei einem benutzerdefinierten Connector sind die Skills nicht enthalten. Drück unter **Oder per Adresse hinzufügen** auf **Skill herunterladen** und lade ihn anschließend in Claude unter „Customize“ und „Skills“ hoch.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und anschließend dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App stellt die Verbindung zu einer gehosteten Machine her und auch zu einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne den Server The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wählst du die gewünschte aus und bestätigst die Verbindung auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite fest, was Claude oder ChatGPT tun darf. Die Frage wird dir nicht noch einmal gestellt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Bei einer Machine auf deinem eigenen Computer öffnet sich zum Bestätigen einer KI die Dashboard-Seite. Deshalb muss der Browser mit deinem Tailscale-Netzwerk verbunden sein. Wenn du stattdessen von jedem Browser aus bestätigen möchtest, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage stammt. Verbinde die KI nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähl aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähl aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähl anschließend die Dauer: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (die Voreinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Nutze mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI legst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell, das unter **Einstellungen** und **Modell** ausgewählt ist. Sie werden also fortgesetzt, wenn du unter **Einstellungen** und **Apps** eine KI entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Bei deiner privaten Adresse sind alle Daten auf dem gesamten Weg bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden wurde, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Personen aus dem Arbeitsbereich, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du nicht **Nachrichten** aktivierst. Ohne diese Option sieht eine KI die Quellen einer Aufgabe nur anhand von Absender, Betreff und Datum.

Eine Aufgabe, bei der unter **Bereich** noch **Noch nicht sicher** steht, ist nur für eine Verbindung mit beiden Bereichen sichtbar, bis sie zugeordnet wurde.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, mit den jeweiligen Seiten, Überschriften, Zellen oder Folien. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Seite aktivieren, auf der du die KI verbindest, oder später unter **Einstellungen** und **Apps**. Mit „Nachrichten“ kann die KI lesen. Zum Senden eines freigegebenen Entwurfs musst du zusätzlich **Senden, wenn ich es sage** aktivieren.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht und die Antworten in ihrer Nähe. Außerdem kann sie frühere oder spätere Nachrichten und den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesezugriff werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine Person zu suchen. Setz Wörter in Anführungszeichen, wenn sie gemeinsam vorkommen müssen. Exakte Treffer werden zuerst angezeigt. Die KI kann Nachrichten auch nach ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, durchsucht die Suche alle davon in den von dir angegebenen Kanälen. Nenne die Konto-ID, wenn du nur ein bestimmtes Konto durchsuchen möchtest. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

Die Suche zeigt an, wo sie gesucht hat und wie weit das Konto zurückgelesen wurde, sofern diese Information bekannt ist. Telefonbenachrichtigungen werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen zählen Notizen, die du einem Termin hinzugefügt hast, von The Machine erstellte Notizen und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, gilt ebenfalls als Notiz. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen aus Besprechungen, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Auch ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist nicht verfügbar.

Jeder Lesezugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads angezeigt, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen aus einer Nachricht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, muss nicht bestätigt werden. Dabei wird nichts in deinem Graph geändert und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert, etwa wenn eine neue Aufgabe erstellt wird, eine Besprechungszusammenfassung für morgen ansteht oder morgen ein Versprechen fällig ist. Jedes Ereignis ist zunächst deaktiviert. Du kannst es mit **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin lesen könnte, und niemals Inhalte von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du ein Ereignis oder die KI ausschaltest, wird die Ausführung sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle verbundenen KIs mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, enden alle Anmeldungen. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine vor der Rückgabe der Antworten deine neuen Einstellungen. Wenn du den Zugriff ausschaltest, werden Antworten, die deine Daten enthalten, nicht weitergegeben. Wenn du den Zugriff einschränkst, bleiben Antworten, die nicht mit den neuen Einstellungen geprüft werden können, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgelistet, auch abgelehnte. **Jetzt ausschalten** pausiert die KI: Alle Anmeldungen enden, der Verlauf bleibt erhalten. Mit **Entfernen** entfernst du die KI mitsamt ihrem Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine knappe Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**. Sie enthält den Zeitpunkt, die Verbindung, die Art des Aufrufs, das Ergebnis und die geltenden Zugriffsrechte. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Verbindung war deaktiviert, abgelaufen oder hatte weniger Rechte. In diesen Fällen endet die Anmeldung. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plugin meldet sich auf einer eigenen Seite an, auf der nur die Dauer abgefragt wird. Er kann nichts lesen. Drück anschließend bei ihm auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann als Notizen hochgeladen, die nur du sehen kannst. Sie helfen dir, den Verlauf nachzuvollziehen, erstellen oder schließen aber niemals eine Aufgabe und gelten nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine deaktiviert sind oder du dort einen Chat gelöscht hast, sendet dieser Computer ihn nicht.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähl den Zugriff und die Dauer (standardmäßig 1 Jahr, wenn du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie dieser Daten kann daher nichts öffnen.
