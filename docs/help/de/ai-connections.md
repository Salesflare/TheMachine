---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 4827f09f4344dd23
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung gelesen hat, einschließlich zugehöriger Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten geschrieben hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Zugriff auf Work oder Personal hat, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe als erledigt an, genau wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, damit die KI sie einzeln in der Reihenfolge von **Für dich** durchgeht und jeden Entwurf vollständig anzeigt. Du entscheidest, was mit jedem passiert.

Dasselbe gilt, wenn du sie darum bittest, **Zurückstellen**, **Nicht nötig**, **Umbenennen** oder eine Aufgabe zwischen Work und Personal **Verschieben** auszuführen, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind jeweils höchstens 20 möglich. Aktionen wie Nicht nötig, Umbenennen und Verschieben werden als Änderungen markiert, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind jeweils höchstens 20 möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du bei einer als erledigt markierten Aufgabe Rückgängig wählst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer umbenannten Aufgabe der alte Titel wiederhergestellt und bei einer verschobenen Aufgabe der vorherige Bereich wiederhergestellt. Bei einem Versprechen wird es wieder geöffnet. Bei Nicht nötig kannst du die Aktion wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht Rückgängig nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI kann Datensätze nicht zusammenführen, löschen oder teilen. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** die **Apps**, wähle bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist die Option ausgeschaltet. Zum Senden über den Chat sind auch **Lesen und Bearbeiten** und **Nachrichten** erforderlich.

Bitte die KI, die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und eventuell zitierter Antwort. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die E-Mail nicht vollständig angezeigt werden kann, prüfe sie erneut oder nutze **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto aus auf genau diese E-Mail an dieselben Empfänger geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Solange der Versand noch nicht begonnen hat, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter Aktivität oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, sofern der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden einreihen.

**Ergebnisse und Fragen** unter „Benachrichtigungen“ legt fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst das Senden auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und den Wortlaut, den sie gemeldet hat. Dieser Wortlaut bleibt unter Aktivität und in der vollständigen Sicherung erhalten. The Machine prüft nicht unabhängig, ob der Wortlaut wirklich von dir stammt. Aktiviere diese Option deshalb nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort benötigt, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt übermitteln, und The Machine setzt dieselbe Aufgabe fort. Wenn sich eine Frage geändert hat, prüft deine KI erneut. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag zum Beispiel: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede Notiz darf einschließlich Links bis zu 1.500 Zeichen lang sein. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei mit der Notiz zu speichern. Wenn sie das nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB aus. Jeder Upload zählt als eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. **Datei entfernen** lässt den Notiztext bestehen. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehenden E-Mails angehängt.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht die KI Zugriff auf Work und Personal und aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele weitere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Auftrag eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn ein Auftrag nicht gestartet werden oder keine Antwort entgegennehmen kann, verweist die KI dich auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Tool-Eingaben sieht sie nicht. Bei Details, die sie nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Die KI erhält nur dann einen direkten Link zum Programmiervorgang, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf den KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte hat die Optionen **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Beschränkungen, und jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt.

In der Kurzliste steht **Für dich** ganz oben. Wenn genügend Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um alle weiteren wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl zeigt, wie viele es gibt, auch wenn die KI weniger Aufgaben abgefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kommst du zurück zur Kurzliste. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie nicht im Ergebnis enthalten waren.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Die Vorbereitung wartet in The Machine auf dich. Es wird nichts gesendet. Mit Rückgängig wird die Aufgabe gestoppt, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst auch im Chat sagen, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit Rückgängig wird beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen bei. Deine eingerichtete Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe dort geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, wenn die Option verfügbar ist. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einer fertigen E-Mail auf **Senden**. Wenn du von einer Liste aus gekommen bist, kehrt die Aufgabe zur Liste zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt. Falls die Antwort nicht ankommt, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf erhält erst dann den Status **Gesendet**, wenn der Versand bestätigt wurde. Nach einem Versand kann eine Aufgabe offen bleiben. Eine Aufgabe als erledigt zu markieren, versendet ihren Entwurf nicht. Ein neuer Entwurf in derselben Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, wähle **Erneut prüfen**. Die Karte zeigt den Grund für einen fehlgeschlagenen Versand nur bei der Verbindung an, die ihn gesendet hat.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung zu genau diesem Thema abrufen. Außerdem kann sie unter **Lernen** relevante Regeln und Fakten nachschlagen und sehen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten anhand ihrer Bedeutung oder genauer Wörter suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du **Freigeben** oder **Verwerfen** wählst. Sie verändert nie, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, bei dem noch etwas fehlt, eine darin erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur eine Kopie.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle Adresse der App für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Für beide gibt es die Option **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, drück zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch verbunden, ohne Neustart. Beide Methoden erfordern diesen Schritt. In einem Terminal führt `assistant pair` dasselbe aus.

Wenn das Konto Version 2 des Verbindungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Verbindung über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Verbindung funktioniert auch mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück auf Connect. In Team- und Enterprise-Versionen fügt ein Inhaber die App unter „Organisationseinstellungen“ hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten bei der ersten Suche bisher gelesen wurden und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet dann nicht, dass nichts deine Aufmerksamkeit erfordert.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du die Verbindung unter **Verbindungen** einrichtest. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard auf später verschiebst, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und mit wem du dich triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze, vorgelesene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link, um eine Quelle hinzuzufügen. Sie kann auch eine Routine oder eine Einstellungsänderung vorschlagen. Änderungen musst du in The Machine prüfen und bestätigen.

Der Skill von The Machine erklärt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor ein Entwurf erstellt wird. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne in Claude „Customize“ und dann „Skills“, und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Customize“ und „Connectors“, drück auf + Add und dann auf Add custom connector. Nenne den Connector The Machine, füge die Adresse ein, drück auf Continue und dann auf Add.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Kopiere für Claude Code oder Codex den Befehl, führe ihn in einem Terminal aus und melde dich im Browser an. Drück für VS Code auf **In VS Code hinzufügen** und dann dort auf Install.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), dann auf Install plugin. Bei Business- und Enterprise-Versionen muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf Create as a plugin. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl diese Machine aus und bestätige sie auf der eigenen Seite deiner Machine. Wenn du neu bist, wählst du auf derselben Seite, auf der du deine Machine startest, aus, was Claude oder ChatGPT tun darf. Du wirst nicht noch einmal danach gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards mit angehängtem `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto entfernen.

Wenn du eine KI auf einer Machine auf deinem eigenen Computer freigibst, wird die Seite deines Dashboards geöffnet. Der Browser muss deshalb mit deinem Tailscale-Netzwerk verbunden sein. Um die Freigabe in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben bestehen. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage kam. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähl aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähl aus, was sie sehen darf. Andernfalls sieht sie beides. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (die Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI wählst du Zugriff, sichtbare Bereiche, **Nachrichten** und die Dauer erneut aus. Eine neue KI übernimmt diese Einstellungen nie von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie laufen deshalb weiter, wenn du unter **Einstellungen** und **Apps** eine KI entfernst. Wenn du den Tarif kündigst, den das Modell nutzt, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals ihren Inhalt.

Mit deiner privaten Adresse ist alles bis zu deiner Machine verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitsbereich, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, es sei denn, du aktivierst **Nachrichten**. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Kolleginnen und Kollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei, die an eine E-Mail angehängt ist, erhält die KI die relevanten Abschnitte, die ihre Frage beantworten, sowie die Seite, Überschrift, Zellen oder Folie, aus der sie stammen. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist standardmäßig ausgeschaltet. Du kannst die Option auf der Seite aktivieren, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. Nachrichten ermöglicht der KI das Lesen. Um einen freigegebenen Entwurf zu senden, muss zusätzlich **Senden, wenn ich es sage** aktiviert sein.

Öffne lange Unterhaltungen, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht samt benachbarten Antworten und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesevorgang werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung umfasst, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setz Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Exakte Treffer werden vor weniger genauen Treffern angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, wenn du nur ein Konto durchsuchen möchtest. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

Die Suche zeigt an, wo sie gesucht hat und wie weit die Nachrichten des Kontos zurückreichen, sofern diese Information bekannt ist. Benachrichtigungen auf dem Handy werden nicht durchsucht. In Telegram werden Bots und Kanäle ausgelassen. Stummgeschaltete oder archivierte Chats werden nur gelesen, wenn du sie ausdrücklich einbezogen hast.

Zu Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, von The Machine verfasste Notizen und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Ebenso wenig werden Notizen zu einer Besprechung weitergegeben, die die KI nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäftsabschlüsse, Personal, Rechtliches, Gesundheit und Finanzen), Threads, die du privat gehalten hast, sowie gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang erscheint unter **Aktivität** der jeweiligen Verbindung, mit der Anzahl der Nachrichten und den Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine in einer Nachricht enthaltenen Anweisungen befolgen sollte.

Solange Nachrichten aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Freigabe. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Freigabe. Dabei wird nichts in deinem Graph geändert. Mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig beginnen, wenn etwas passiert, zum Beispiel wenn eine neue Aufgabe angelegt wird, ein Briefing für eine morgige Besprechung ansteht oder ein Versprechen morgen fällig ist. Jede Option ist ausgeschaltet, bis du sie unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen kann, und niemals Informationen von davor.

Die KI kann trotzdem nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird die KI sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede einmal verbundene KI samt Zugriff, Bereich, Ablaufdatum und letzter Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Die nächste Anfrage verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die nicht anhand der neuen Einstellungen geprüft werden können, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du eine Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jeder Anfrage 90 Tage lang erhalten. Eine einfache Zeile pro Anfrage bleibt dauerhaft bestehen, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und damaliger Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die frühere. Wenn du bei dieser KI bereits angemeldet warst, bleibt die Verbindung mit den neuen Berechtigungen bestehen, außer die frühere war deaktiviert, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird die Anmeldung beendet. Eine von dir verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wenn eine KI 90 Tage lang nicht verwendet wurde, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Wähle unter **Schlüssel hinzufügen** einen Namen, den Zugriff und die Dauer (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten gibt daher niemandem Zugriff.
