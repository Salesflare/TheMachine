---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: df1707766022fd68
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung gelesen hat, einschließlich zugehöriger Nachrichten, muss zu den Work- oder Personal-Zugriffsrechten der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt verknüpft ist, das auf **Nur du** gesetzt ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person, und die KI sieht die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe dann als erledigt an, genau wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand aussteht. Außerdem gilt ein Tageslimit von 20 Aufgaben.

Sag „Lass uns meine Aufgaben durchgehen“, damit die KI sie nacheinander in der Reihenfolge **Für dich** durchgeht und jeden Entwurf vollständig anzeigt. Du entscheidest, was mit jeder Aufgabe geschieht.

Auf deine Bitte kann die KI Aufgaben genauso **Zurückstellen**, als **Nicht nötig** markieren, **Umbenennen** und zwischen Work und Personal **Verschieben**. Sag zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion gilt ein Tageslimit von 20. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion gilt ein Tageslimit von 20. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, genau wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wieder eingeblendet, beim Umbenennen der alte Titel wiederhergestellt und beim Verschieben die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Bei „Nicht nötig“ kannst du die Aktion wie in der App 5 Minuten lang rückgängig machen.

Wie in der App werden Änderungen nicht rückgängig gemacht, die eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder gibt sie weiter. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** den Bereich **Apps**, wähle bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist die Option standardmäßig deaktiviert. Zum Senden aus dem Chat müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die ganze E-Mail anzuzeigen oder vorzulesen, einschließlich Von, An, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat „Senden“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die ganze E-Mail nicht angezeigt werden kann, prüfe sie erneut oder verwende **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto an dieselben Empfänger auf genau diese E-Mail geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter Aktivität oder im Chat der Aufgabe verwenden. Wenn du der KI die Berechtigung zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Versand vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch bei deaktivierten Benachrichtigungen aktivieren. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und den Wortlaut, den sie gemeldet hat. Dieser Wortlaut bleibt unter Aktivität und in der vollständigen Sicherung erhalten. The Machine überprüft nicht unabhängig, ob der Wortlaut von dir stammt. Aktiviere die Option daher nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt zurückgeben, und The Machine nimmt dieselbe Aufgabe wieder auf. Wenn sich eine Frage geändert hat, prüft die KI noch einmal nach. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz setzt die Arbeit nicht wieder in Gang.

## Kontext hinzufügen oder Arbeit übergeben

Sag: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede Notiz darf einschließlich Links bis zu 1.500 Zeichen lang sein. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Die Machine öffnet keine Links, beginnt nicht mit der Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Änderung zurücknehmen.

Bitte die KI, einen Screenshot oder eine Datei mit der Notiz zu speichern. Wenn die KI die Datei nicht weitergeben kann, öffne ihren Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB aus. Jeder Upload zählt als eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. **Datei entfernen** lässt den Notiztext bestehen. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehende E-Mails aufgenommen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Job eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Kann ein Job nicht starten oder keine Antwort entgegennehmen, verweist die KI dich auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierjob läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand geklappt hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Tool-Eingaben sieht sie nicht. Für Details, die sie nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Die KI erhält nur dann einen direkten Link zum Programmiervorgang, wenn sie das gesamte Ausgangsmaterial der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe darauf wartet, dass ihr KI-Dienst etwas unternimmt, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der Kurzliste steht **Für dich** an erster Stelle. Wenn Platz ist, werden auch Aufgaben unter **Wartet auf andere** angezeigt. Tippe auf diese Überschrift, um alle weiteren wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl gibt an, wie viele Aufgaben es insgesamt gibt, auch wenn die KI weniger davon angefragt hat.

Tippe auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe genauso wie die entsprechende Schaltfläche in The Machine. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ wird die Aufgabe gestoppt, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** (unter „Mehr“) kurze Änderungsoptionen. Du kannst im Chat auch selbst sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit „Rückgängig“ werden beide Änderungen zurückgenommen.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Deine eingerichtete Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort geöffnet hast. Wenn du nur eine Aufgabe geöffnet hast, bleibt sie offen und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, sofern es eine passende Aktion gibt. Die Karte sucht nach Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT kannst du bei einem fertigen E-Mail-Entwurf auf **Senden** tippen. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf erhält erst dann den Status **Gesendet**, wenn der Versand bestätigt ist. Eine E-Mail kann versendet werden, während die Aufgabe offen bleibt. Wenn du eine Aufgabe als erledigt markierst, wird ihr Entwurf nicht gesendet. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, verwende **Erneut prüfen**. Nur die Verbindung, über die die E-Mail gesendet wurde, zeigt auf der Karte den Grund für einen privaten Fehler an.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann außerdem passende Regeln und Fakten unter **Lernen** nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten anhand ihrer Bedeutung oder exakter Wörter suchen, auch kurze Begriffe und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** tippst. Sie verändert niemals deinen Schreibstil.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas ergänzt werden muss, eine darin erwähnte, aber fehlende Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur eine Kopie.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **Nutze The Machine in deiner KI.**, gefolgt von **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Für beide gibt es **Kopieren**.

Drücke auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite zu deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen aus. Deine Machine wird automatisch gekoppelt, ein Neustart ist nicht nötig. Beide Methoden erfordern diesen Schritt. Im Terminal erledigt `assistant pair` dasselbe.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsdaten über einen hybriden Post-Quantum-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse automatisch ein. Das dauert ein paar Minuten.

Für Claude kannst du auf **In Claude hinzufügen** drücken oder [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory) öffnen. Drücke auf Add und verbinde The Machine anschließend unter Connectors. In Team- und Enterprise-Tarifen fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Für Le Chat kannst du auf **In Le Chat hinzufügen** drücken. Dadurch wird die Adresse der offiziellen App kopiert und Le Chats Bereich Connectors geöffnet. Drücke auf New connector und dann auf Add custom connector. Füge die Adresse unter Server ein, nenne die Verbindung The Machine und drücke auf Add connector. Le Chat fordert dich dann auf, dich anzumelden.

Mit „In Claude hinzufügen“ werden auch die Skills von The Machine hinzugefügt. Sie zeigen Claude, wann deine Machine verwendet werden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bei der ersten Durchsicht bisher gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet dann nicht, dass es noch nichts für dich zu tun gibt.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und kann dir sagen, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beide verbunden sind oder du diesen Schritt auf dem Dashboard aufgeschoben hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und mit wem du dich triffst. Oder sag „Lies mir meine Zusammenfassung vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte sie um einen Link, über den du eine Quelle hinzufügen kannst. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Änderungen prüfst und bestätigst du in The Machine.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne Customize und dann Connectors. Drücke auf + Add und anschließend auf Add custom connector. Nenne die Verbindung The Machine, füge die Adresse ein und drücke auf Continue und dann auf Add. Bei einer benutzerdefinierten Verbindung sind die Skills nicht dabei. Drücke unter **Oder per Adresse hinzufügen** auf **Skill herunterladen**. Öffne anschließend in Claude Customize und dann Skills und lade den Skill hoch.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich in deinem Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und dann dort auf Install.

Für ChatGPT kannst du auf **In ChatGPT hinzufügen** drücken oder [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) öffnen. Drücke anschließend auf Install plugin. Bei Business- und Enterprise-Tarifen muss ein Admin die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und, sobald sie eine Adresse hat, auch mit einer Machine auf deinem eigenen Computer.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf Create as a plugin. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server erlauben.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du die gewünschte aus und bestätigst sie auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite, auf der du deine Machine startest, fest, was Claude oder ChatGPT tun darf. Danach wird nicht noch einmal gefragt. Bei Verwendung der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Network (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, wird die Seite deines Dashboards geöffnet. Der Browser muss dafür mit deinem Tailscale Network verbunden sein. Um die Bestätigung in einem beliebigen Browser durchzuführen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wird dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI die Anfrage stellt. Wenn sie das nicht erkennen kann, wird angezeigt, woher die Anfrage kommt. Verbinde die KI nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wählst du aus, was die KI sehen kann. Andernfalls sieht sie beide Bereiche. Wähle anschließend aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst jederzeit eine andere KI verwenden. Deine Machine bleibt dieselbe. Nutze mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Bei jeder KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Zusammenfassung bezieht die letzten 7 Tage ein.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie werden also fortgesetzt, wenn du unter **Einstellungen** und **Apps** eine KI entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Lösung: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse werden alle Daten bis zu deiner Machine Ende-zu-Ende verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** ist bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angegeben.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Personen und Unternehmen aus dem Arbeitskontext, Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles Weitere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph von Teammitgliedern werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Teile, die ihre Frage beantworten, sowie die zugehörige Seite, Überschrift, Zellen oder Folie. Sie findet außerdem frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Option auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivieren. **Nachrichten** erlaubt der KI das Lesen. Zum Senden eines freigegebenen Entwurfs ist zusätzlich die Option **Senden, wenn ich es sage** erforderlich.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht und Antworten in ihrer Nähe und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder von der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesevorgang werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen zwei Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Exakte Treffer werden vor weniger eindeutigen Treffern angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, um nur ein Konto zu durchsuchen. Bei Chats werden Absender anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

In den Suchergebnissen steht, wo gesucht wurde und wie weit die Nachrichten im jeweiligen Konto zurückreichen, sofern das bekannt ist. Handy-Benachrichtigungen werden nicht durchsucht. In Telegram werden Bots und Kanäle ausgelassen. Stummgeschaltete oder archivierte Chats werden nur gelesen, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen gehören Notizen, die du zu einem Termin hinzugefügt hast, von The Machine erstellte Notizen sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem eigenen Bereich. Bestimmte Inhalte werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Threads mit Verknüpfung zu einem **Nur du**-Board oder -Projekt, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt markieren, zurückstellen, umbenennen oder als nicht nötig markieren erfordert keine Zustimmung: Dadurch wird nichts in deinem Graph geändert, und **Rückgängig** macht die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: zum Beispiel, wenn eine neue Aufgabe hinzukommt, eine Besprechungszusammenfassung für morgen fällig ist oder ein Versprechen morgen fällig wird. Jede Option ist zunächst deaktiviert. Du kannst sie unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin lesen könnte, und niemals ältere Inhalte.

Die KI kann weiterhin nichts senden. Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI deaktivierst, wird die Ausführung sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle verbundenen KIs jeweils einmal mit ihren Berechtigungen, ihrem Bereich, Ablaufdatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um die Berechtigungen, den sichtbaren Bereich oder die Dauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** setzt, werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert danach wieder.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht weitergegeben. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** sind alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird die Verbindung pausiert und jede Anmeldung beendet. Der Verlauf bleibt erhalten. Mit **Entfernen** wird die Verbindung samt Verlauf gelöscht.

Unter **Aktivität** bleiben die Details zu jedem Aufruf 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und die gewährten Berechtigungen. Gelesene oder geschriebene Inhalte der KI werden darin nicht gespeichert.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn du bei dieser KI bereits angemeldet warst, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Freigabe war deaktiviert, abgelaufen oder weniger umfangreich. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plug-in meldet sich auf einer eigenen Seite an, auf der nur nach der gewünschten Dauer gefragt wird. Der Uploader kann nichts lesen. Drücke anschließend auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann als Notizen importiert, die nur du sehen kannst. Sie helfen dir, frühere Unterhaltungen nachzuvollziehen, erstellen oder schließen aber niemals Aufgaben und gelten nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine deaktiviert sind oder du dort einen Chat gelöscht hast, sendet dieser Computer sie nicht.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Berechtigungen und die Dauer aus (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du die Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten ermöglicht daher keinen Zugriff.
