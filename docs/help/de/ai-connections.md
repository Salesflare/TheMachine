---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 41d7e3dd9e77d005
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen Skill namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung liest, einschließlich verwandter Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungszeilen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten geschrieben hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen kann, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit der Bitte: „Markier die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag: „Gehen wir meine Aufgaben durch“, um sie nacheinander in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt, wenn du die KI bittest, eine Aufgabe **Zurückzustellen**, als **Nicht nötig** zu markieren, **Umbenennen** oder zwischen Work und Personal zu **Verschieben**, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** angezeigt und lässt sich mit **Rückgängig** zurücknehmen. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, genauso wie mit **Rückgängig** in der App. Wenn du eine Zurückstellung rückgängig machst, wird die Aufgabe wieder eingeblendet. Bei einer Umbenennung wird der alte Titel wiederhergestellt, bei einer Verschiebung wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet auf deine Freigabe. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine versandfertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** die **Apps**, wähle die verbundene KI aus und öffne **Ändern**. Aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist die Option ausgeschaltet. Für den Versand im Chat müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat: „Sende sie.“ Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder nicht vollständig angezeigt werden kann, prüf die E-Mail noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto aus an dieselben Empfänger auf genau diese E-Mail geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Versand vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob die Zustellung bestätigt wurde.

Unter **Aktivität** werden die Aufgabe, die KI und die von ihr gemeldeten Worte angezeigt. Diese Worte bleiben in „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine prüft nicht unabhängig, ob die Worte von dir stammen. Aktiviere diese Option daher nur für eine KI, der du zutraust, deinen Anweisungen zu folgen.

## Ihre Fragen beantworten

Wenn bei einer Aufgabe eine Antwort fehlt, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann die KI deine Antworten gesammelt weitergeben, und The Machine setzt die Arbeit an derselben Aufgabe fort. Wenn sich eine Frage geändert hat, prüft deine KI noch einmal nach. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz startet die Arbeit nicht erneut.

## Kontext hinzufügen oder Arbeit übergeben

Sag: „Füge diesen Link und meine Notizen zur Aufgabe für die Planung hinzu.“ Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede Notiz darf einschließlich Links bis zu 1.500 Zeichen lang sein. Deine Notiz erscheint im Chat der Aufgabe unter dem Namen der KI. The Machine liest sie bei der nächsten Vorbereitung dieser Aufgabe. Sie öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du sie zurücknehmen.

Bitte die KI, einen Screenshot oder eine Datei zusammen mit der Notiz zu speichern. Wenn die KI die Datei nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB aus. Jeder Upload belegt eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. Mit **Datei entfernen** bleibt der Notiztext erhalten. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehende E-Mails aufgenommen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht die KI Zugriff auf Work und Personal sowie die aktivierte Option **Nachrichten**. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag: „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Beschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn eine Aufgabe eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn eine Aufgabe nicht starten oder keine Antwort entgegennehmen kann, verweist die KI auf die Aufgabe oder auf die Einstellungen.

Frag: „Was ist bei dieser Aufgabe passiert?“, um nachzusehen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand geklappt hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Tool-Eingaben sieht sie nicht. Bei Details, die sie nicht lesen kann, verweist sie möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmiervorgang erhält eine KI nur, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Einschränkungen und jede Änderung wird unter **Aktivität** angezeigt und kann mit **Rückgängig** zurückgenommen werden.

In der Kurzliste steht **Für dich** ganz oben. Wenn Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um alle weiteren wartenden Aufgaben im Ergebnis zu sehen. Die Anzahl zeigt, wie viele Aufgaben es gibt, auch wenn die KI um weniger gebeten hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, falls sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du die Aufgabe stoppen, solange sie noch bearbeitet wird.

Bei einem versandfertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen an. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, aktualisiert The Machine auch sie. Mit „Rückgängig“ werden beide Änderungen zurückgenommen.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen bei. Beim Versand wird dein eingerichteter Signaturblock separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal durch, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort geöffnet hast. Wenn du nur eine Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, wenn die Aktion rückgängig gemacht werden kann. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT drück bei einem versandfertigen E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf erhält erst dann den Status **Gesendet**, wenn der Versand bestätigt wurde. Ein Versand kann eine Aufgabe offen lassen, und wenn du eine Aufgabe als erledigt markierst, wird ihr Entwurf nicht versendet. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, verwende **Erneut prüfen**. Nur auf der Verbindung, über die versendet wurde, zeigt die Karte einen privaten Grund für einen fehlgeschlagenen Versand an.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI über dich lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Beschreibung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald die KI weiß, worum du gebeten hast, kann sie eine Beschreibung nur zu diesem Thema abrufen. Unter **Lernen** kann sie auch passende Regeln und Fakten nachschlagen und lesen, wie du in den verschiedenen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du jemandem in letzter Zeit geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder anhand genauer Wörter suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** zurückgenommen werden. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Regel ändert niemals, wie du schreibst.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas ausgefüllt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfragt, erhältst du nur einen davon.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt. Im Terminal macht `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App unter „Organisationseinstellungen“ hinzu.

Du hast deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bereits gelesen wurden und wann deine ersten Aufgaben ungefähr bereitstehen. Eine dann noch leere Liste bedeutet nicht, dass du noch nichts zu tun hast.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI Bescheid und kann dir zeigen, wo du sie unter **Verbindungen** verbinden kannst. Sie erwähnt das höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag: „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Der Skill von The Machine sagt Claude, wann deine Machine verwendet werden soll: zuerst das Briefing, dann deine Regeln und dein Sprachstil, bevor etwas entworfen wird. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Anpassen“ und „Connectors“, drück auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenn ihn The Machine, füge die Adresse ein, drück auf „Weiter“ und dann auf „Hinzufügen“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4), dann auf „Plugin installieren“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenn ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Als Plugin erstellen“. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl die passende aus und bestätige sie dann auf der eigenen Seite deiner Machine. Wenn du neu bist, wählst du auf derselben Seite, auf der du deine Machine startest, aus, was Claude oder ChatGPT tun darf. Die KI fragt danach nicht noch einmal. Bei einer privaten Adresse wird die KI direkt mit deiner Machine verbunden.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, wird die Seite deines Dashboards geöffnet. Der Browser muss daher mit deinem Tailscale-Netzwerk verbunden sein. Um die KI in einem beliebigen Browser zu bestätigen, führ auf dem Computer, auf dem deine Machine läuft, `assistant passkey` aus und füge einen Passkey hinzu. Bei **Verbinden** wird dann dieser Passkey abgefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben bestehen. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage stammt. Bestätige sie nur, wenn du sie gerade selbst gestartet hast.

Wähl aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähl aus, was sie sehen darf. Andernfalls sieht sie beides. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigegeben hast.

Für jede KI wählst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundarbeiten laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie werden also fortgesetzt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundarbeiten pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Mit deiner privaten Adresse werden alle Daten bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Arbeitskontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Einträge von Teammitgliedern aus dem Team Graph werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im E-Mail-Anhang erhält die KI die relevanten Teile, die ihre Frage beantworten, sowie die zugehörige Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie entsprechend.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist ausgeschaltet, bis du die Option aktivierst, entweder auf der Seite zum Verbinden oder später unter **Einstellungen** und **Apps**. Mit **Nachrichten** kann die KI Inhalte lesen. Um einen freigegebenen Entwurf zu senden, musst du zusätzlich **Senden, wenn ich es sage** aktivieren.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht mit den Antworten in ihrer Nähe und kann frühere oder spätere Nachrichten sowie den restlichen Inhalt einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder der Seite einer Person oder eines Unternehmens folgen. Bei jedem Zugriff werden deine aktuellen Einstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung umfasst, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setz Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Genaue Treffer erscheinen zuerst. Die KI kann Nachrichten auch nach ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, durchsucht die Suche alle davon in den von dir angegebenen Kanälen. Gib die Konto-ID an, um nur ein Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität erkannt, wenn die App diese bereitstellt.

Die Suche zeigt an, wo sie gesucht hat und wie weit zurück das Konto gelesen wurde, sofern diese Information vorliegt. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram blendet Bots und Kanäle aus. Stummgeschaltete oder archivierte Chats werden nur gelesen, wenn du sie ausdrücklich eingeschlossen hast.

Zu den Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, Notizen von The Machine und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Inhalte, die du unter **Notizen** einfügst, zählen ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Zugriff wird unter **Aktivität** angezeigt. Dort steht, wie viele Nachrichten und welche Threads gelesen wurden, aber niemals deren Inhalt. Deine Machine übergibt den Nachrichtentext als Daten, damit die KI Anweisungen im Nachrichtentext nicht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei ändert sich nichts in deinem Graph, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: zum Beispiel, wenn eine neue Aufgabe ansteht, ein Briefing für eine morgige Besprechung fällig ist oder ein Versprechen morgen fällig wird. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung. Sie bekommt keine Informationen, die sie nicht ohnehin schon lesen könnte, und niemals Informationen von früher.

Die KI kann weiterhin nichts versenden. Ihre Änderungen werden unter **Aktivität** angezeigt und können mit **Rückgängig** zurückgenommen werden. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Jede wird einmal aufgeführt, zusammen mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung. **Nachrichten** kannst du dort direkt ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** setzt, werden alle Anmeldungen beendet. Wenn du ihn wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald du ihn wieder aktivierst.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge gleichzeitig angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden deine Daten in diesen Antworten nicht weitergegeben. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die KI: Alle Anmeldungen werden beendet, aber der Verlauf bleibt erhalten. Mit **Entfernen** entfernst du die KI samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine knappe Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: wann der Aufruf erfolgte, welche Verbindung verwendet wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und der dafür geltende Zugriff. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits an anderer Stelle angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden. War die vorherige Freigabe jedoch ausgeschaltet, abgelaufen oder weniger weitreichend, wird diese Anmeldung beendet. Eine verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plugin meldet sich auf einer eigenen Seite an, auf der nur nach der Dauer gefragt wird. Er kann nichts lesen. Drück danach bei der Verbindung auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann als Notizen importiert, die nur du sehen kannst. Sie helfen dir, den Verlauf nachzuvollziehen, erstellen oder schließen aber niemals Aufgaben und zählen nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine ausgeschaltet sind oder du dort einen Chat gelöscht hast, sendet dieser Computer sie nicht.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähl den Zugriff und die Dauer aus (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopier den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie der Daten kann daher nichts öffnen.
