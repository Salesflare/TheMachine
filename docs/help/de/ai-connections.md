---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: machine/ai_access.py, machine/app/ai_access.py, machine/fleet/pairing.py, machine/ai/reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 78c43f912b9dd130
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen Skill namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung liest, einschließlich zugehöriger Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Wenn du nach einer Person fragst, sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel, wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Zugriff auf Work oder Personal hat, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Angaben, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt, so wie wenn du sie selbst als erledigt markierst. An der Aufgabe steht, welche KI sie als erledigt markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt auf deine Bitte hin für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, zum Beispiel: „Stell die Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, genau wie bei **Rückgängig** in der App. Beim Zurückstellen wird die Aufgabe wieder geöffnet, beim Umbenennen der alte Titel wiederhergestellt und beim Verschieben die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Gespeicherte Angaben werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als Angaben der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** und **Apps** bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Für jede neue und bestehende Verbindung ist die Option deaktiviert. Um aus dem Chat zu senden, müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, dir die gesamte E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat „Senden“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die vollständige E-Mail nicht angezeigt werden kann, prüfe sie noch einmal oder nutze **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto an dieselben Empfänger auf genau diese E-Mail geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder unter „Aktivität“ oder im Chat der Aufgabe **Rückgängig** wählen. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden vormerken.

**Ergebnisse und Fragen** unter „Benachrichtigungen“ legt fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und die von ihr gemeldeten Worte. Diese Angaben bleiben in „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine überprüft nicht unabhängig, ob die Angaben wirklich von dir stammen. Aktiviere diese Option also nur für eine KI, der du zutraust, deinen Anweisungen zu folgen.

## Fragen beantworten

Wenn für eine Aufgabe eine Antwort gebraucht wird, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt zurückgeben, und The Machine setzt die Arbeit an derselben Aufgabe fort. Wenn sich eine Frage geändert hat, fragt deine KI noch einmal nach. Antworten geben niemals etwas zur Veröffentlichung frei. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede Notiz darf bis zu 1.500 Zeichen lang sein, Links eingeschlossen. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie bei der nächsten Vorbereitung dieser Aufgabe. Die Machine öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei mit der Notiz zu speichern. Wenn die KI die Datei nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB. Jeder Upload zählt als eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. Mit **Datei entfernen** bleibt der Notiztext erhalten. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehenden E-Mails verwendet.

Eine KI-Verbindung kann die Notizen lesen, die sie selbst gespeichert hat, solange sie die Aufgabe sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele weitere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Job eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn ein Job nicht starten oder keine Antwort entgegennehmen kann, verweist dich die KI auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierjob läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Tool-Eingaben sieht sie nicht. Wenn sie bestimmte Details nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmierlauf erhält eine KI nur, wenn sie das gesamte Ausgangsmaterial der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der kurzen Liste stehen zuerst die Aufgaben unter **Für dich**. Wenn Platz ist, werden auch Aufgaben unter **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um die übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zähler zeigen, wie viele Aufgaben es gibt, auch wenn die KI weniger davon angefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du die Aufgabe stoppen, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** (unter „Mehr“) kurze Änderungsvorschläge. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit „Rückgängig“ wird beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen bei. Deine eingerichtete Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, sofern die Option verfügbar ist. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einer fertigen E-Mail auf **Senden**. Wenn du von einer Liste aus gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob du den Versand noch rückgängig machen kannst.

Der Entwurf zeigt erst dann **Gesendet**, wenn der Versand bestätigt wurde. Eine E-Mail kann gesendet werden, während die Aufgabe offen bleibt. Eine Aufgabe als erledigt zu markieren, sendet ihren Entwurf nicht. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, wähle **Erneut prüfen**. Nur auf der Verbindung, über die die E-Mail gesendet wurde, zeigt die Karte einen privaten Grund für einen fehlgeschlagenen Versand an.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Übersicht: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald die KI weiß, worum du gebeten hast, kann sie eine Übersicht nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** relevante Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du jemandem in letzter Zeit geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach Bedeutung oder nach genauem Wortlaut suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was du im Chat festlegst. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe wurde. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas fehlt, eine erwähnte, aber nicht vorhandene Datei oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Fragt eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf an, erhältst du nur eine Version.

## Eine Verbindung einrichten

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **Nutze The Machine in deiner KI.**, darunter **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Für beide gibt es die Option **Kopieren**.

Drück bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne dass sie neu gestartet werden muss. Beide Methoden erfordern diesen Schritt. Im Terminal macht `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsdaten mit einem hybriden postquantenresistenten Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory), drück auf „Hinzufügen“ und verbinde dann The Machine unter „Connectors“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App unter „Organization settings“ hinzu.

Für Le Chat drück auf **In Le Chat hinzufügen**. Dadurch wird die Adresse der offiziellen App kopiert und „Connectors“ in Le Chat geöffnet. Drück auf „New connector“ und dann auf „Add custom connector“. Füge die Adresse unter „Server“ ein, nenne den Connector The Machine und drück auf „Add connector“. Anschließend bittet Le Chat dich, dich anzumelden.

Mit „In Claude hinzufügen“ werden auch die Skills von The Machine hinzugefügt. Sie erklären Claude, wann deine Machine verwendet werden soll: zuerst die Übersicht, dann deine Regeln und deinen Schreibstil, bevor ein Entwurf erstellt wird.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bisher bei der ersten Durchsicht gelesen hat und wann ungefähr deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet also nicht, dass du noch nichts zu tun hast.

Wenn deine E-Mails oder dein Kalender noch nicht verbunden sind, weiß die KI das und kann dir sagen, wo du sie unter **Verbindungen** verbinden kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und mit wem du dich triffst, oder sag „Lies mir meine Übersicht vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI liest deinen Kalender, kann aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind oder bitte sie um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung der Einstellungen vorschlagen. Jede Änderung musst du in The Machine prüfen und bestätigen.

Um stattdessen in Claude eine Adresse zu verwenden, öffne „Customize“ und dann „Connectors“, drück auf „+ Add“ und anschließend auf „Add custom connector“. Nenne den Connector The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“. Ein benutzerdefinierter Connector enthält keine Skills: Drück unter **Oder per Adresse hinzufügen** auf **Skill herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Kopiere für Claude Code oder Codex den Befehl, führe ihn in einem Terminal aus und melde dich im Browser an. Drück für VS Code auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne den Server The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Create as a plugin“. Dein Abo oder dein Workspace muss benutzerdefinierte MCP-Server erlauben.

Bei Verwendung der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wähle diese Machine aus, wenn du mehrere hast, und bestätige die Anmeldung auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei einer privaten Adresse wird die KI direkt mit deiner Machine verbunden.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), wie Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du bei einer Machine auf deinem eigenen Computer eine KI freigibst, wird eine Seite in deinem Dashboard geöffnet. Der Browser muss dafür mit deinem Tailscale-Netzwerk verbunden sein. Um die Freigabe von einem beliebigen Browser aus zu bestätigen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben bestehen. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage stammt. Verbinde die KI nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle **Lesen** oder **Lesen und Bearbeiten**, je nachdem, was die KI tun darf. Wenn du Work- und Personal-Konten hast, wähle aus, was sie sehen darf. Andernfalls sieht sie beide Bereiche. Wähle dann, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, ist auch für die nächste verfügbar. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Zugriffsdauer neu fest. Eine neue KI übernimmt diese Einstellungen nicht von einer anderen. Ihre erste Übersicht umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die deine Machine verwendet, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie laufen also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du das Abo, das dieses Modell nutzt, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Möglichkeit: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse ist alles bis zu deiner Machine verschlüsselt. Die Cloud leitet Anfragen nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Zugriff erhält nur eine KI, die du auf ihrer Seite freigegeben hast, und nur mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Personen aus dem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze von Teammitgliedern aus dem Team Graph werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einem PDF- oder Office-Anhang einer E-Mail erhält die KI die relevanten Teile, die ihre Frage beantworten, samt Seitenzahl, Überschrift, Zellen oder Folie, aus der sie stammen. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie entsprechend.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Option auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivieren. Mit **Nachrichten** kann die KI lesen. Um einen freigegebenen Entwurf zu senden, musst du zusätzlich **Senden, wenn ich es sage** aktivieren.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht und die Antworten in ihrer Nähe. Sie kann auch frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann außerdem einer Quelle von einer Aufgabe oder der Seite einer Person oder eines Unternehmens folgen. Bei jedem Zugriff werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn die Suche nur einen Teil der Unterhaltung umfasst, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto zu suchen, in einem bestimmten Zeitraum oder nach Nachrichten von oder an eine Person. Setze Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Genaue Treffer werden zuerst angezeigt. Die KI kann Nachrichten außerdem nach ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, durchsucht die Suche alle davon in den von dir ausgewählten Kanälen. Gib die Konto-ID an, um nur ein Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

Die Suche zeigt, wo sie gesucht hat und wie weit Nachrichten im Konto zurückreichen, sofern das bekannt ist. Benachrichtigungen auf dem Handy werden nicht durchsucht. In Telegram werden Bots und Kanäle ausgelassen. Stummgeschaltete oder archivierte Chats werden nur durchsucht, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, von The Machine erstellte Notizen und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, gilt ebenfalls als Notiz. Ein Transkript wird niemals weitergegeben, und auch nicht die Notizen einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Manche Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Recht, Gesundheit oder Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht verfügbar.

Jeder Zugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit dem Text. Deine Machine übergibt den Text als Daten gekennzeichnet, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, wartet nicht auf deine Zustimmung. Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** kannst du die Änderung zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für eine Besprechung am nächsten Tag oder ein morgen fälliges Versprechen. Jede Option ist zunächst deaktiviert. Du kannst sie unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen konnte, und niemals Inhalte aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Aktion sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle verbundenen KIs jeweils einmal mit ihren Zugriffsrechten, ihrem Bereich, Ablaufdatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Die nächste Anfrage verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, enden alle Anmeldungen. Sobald du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder aktivierst.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine vor der Rückgabe der Antworten deine neuen Einstellungen. Wenn du den Zugriff deaktivierst, werden deine Daten nicht mehr in diesen Antworten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die nicht anhand der neuen Einstellungen überprüft werden können, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen enden, der Verlauf bleibt erhalten. Mit **Entfernen** werden die Verbindung und ihr Verlauf gelöscht.

Unter **Aktivität** bleiben die Details jeder Anfrage 90 Tage lang erhalten. Eine einfache Zeile pro Anfrage bleibt dauerhaft bestehen, auch nach **Entfernen**: wann die Anfrage erfolgte, welche Verbindung sie nutzte, um welche Art von Anfrage es sich handelte, das Ergebnis und die geltenden Zugriffsrechte. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die frühere. War diese KI bereits angemeldet, bleibt sie mit den neuen Zugriffsrechten verbunden, es sei denn, die frühere Freigabe war deaktiviert, abgelaufen oder hatte geringere Berechtigungen. In diesem Fall endet die Anmeldung. Eine von dir verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plugin meldet sich auf einer eigenen Seite an, auf der nur die Dauer festgelegt wird. Er kann nichts lesen. Drück anschließend bei ihm auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann als Notizen importiert, die nur du sehen kannst. Sie helfen dir, später nachzuschauen, erstellen oder schließen aber niemals eine Aufgabe und gelten nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine deaktiviert sind oder du dort einen Chat gelöscht hast, werden sie von diesem Computer nicht gesendet.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein und wähle die Zugriffsrechte und die Dauer (1 Jahr, sofern du keine kürzere Dauer wählst). Drück dann auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jede Anfrage wird protokolliert, auch abgelehnte. Anfragen einer Verbindung, deren Zugriff abgelaufen oder deaktiviert ist, werden abgelehnt, bis du die Verbindung änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie dieser Daten gewährt niemandem Zugriff.
