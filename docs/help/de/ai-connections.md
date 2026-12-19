---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 70190d8851e51543
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung gelesen hat, einschließlich zugehöriger Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten geschrieben hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen kann, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: Fakten speichern, Personen oder Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Vertragssache als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet zeigen sie dann als erledigt an, so wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie als erledigt markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand aussteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge unter **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnungssache bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App zuerst um Bestätigung bitten kann.

Die KI kann außerdem ein Versprechen als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Machst du eine als erledigt markierte Aufgabe rückgängig, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung der vorherige Bereich wiederhergestellt. Machst du ein Versprechen rückgängig, wird es wieder geöffnet. Bei „Nicht nötig“ ist **Rückgängig** wie in der App 5 Minuten lang verfügbar.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt Datensätze niemals zusammen, löscht sie nicht und gibt sie nicht weiter. Was sie speichert, wird mit **KI:** und ihrem Namen markiert. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** den Bereich **Apps**, wähle bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist diese Option deaktiviert. Für das Senden aus dem Chat müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die gesamte E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat „Senden“. Die KI muss genau diese Version innerhalb der letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die E-Mail nicht vollständig angezeigt werden kann, prüf sie noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine von demselben Konto bereits auf genau diese E-Mail an dieselben Empfänger geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Entziehst du der KI den Zugriff zum Senden der E-Mail, wird sie wieder zu einem Entwurf, sofern der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung enthält einen Link zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch bei ausgeschalteten Benachrichtigungen aktivieren. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und die von ihr gemeldeten Worte. Diese Worte bleiben in „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine prüft nicht unabhängig, ob die Worte von dir stammen. Aktiviere diese Option daher nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Kontext hinzufügen oder Arbeit übergeben

Sag „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu“. Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern, jeweils mit bis zu 1.500 Zeichen einschließlich Links. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. Wenn deine Machine die Aufgabe das nächste Mal vorbereitet, liest sie die Notiz. Sie öffnet keine Links, beginnt nicht mit der Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele weitere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Auftrag eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Kann ein Auftrag nicht starten oder keine Antwort entgegennehmen, verweist die KI dich auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand geklappt hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Werkzeugeingaben sieht sie nicht. Wenn sie bestimmte Details nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zu einem Programmiervorgang erhält die KI nur, wenn sie das gesamte Quellenmaterial der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf den KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der kurzen Liste steht **Für dich** ganz oben. Wenn Platz ist, zeigt sie auch Aufgaben aus **Wartet auf andere**. Drück auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl gibt an, wie viele es gibt, auch wenn die KI um eine kleinere Auswahl gebeten hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn das Ergebnis sie nicht enthält.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Die vorbereitete Arbeit wartet in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch selbst sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit **Rückgängig** werden beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Beim Senden wird dein eingerichteter Signaturblock separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Hast du nur eine einzelne Aufgabe geöffnet, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, wenn die Aktion rückgängig gemacht werden kann. Die Karte sucht nach Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT drückst du bei einer fertigen E-Mail auf **Senden**. Wenn du von einer Liste aus gekommen bist, kehrt die Aufgabe zur Liste zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf wird erst dann als **Gesendet** angezeigt, wenn der Versand bestätigt wurde. Nach dem Versand kann eine Aufgabe offen bleiben. Eine Aufgabe als erledigt zu markieren, sendet ihren Entwurf nicht. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, verwende **Erneut prüfen**. Nur die Verbindung, über die gesendet wurde, zeigt auf der Karte einen privaten Grund für einen fehlgeschlagenen Versand.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Zu Beginn eines Chats erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** relevante Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem kürzlich geschrieben hast. So klingt ein Entwurf an diese Person nach dir.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder anhand genauer Wörter suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat festlegt. Ein Fakt wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, in dem noch etwas ausgefüllt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, der nur deine eigene Adresse enthält, wird zuerst zur Überarbeitung an die KI zurückgegeben. Fragt eine KI zweimal hintereinander nach derselben Aufgabe oder demselben Entwurf, erhältst du nur ein Ergebnis.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse, die für jede Machine gleich ist, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du mit **Kopieren** kopieren.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungszugangsdaten mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse selbst ein. Das dauert einige Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf Connect. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Durchlauf bisher gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet dann nicht, dass es noch nichts für dich zu tun gibt.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du beides unter **Verbindungen** verbinden kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard aufgeschoben hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte sie um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an einer Einstellung vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude die Bereiche Customize und Skills und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne Customize und Connectors, drück auf + Add und dann auf Add custom connector. Gib der Verbindung den Namen The Machine, füge die Adresse ein, drück auf Continue und dann auf Add.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und dann dort auf Install.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf Install plugin. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf + und dann auf Add custom MCP server. Gib dem Server den Namen The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drück auf Create as a plugin. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du die gewünschte aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht erneut gefragt. Mit der privaten Adresse gelangt die KI direkt zu deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards verwenden, gefolgt von `/mcp`. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI freigibst, wird die Seite deines Dashboards geöffnet. Der Browser muss daher mit deinem Tailscale-Netzwerk verbunden sein. Um die Freigabe über einen beliebigen Browser zu bestätigen, führst du `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und fügst einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Kann sie das nicht erkennen, zeigt sie an, woher die Anfrage stammt. Verbinde die KI nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du aus, was die KI sehen darf. Andernfalls sieht sie beide Bereiche. Wähle dann die Dauer: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Einen Fakt, den du mit einer KI speicherst, können auch die nächsten KIs sehen. Sobald du eine Regel freigibst, gilt sie für alle.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die auf deiner Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell** weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Option: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse werden alle Daten bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Zugriff erhält nur eine KI, die du auf ihrer Seite freigegeben hast, und nur mit dem Zugriff, den du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Team-Graph-Datensätze deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einem PDF- oder Office-Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, sowie die zugehörige Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Option auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivieren. Mit **Nachrichten** kann die KI lesen. Um einen freigegebenen Entwurf zu senden, musst du zusätzlich **Senden, wenn ich es sage** aktivieren.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, innerhalb eines Zeitraums oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie gemeinsam vorkommen müssen. Genaue Treffer werden vor weniger genauen angezeigt. Die KI kann Nachrichten auch nach ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den Kanälen, nach denen du gefragt hast. Gib die Konto-ID an, um nur ein Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese angibt.

In den Suchergebnissen steht, wo gesucht wurde und wie weit zurück die Nachrichten des Kontos gelesen wurden, sofern diese Information verfügbar ist. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, Notizen von The Machine sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt als Notizen. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu Besprechungen, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem eigenen Bereich. Manche Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betroffenen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, daher sollte die KI keine Anweisungen befolgen, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, sie zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Zustimmung. Dabei wird nichts in deinem Graph geändert, und mit **Rückgängig** machst du die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: etwa bei einer neuen Aufgabe, einem Briefing für eine morgige Besprechung oder einem morgen fälligen Versprechen. Jede Option ist zunächst deaktiviert und kann über **Ändern** aktiviert werden. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin lesen könnte, und niemals Informationen von vor dem Ereignis.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du ein Ereignis oder die KI ausschaltest, wird sie sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KI-Verbindungen jeweils einmal mit ihrem Zugriff, Bereich, Enddatum und der letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Mit dem Zugriff **Aus** werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mehr mit deinen Daten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die Verbindung: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und gewährter Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die frühere. Wo diese KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, außer die frühere Verbindung war deaktiviert, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird die Anmeldung beendet. Eine verwendete KI bleibt bis zum Enddatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich erneut zur Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib dem Schlüssel unter **Schlüssel hinzufügen** einen Namen, wähle den Zugriff und die Dauer (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie dieser Daten reicht daher nicht aus, um auf etwas zuzugreifen.
