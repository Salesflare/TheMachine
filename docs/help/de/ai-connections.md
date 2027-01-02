---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 9fb51eeff573057b
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wird, einschließlich zugehöriger Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI außerdem, was deine Machine aus deinen Nachrichten abgeleitet hat, zum Beispiel wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Zugriff auf Work oder Personal hat, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: Fakten speichern, Personen oder Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen sie ebenfalls als erledigt an, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem gilt ein Limit von 20 pro Tag.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und das Verschieben zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Fälligkeitsdatum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Wenn du das Zurückstellen rückgängig machst, wird die Aufgabe wieder hervorgeholt. Beim Umbenennen wird der alte Titel wiederhergestellt und beim Verschieben wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. **Nicht nötig** lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI kann Datensätze niemals zusammenführen, löschen oder teilen. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Angabe der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## In der Claude-App sprechen

Wenn The Machine verbunden ist, starte in der Claude-App einen Sprachchat und frag zum Beispiel: „Was steht heute an?“ oder „Worum geht es bei diesem Projekt?“ Claude sucht die Antwort auf deiner Machine und liest sie laut vor. Dafür nutzt Claude dein eigenes Abo.

Wenn Claude erst auf eine Bestätigung wartet, bevor es etwas nachschlägt, stelle The Machine in den Connector-Einstellungen von Claude auf „Immer erlauben“.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** den Bereich **Apps**, wähle die verbundene KI aus und öffne **Ändern**. Aktiviere dann **Senden, wenn ich es sage**. Bei jeder neuen und bestehenden Verbindung ist die Option ausgeschaltet. Zum Senden im Chat müssen auch **Lesen und bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die ganze E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitiertem Antworttext. Sag dann im selben Chat „Senden“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder nicht vollständig angezeigt werden kann, prüfe die E-Mail noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto an dieselben Empfänger auf genau diese E-Mail geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter **Aktivität** oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** stehen die Aufgabe, die KI und die von ihr gemeldeten Worte. Diese Worte bleiben unter „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine prüft nicht unabhängig, ob die Worte tatsächlich von dir stammen. Aktiviere diese Option deshalb nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn für eine Aufgabe eine Antwort fehlt, frag deine KI, was noch benötigt wird, und antworte im selben Chat. Mit **Lesen und bearbeiten** kann sie deine Antworten gesammelt zurückgeben. The Machine findet dann dieselbe Aufgabe wieder. Wenn sich eine Frage geändert hat, prüft deine KI erneut nach. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag zum Beispiel: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und bearbeiten** kann die KI bis zu fünf private Notizen zu einer offenen Aufgabe speichern. Jede Notiz darf bis zu 1.500 Zeichen umfassen, einschließlich Links. Deine Notiz erscheint im Chat der Aufgabe unter dem Namen der KI. The Machine liest sie beim nächsten Vorbereiten der Aufgabe. Die Notiz öffnet keine Links, startet keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du sie zurücknehmen.

Bitte die KI, einen Screenshot oder eine Datei zusammen mit der Notiz zu speichern. Wenn sie die Datei nicht weitergeben kann, öffne ihren Link und füge sie im Chat der Aufgabe über **+** neben dem Eingabefeld hinzu (am Computer über die Büroklammer): siehe [Dateien hinzufügen](card-chat.md#add-files). Für eine Datei, die die KI speichert, wird eine Notiz verwendet.

Tippe auf das Bild, um es in der Vorschau anzusehen, oder auf den Dateinamen, um die Datei herunterzuladen. Mit **Datei entfernen** bleibt der Text der Notiz erhalten. The Machine kann die Datei lesen, wenn sie bei dieser Aufgabe hilft. Auf diese Weise gespeicherte Dateien werden nicht in ausgehende E-Mails aufgenommen.

Eine KI-Verbindung kann die Notizen lesen, die sie selbst gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn eine Aufgabe eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Kann die Aufgabe nicht gestartet oder keine Antwort entgegengenommen werden, verweist die KI dich auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um herauszufinden, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung gelaufen ist oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Werkzeugeingaben sieht sie nicht. Für Details, die sie nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmiervorgang erhält eine KI nur, wenn sie das gesamte Ausgangsmaterial der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf den KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben als eigene Karten von The Machine im Chat anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Einschränkungen und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der kurzen Liste steht **Für dich** an erster Stelle. Wenn genug Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Tippe auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl zeigt, wie viele es gibt, selbst wenn die KI weniger Aufgaben angefordert hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Verwende dann in deiner Chat-App die Option „Hier anzeigen“, um zur kurzen Liste zurückzukehren. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe, genau wie die Schaltfläche in The Machine. Die vorbereiteten Ergebnisse warten in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter **Weitere Aktionen** kurze Änderungsmöglichkeiten. Du kannst auch im Chat sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit **Rückgängig** werden beide Änderungen zurückgenommen.

Der E-Mail-Entwurf behält den Gruß und deinen Vornamen. Beim Senden wird dein konfigurierter Signaturblock separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine Aufgabe geöffnet hast, bleibt sie offen und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, wenn es verfügbar ist. Die Karte sucht nach Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT drückst du bei einem fertigen E-Mail-Entwurf auf **Senden**. Wenn du aus einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob du den Versand noch rückgängig machen kannst.

Der Entwurf zeigt erst dann **Gesendet** an, wenn der Versand bestätigt wurde. Eine E-Mail kann gesendet werden, während eine Aufgabe noch offen ist. Wenn du eine Aufgabe als erledigt markierst, wird ihr Entwurf nicht gesendet. Ein neuer Entwurf derselben Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, wähle **Erneut prüfen**. Die Karte zeigt einen privaten Grund für einen fehlgeschlagenen Versand nur bei der Verbindung an, über die er gesendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Übersicht: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald die KI weiß, worum du gebeten hast, kann sie eine Übersicht nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** relevante Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder mit genauen Suchbegriffen nachschlagen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und bearbeiten** kann die KI speichern, worauf ihr euch im Chat geeinigt habt. Ein Fakt wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel steuert die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was dabei herausgekommen ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, bei dem noch etwas ausgefüllt werden muss, der eine fehlende Datei erwähnt oder nur deine eigene Adresse enthält, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfordert, erhältst du nur eines davon.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du den Bereich **Nutze The Machine in deiner KI.** mit **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Das ist für beide Methoden erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Anmeldedaten für die Kopplung über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), drück auf „Add“ und verbinde The Machine anschließend unter „Connectors“. Bei Team und Enterprise fügt ein Inhaber die App unter „Organization settings“ hinzu.

Für Le Chat drück auf **In Le Chat hinzufügen**. Dadurch wird die Adresse der offiziellen App kopiert und der Bereich „Connectors“ in Le Chat geöffnet. Drück auf „New connector“ und dann auf „Add custom connector“. Füge die Adresse unter „Server“ ein, nenne den Connector The Machine und drück auf „Add connector“. Le Chat fordert dich anschließend auf, dich anzumelden.

Mit **In Claude hinzufügen** werden auch die Skills von The Machine hinzugefügt. Sie zeigen Claude, wann es deine Machine verwenden soll: zuerst die Übersicht, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann ungefähr deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet dann nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und sagt dir, wo du sie unter **Verbindungen** verbinden kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir meine Übersicht vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Sie liest deinen Kalender, kann Termine aber nicht hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link, um eine Quelle hinzuzufügen. Sie kann auch eine Routine oder eine Änderung der Einstellungen vorschlagen. Änderungen prüfst und bestätigst du in The Machine.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und dann „Connectors“, drück auf „+ Add“ und anschließend auf „Add custom connector“. Nenne den Connector The Machine, füge die Adresse ein und drück auf „Continue“ und dann auf „Add“. Bei einem benutzerdefinierten Connector fehlen die Skills. Drück unter **Oder per Adresse hinzufügen** auf **Skill herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Öffne am Computer **Claude Code, Codex, VS Code, OpenClaw**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Install“. Wenn du OpenClaw hast, findest du weitere Informationen unter „Mit OpenClaw“ weiter unten.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füge stattdessen einen benutzerdefinierten MCP-Server in ChatGPT hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige sie dann auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun dürfen. Diese Frage wird nicht erneut gestellt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards mit anschließendem `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen**, **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Auf einer Machine auf deinem eigenen Computer wird beim Bestätigen einer KI die Dashboard-Seite geöffnet. Der Browser muss sich deshalb in deinem Tailscale-Netzwerk befinden. Wenn du die Bestätigung stattdessen in einem beliebigen Browser vornehmen willst, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wird dann dieser Passkey abgefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf einem Mac oder unter Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung anfordert. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du sie gerade selbst gestartet hast.

Wähle **Lesen** oder **Lesen und bearbeiten** aus, um festzulegen, was die KI tun darf. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du aus, was sie sehen darf. Andernfalls kann sie beides sehen. Lege dann die Dauer fest: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, damit die Anfrage ohne Verbindung zurückgeht.

## KI wechseln oder hinzufügen

Du kannst deine KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben, und sie arbeitet mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Ein Fakt, den du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Lege für jede KI den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Für ihre erste Übersicht schaut sie 7 Tage zurück.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übernommen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben verwenden das Modell unter **Einstellungen**, **Modell** und laufen deshalb weiter, wenn du eine KI unter **Einstellungen**, **Apps** entfernst. Wenn du den Tarif kündigst, den dieses Modell verwendet, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Siehe [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse ist die gesamte Verbindung bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält mit dem von dir ausgewählten Zugriff Zugang. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden wurde, **Offizielle App** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Work-Konten, Personen, Unternehmen und Projekte aus dem Arbeitskontext sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Eine Aufgabe, bei der unter **Bereich** noch **Noch nicht zugeordnet** steht, wird bis zur Zuordnung nur Verbindungen angezeigt, die Zugriff auf beide Bereiche haben.

Datensätze im Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Eine Frage stellen

Frag deine KI, was noch offen ist, zum Beispiel: „Wann landet mein Bruder?“ oder „Was haben wir mit Marta vereinbart?“ Sie kann deine Frage an The Machine weitergeben. The Machine durchsucht deine Nachrichten, Personen, Versprechen, Aufgaben und Termine gemeinsam und antwortet mit den jeweiligen Quellen.

Dabei werden nur Inhalte verwendet, die diese Verbindung sehen darf. Sind **Nachrichten** deaktiviert, basiert die Antwort auf deinen Aufgaben, Versprechen, Terminen, Personen und Obsidian-Notizen. Die KI weist darauf hin. Die Antwort verfasst das Modell, das du in The Machine ausgewählt hast. Sie wird auf deinen Tarif oder dein Inklusiv-KI-Kontingent angerechnet. Pro Verbindung sind bis zu 100 Fragen am Tag möglich, insgesamt höchstens 20 pro Stunde über alle Verbindungen hinweg.

## Was du gekauft hast und wofür du bezahlst

Wenn **Nachrichten** aktiviert ist und [Papierkram](admin.md) in deinem Menü steht, frag deine KI nach deinen Käufen und Rechnungen:

- „Was hat mein Handy gekostet und wo habe ich es gekauft?“
- „Wann kommt mein Paket an?“
- „Was kann ich noch zurückschicken?“
- „Was kosten meine Abos im Jahr?“
- „Such die Rechnung für meinen Bürostuhl.“

Die KI erhält dieselben Beträge und Daten wie unter Papierkram, zeigt an, welche davon deine Machine berechnet hat, und kann die zugehörigen E-Mails öffnen. Eine Verbindung mit Zugriff nur auf Arbeit oder Privat sieht nur, wofür in diesem Bereich bezahlt wird. Abholcodes, Bank- oder Kartennummern und Angaben, die du selbst eingegeben hast, werden nie weitergegeben. Kündigen, bezahlen oder ändern kann die KI nichts. Das bleibt Papierkram vorbehalten.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, zusammen mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch bei ausgeschalteten Nachrichten lesen. **Nachrichten** ist ausgeschaltet, bis du es auf der Seite aktivierst, auf der du die Verbindung herstellst, oder später unter **Einstellungen**, **Apps**. Nachrichten ermöglichen der KI das Lesen. Um einen freigegebenen Entwurf zu senden, muss zusätzlich **Senden, wenn ich es sage** aktiviert sein.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht zusammen mit den Nachrichten in ihrer Nähe und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder von der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesevorgang werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Exakte Treffer werden vor weniger eindeutigen Treffern angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, durchsucht die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, wenn du nur ein Konto durchsuchen willst. Chat-Absender werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese angibt.

Die Suche zeigt an, wo gesucht wurde und wie weit zurück die Nachrichten im Konto eingelesen wurden, sofern diese Information bekannt ist. Mitteilungen auf dem Handy werden nicht durchsucht. In Telegram werden Bots und Kanäle ausgelassen. Stummgeschaltete oder archivierte Chats werden nur gelesen, wenn du sie dafür freigegeben hast.

Zu den Meeting-Notizen zählen Notizen, die du einem Meeting hinzugefügt hat, die The Machine erstellt hat und die von Zoom, Google Meet, Teams, Granola, Fireflies oder Notion stammen. Was du unter **Notizen** einfügst, zählt ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu einem Meeting, das die KI nicht sehen darf, oder zu einer Aufzeichnung, die keinem Meeting in deinem Kalender zugeordnet ist.

Die KI liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads mit einem **Nur du**-Board oder -Projekt, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den zugehörigen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und bearbeiten** auf deine Zustimmung. Drück in **Aktivität** bei der Änderung auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Zustimmung: Es ändert nichts an deinem Graph und lässt sich mit **Rückgängig** zurücknehmen.

## Termine

Mit **Ereignisse** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert, zum Beispiel bei einer neuen Aufgabe, einer Übersicht für eine Besprechung am nächsten Tag oder einem morgen fälligen Versprechen. Jeder Auslöser ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin schon lesen könnte, und niemals Informationen aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Auslöser oder die KI ausschaltest, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle verbundenen KIs zu sehen. Bei jeder stehen ihr Zugriff, ihr Bereich, das Ablaufdatum und die letzte Verwendung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Mit **Ändern** passt du den Zugriff, den Bereich oder die Dauer an. Beim nächsten Aufruf gelten die neuen Einstellungen. Bei Zugriff **Aus** werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert danach wieder.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird die KI pausiert und alle Anmeldungen werden beendet. Der Verlauf bleibt erhalten. Mit **Entfernen** wird die KI mitsamt ihrem Verlauf entfernt.

Unter **Aktivität** bleiben die Einzelheiten jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: wann er erfolgte, welche Verbindung verwendet wurde, welche Art von Aufruf es war, das Ergebnis und der Zugriff, den sie hatte. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits angemeldet war, bleibt sie mit den neuen Zugriffseinstellungen verbunden, es sei denn, die vorherige Verbindung war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plugin meldet sich auf einer eigenen Seite an, auf der nur die Dauer ausgewählt wird. Er kann nichts lesen. Drück anschließend bei ihm auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann als Notizen hochgeladen, die nur du sehen kannst. Sie helfen dir, frühere Unterhaltungen nachzuvollziehen, erstellen oder schließen aber niemals eine Aufgabe und zählen nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine ausgeschaltet sind oder du dort einen Chat gelöscht hast, sendet dieser Computer ihn nicht.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Dauer (standardmäßig 1 Jahr, wenn du keinen kürzeren Zeitraum auswählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Mit OpenClaw

Auch dein eigenes OpenClaw kann The Machine verwenden: deine Aufgaben, Versprechen, Personen und Routinen sowie deine Nachrichten, wenn du den Zugriff erlaubst. Dafür ist OpenClaw 2026.11.10 oder neuer erforderlich.

Wenn beide auf demselben Computer laufen, öffne The Machine dort: in einem Browser auf diesem Computer oder in der Desktop-App.

1. Öffne **Einstellungen**, **Apps** und dann **Claude Code, Codex, VS Code, OpenClaw**. Drück neben OpenClaw auf **Verbinden**.
2. Wähle den Zugriff, den sichtbaren Bereich, die Dauer und ob OpenClaw **Nachrichten** lesen darf. Drück dann auf **Schlüssel erstellen**.
3. Kopiere den Befehl und führe ihn in einem Terminal aus (unter Windows in WSL). Du wirst nach dem Schlüssel gefragt.
4. Kopiere den Schlüssel, füge ihn dort ein und drück auf Enter. Beim Einfügen wird er nicht angezeigt.

Dafür brauchst du weder Tailscale noch eine Adresse. Der Schlüssel funktioniert nur auf diesem Computer. OpenClaw speichert ihn in der eigenen Einstellungsdatei `~/.openclaw/openclaw.json`. Jede Person, die diese Datei lesen kann, kann dort auch den Schlüssel verwenden. Das gilt auch für einen Lauf von The Machine, der ein Terminal verwendet. Bist du fertig? Drück unter **Verbundene KIs** neben OpenClaw auf **Ändern** und dann auf **Entfernen**.

Wenn OpenClaw auf einem anderen Computer läuft oder deine Machine gehostet wird, kopiere den dort angezeigten Befehl, führe ihn auf diesem Computer aus und melde dich im Browser an.

Derselbe Befehl fügt acht Skills von ClawHub hinzu, damit OpenClaw weiß, wann es The Machine fragen soll: was du verpasst hast, wer eine Person ist und was heute deine Aufmerksamkeit braucht. Starte danach einen neuen Chat in OpenClaw. Um die Skills zu aktualisieren, führe `openclaw skills update --all --global` aus. Dadurch werden auch deine anderen ClawHub-Skills aktualisiert.

Um die Skills zu entfernen, lösche ihre Ordner unter `~/.openclaw/skills`: `the-machine`, `personal-crm`, `never-miss-a-follow-up`, `after-the-meeting`, `automatic-to-do-list`, `brief-me-on-anyone`, `make-any-skill-proactive` und `what-did-i-miss`. Um die Verbindung aus OpenClaw zu entfernen, führe `openclaw mcp unset the-machine` aus.

Aufgaben und Routinen von The Machine verwenden diese Verbindung oder diese Skills niemals, da sie eigene Werkzeuge und Regeln haben.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten reicht daher nicht aus, um etwas zu öffnen.
