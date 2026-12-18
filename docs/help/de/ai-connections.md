---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: be2feed328b90f76
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung liest, einschließlich zugehöriger Nachrichten, müssen vom Work- oder Personal-Zugriff der Verbindung abgedeckt sein.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit geklärt wurde. Frag nach einer Person, und die KI sieht die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht basiert, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine geteilte Aufgabenseite und deine Fleet zeigen sie ebenfalls als erledigt an, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie erledigt markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie eine nach der anderen in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe geschieht.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Erledigt-Markieren einer Aufgabe rückgängig machst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Machst du das Zurückstellen rückgängig, wird sie wieder hervorgeholt. Beim Umbenennen wird der alte Titel wiederhergestellt, beim Verschieben wird die Aufgabe zurückverschoben. Wenn du das Erledigt-Markieren eines Versprechens rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie oder teilt sie. Gespeicherte Angaben werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als Angaben der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** und **Apps** bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Diese Option ist bei allen neuen und bestehenden Verbindungen deaktiviert. Zum Senden im Chat brauchst du außerdem **Lesen und Bearbeiten** und **Nachrichten**.

Bitte die KI, die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und aller zitierten Antworten. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die E-Mail nicht vollständig angezeigt werden kann, prüf sie noch einmal oder nutze **Senden** in The Machine.

Die E-Mail wartet mindestens 30 Sekunden. Bis der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden einreihen.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst das Senden auch bei deaktivierten Benachrichtigungen einschalten. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und die von ihr gemeldeten Worte. Diese Worte bleiben unter „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine überprüft nicht unabhängig, ob die Worte von dir stammen. Aktiviere diese Option also nur für eine KI, der du zutraust, deinen Anweisungen zu folgen.

## Kontext hinzufügen oder Arbeit übergeben

Sag „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu“. Mit **Lesen und Bearbeiten** kann die KI pro offener Aufgabe bis zu fünf private Notizen mit jeweils bis zu 1.500 Zeichen einschließlich Links speichern. Deine Notiz erscheint im Aufgaben-Chat unter dem Namen der KI. Deine Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet die Links nicht, beginnt nicht mit der Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz zurücknehmen.

Eine KI-Verbindung kann die Notizen lesen, die sie selbst gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Job eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn ein Job nicht gestartet oder keine Antwort annehmen kann, verweist dich die KI auf die Aufgabe oder auf „Einstellungen“.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Coding-Job läuft, wie die letzte Vorbereitung verlief oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle oder Tool-Eingaben sieht sie nicht. Für Details, die sie nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zu einem Coding-Lauf erhält eine KI nur, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie weiterhin verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung wie in The Machine angezeigt.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Einschränkungen und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der Kurzliste steht **Für dich** an erster Stelle. Wenn Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zahlen zeigen, wie viele es gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option **Hier anzeigen** in deiner Chat-App kehrst du zur Kurzliste zurück. Frag die KI nach **Später**, **Erledigt** oder weiteren Aufgaben, wenn sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du die Aufgabe stoppen, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, aktualisiert sie auch diese. Mit „Rückgängig“ wird beides wiederhergestellt.

Der E-Mail-Entwurf behält den Gruß am Ende und deinen Vornamen bei. Dein eingerichteter Signaturblock wird beim Versand separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort geöffnet hast. Hast du nur eine einzelne Aufgabe geöffnet, bleibt sie offen und zeigt ihren aktuellen Status an. **Rückgängig** wird angezeigt, wenn die Option verfügbar ist. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT drück bei einer fertigen E-Mail auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die Wartezeit von 10 Sekunden bestätigt. Falls die Antwort verloren geht, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf erhält erst dann den Status **Gesendet**, wenn der Versand bestätigt wurde. Ein Versand kann eine Aufgabe offen lassen. Eine Aufgabe als erledigt zu markieren, sendet ihren Entwurf nicht. Ein neuer Entwurf derselben Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, nutze **Erneut prüfen**. Die Karte zeigt den Grund für einen fehlgeschlagenen Versand nur bei der Verbindung an, über die gesendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch passende Regeln und Fakten unter **Lernen** nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachlesen, was du einer Person in letzter Zeit geschrieben hast, damit ein Entwurf an sie nach dir klingt.

Die KI kann Regeln und Fakten nach Bedeutung oder genauen Wörtern suchen, einschließlich kurzer Begriffe und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was du im Chat festlegst. Eine Tatsache wird sofort gespeichert. Unter **Aktivität** kannst du sie mit **Rückgängig** zurücknehmen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Regel ändert nie, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch offenen Angaben, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse als Empfänger wird zuerst an die KI zurückgegeben, damit sie ihn korrigiert. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für alle Machines, `https://mcp.themachine.computer/mcp`, sowie **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Das ist für beide Wege erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine mit einem hybriden quantensicheren Schlüsselaustausch (X25519 + ML-KEM-768) ihre Kopplungs-Anmeldedaten. Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann ungefähr deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet zu diesem Zeitpunkt nicht, dass du noch nichts zu tun hast.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und kann dir sagen, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und mit wem du dich triffst. Oder sag „Lies mir meine Zusammenfassung vor“, um dir eine kurze gesprochene Version deiner morgendlichen Zusammenfassung anzuhören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte sie um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Jede Änderung musst du in The Machine prüfen und bestätigen.

Der Skill von The Machine erklärt Claude, wann deine Machine verwendet werden soll: zuerst die Zusammenfassung, dann deine Regeln und deine Schreibweise, bevor etwas entworfen wird. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Anpassen“ und „Connectors“, drück auf + und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drück auf „Weiter“ und dann auf „Hinzufügen“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Plugin installieren“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine außerhalb des Network kannst du stattdessen einen benutzerdefinierten MCP-Server in ChatGPT hinzufügen: Öffne chatgpt.com/plugins, drück auf + und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite, auf der du deine Machine startest, fest, was Claude oder ChatGPT tun darf. Danach fragt die App nicht noch einmal. Mit der privaten Adresse gelangt die KI direkt zu deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, wird die Seite deines Dashboards geöffnet. Dein Browser muss deshalb mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf einem Mac oder unter Windows noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie an, woher die Anfrage kam. Verbinde die KI nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wählst du aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähle dann die Dauer: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI wählst du Zugriff, Sichtbarkeit, **Nachrichten** und Dauer erneut aus. Eine neue KI übernimmt diese Einstellungen nie von einer anderen. Ihre erste Zusammenfassung berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Aufgaben im Hintergrund laufen mit dem Modell unter **Einstellungen** und **Modell** weiter, auch wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif kündigst, den dieses Modell nutzt, werden Hintergrundaufgaben angehalten, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert ihren Inhalt nie.

Mit deiner privaten Adresse ist alles durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält mit dem von dir gewählten Zugriff Zutritt. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus dem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst den Rest. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze anderer Teammitglieder aus dem Team Graph werden nie an eine externe KI übermittelt.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einem PDF- oder Office-Anhang einer E-Mail erhält die KI die für ihre Frage relevanten Abschnitte samt Seitenzahl, Überschrift, Zellen oder Folie, aus denen sie stammen. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch bei deaktivierten Nachrichten lesen. **Nachrichten** ist zunächst deaktiviert. Du kannst die Option auf der Seite aktivieren, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. **Nachrichten** ermöglicht der KI das Lesen. Zum Senden eines freigegebenen Entwurfs ist die separate Option **Senden, wenn ich es sage** erforderlich.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, innerhalb eines Zeitraums oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Genaue Treffer werden vor weniger passenden angezeigt. Die KI kann Nachrichten auch nach ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle diese Verbindungen in den von dir angegebenen Kanälen. Gib die Konto-ID an, um nur ein Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, wenn die App diese bereitstellt.

Die Suche gibt an, wo gesucht wurde und wie weit zurück Nachrichten aus dem Konto gelesen wurden, sofern das bekannt ist. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie ausdrücklich einbezogen hast.

Zu den Besprechungsnotizen zählen Notizen, die du zu einer Besprechung hinzugefügt hast, solche, die The Machine verfasst hat, sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, gilt als Notiz. Ein Transkript wird nie weitergegeben, ebenso wenig Notizen zu einer Besprechung, die die KI nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Inhalte werden nie weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Auch ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads, aber niemals mit deren Text. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen aus einer Nachricht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei wird nichts an deinem Graph geändert und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing zu einem Termin morgen oder ein morgen fälliges Versprechen. Jeder Auslöser ist deaktiviert, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Inhalte von früher.

Die KI kann trotzdem nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Auslöser oder die KI deaktivierst, wird sie sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede KI zu sehen, die sich verbunden hat, jeweils einmalig mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung. **Nachrichten** lässt sich direkt dort ein- und ausschalten. Drück auf **Ändern**, um Zugriff, Bereich oder Dauer zu ändern. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wenn du den Zugriff auf **Aus** setzt, werden auch alle Anmeldungen beendet. Die KI muss sich nach dem erneuten Aktivieren wieder anmelden. Ein Schlüssel funktioniert weiter, sobald er wieder aktiviert ist.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mehr mit deinen Daten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. **Jetzt ausschalten** hält die Verbindung an und beendet alle Anmeldungen, behält aber den Verlauf bei. Mit **Entfernen** werden die Verbindung und ihr Verlauf gelöscht.

Unter **Aktivität** werden die Details jeder Anfrage 90 Tage lang aufbewahrt. Eine einfache Zeile pro Anfrage bleibt dauerhaft erhalten, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und damaliger Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, es sei denn, die vorherige Freigabe war deaktiviert, abgelaufen oder erlaubte weniger Zugriff. Dann wird diese Anmeldung beendet. Eine von dir verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib ihm unter **Schlüssel hinzufügen** einen Namen, wähle den Zugriff und die Dauer (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten reicht daher nicht aus, um etwas zu öffnen.
