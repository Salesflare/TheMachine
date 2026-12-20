---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 0927f27de21d7e5f
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich zusammengehöriger Nachrichten, müssen vom Work- oder Personal-Zugriff der Verbindung abgedeckt sein.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person, und die KI sieht die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten geschrieben hat, zum Beispiel wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder der Zusammenfassung einer Person eine Zeile hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe als erledigt an, so wie wenn du sie selbst als erledigt markierst. An der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie der Reihe nach in der Reihenfolge von **Für dich** zu bearbeiten, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt, wenn du darum bittest: **Zurückstellen**, **Nicht nötig**, **Umbenennen** und zwischen Work und Personal **Verschieben**, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. Für Routinen muss eine Verbindung sowohl Work als auch Personal sehen können. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wieder eingeblendet, beim Umbenennen erhält sie ihren alten Titel zurück und beim Verschieben wird sie zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. Bei „Nicht nötig“ kannst du die Aktion 5 Minuten lang rückgängig machen, wie in der App.

Wie in der App werden Änderungen nicht rückgängig gemacht, die eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie nicht und gibt sie nicht weiter. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** die **Apps**, wähle bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei jeder neuen und bestehenden Verbindung ist die Option deaktiviert. Um aus dem Chat zu senden, müssen auch **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die gesamte E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitierter Antwort. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder nicht vollständig angezeigt werden kann, prüfe die E-Mail noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto an dieselben Empfänger auf genau diese E-Mail geantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI die Berechtigung zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Senden vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung verlinkt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst das Senden auch aktivieren, wenn Benachrichtigungen deaktiviert sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und den Wortlaut, den sie gemeldet hat. Der Wortlaut bleibt unter „Aktivität“ und in der vollständigen Sicherung gespeichert. The Machine prüft nicht selbstständig, ob die Worte von dir stammen. Aktiviere diese Option deshalb nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gesammelt zurückgeben, und The Machine macht mit derselben Aufgabe weiter. Wenn sich eine Frage geändert hat, prüft die KI erneut. Antworten geben niemals etwas frei, das gesendet wird. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI pro offener Aufgabe bis zu fünf private Notizen speichern, jeweils bis zu 1.500 Zeichen einschließlich Links. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Die KI öffnet dadurch keine Links, beginnt nicht mit der Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei mit der Notiz zu speichern. Wenn sie die Datei nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit höchstens 5 MB oder eine PDF-, Text- oder Office-Datei mit höchstens 10 MB aus. Jeder Upload zählt als eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. **Datei entfernen** lässt den Text der Notiz stehen. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehende E-Mails übernommen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele weitere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn eine Aufgabe eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn eine Aufgabe nicht starten oder eine Antwort nicht entgegennehmen kann, verweist dich die KI auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung ausgegangen ist oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Eingaben von Tools sieht sie nicht. Wenn sie Details nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmiervorgang erhält eine KI nur, wenn sie alle Quelldaten der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der Kurzliste steht **Für dich** an erster Stelle. Wenn noch Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Tippe auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis zu sehen. Die Anzahl zeigt, wie viele Aufgaben es gibt, auch wenn die KI weniger davon angefordert hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, falls das Ergebnis sie nicht enthält.

**Ausführen** startet die Aufgabe wie die Schaltfläche in The Machine. Die Vorbereitung wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du die Aufgabe stoppen, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit „Rückgängig“ werden beide Änderungen aufgehoben.

Der E-Mail-Entwurf behält den Gruß und deinen Vornamen. Beim Senden wird dein eingerichteter Signaturblock separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal durch, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine Aufgabe geöffnet hast, bleibt sie offen und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, sofern die Option verfügbar ist. Die Karte sucht nach Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einer fertigen E-Mail auf **Senden**. Wenn du über eine Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit bleibt, den Versand rückgängig zu machen.

Der Entwurf zeigt erst dann **Gesendet** an, wenn der Versand bestätigt wurde. Eine E-Mail kann gesendet werden, obwohl die Aufgabe noch offen ist. Eine Aufgabe als erledigt zu markieren, sendet ihren Entwurf nicht. Ein neuer Entwurf zur selben Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, verwende **Erneut prüfen**. Nur die Verbindung, über die gesendet wurde, sieht in der Karte den privaten Grund für einen fehlgeschlagenen Versand.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** relevante Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach Bedeutung oder exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** entfernt werden. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf mit noch offenen Feldern, einer darin erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse geht erst einmal zur KI zurück, damit sie ihn korrigiert. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur einen davon.

## Verbindung einrichten

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **Nutze The Machine in deiner KI.**, darunter **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, sowie **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück bei einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden benötigen diesen Schritt. In einem Terminal macht `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungszugangsdaten mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend selbstständig ihre sichere Adresse ein. Das dauert einige Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory). Drück auf Add und verbinde dann The Machine unter Connectors. Bei Team und Enterprise fügt ein Inhaber die App unter Organization settings hinzu.

Für Le Chat drück auf **In Le Chat hinzufügen**. Dadurch wird die Adresse der offiziellen App kopiert und Le Chats Connectors geöffnet. Drück auf New connector und dann auf Add custom connector. Füge die Adresse unter Server ein, nenne den Connector The Machine und drück auf Add connector. Le Chat fordert dich anschließend auf, dich anzumelden.

Mit „In Claude hinzufügen“ werden auch die Skills von The Machine hinzugefügt. Sie erklären Claude, wann es deine Machine verwenden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor etwas entworfen wird.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchsehen bisher gelesen wurden und wann deine ersten Aufgaben ungefähr verfügbar sind. Eine leere Liste bedeutet also nicht unbedingt, dass du noch nichts zu tun hast.

Wenn deine E-Mails oder dein Kalender noch nicht verbunden sind, weiß die KI das und kann dir sagen, wo du sie unter **Verbindungen** verbindest. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst. Oder sag „Lies mir meine Zusammenfassung vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Änderungen prüfst und bestätigst du in The Machine.

Um stattdessen in Claude eine Adresse zu verwenden, öffne Customize und dann Connectors. Drück auf + Add und dann auf Add custom connector. Nenne den Connector The Machine, füge die Adresse ein und drück auf Continue und dann auf Add. Ein benutzerdefinierter Connector enthält keine Skills: Drück unter **Oder per Adresse hinzufügen** auf **Skill herunterladen**. Öffne dann in Claude Customize und Skills und lade den Skill hoch.

Öffne am Computer **Claude Code, Codex, VS Code**. Kopiere für Claude Code oder Codex den Befehl, führe ihn in einem Terminal aus und melde dich im Browser an. Drück für VS Code auf **In VS Code hinzufügen** und dann dort auf Install.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf Install plugin. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf Create as a plugin. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Bist du neu? Auf derselben Seite, auf der du deine Machine startest, wählst du aus, was Claude oder ChatGPT tun darf. Die Frage wird nicht erneut gestellt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), wie Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** am Ende von **Einstellungen**, **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du bei einer Machine auf deinem eigenen Computer eine KI freigibst, wird die Seite deines Dashboards geöffnet. Der Browser muss daher mit deinem Tailscale-Netzwerk verbunden sein. Um die Freigabe in einem beliebigen Browser zu bestätigen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf dem Mac und unter Windows wurde das noch nicht getestet.

Deine Machine zeigt dir, welche KI eine Verbindung anfragt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wählst du aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst deine KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du bei einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI wählst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Zusammenfassung berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen**, **Modell**. Sie werden also fortgesetzt, wenn du unter **Einstellungen**, **Apps** eine KI entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Lösung: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert deren Inhalt niemals.

Bei deiner privaten Adresse ist alles bis zu deiner Machine Ende-zu-Ende-verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält mit dem von dir gewählten Zugriff Zutritt. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, Personen und Unternehmen aus dem Arbeitsbereich, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, bis du **Nachrichten** aktivierst. Andernfalls sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze anderer Teammitglieder im Team Graph werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, einschließlich der Seiten, Überschriften, Zellen oder Folien, aus denen sie stammen. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie entsprechend.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist deaktiviert, bis du die Option auf der Seite aktivierst, auf der du die KI verbindest, oder später unter **Einstellungen**, **Apps**. Mit **Nachrichten** kann die KI lesen. Um einen freigegebenen Entwurf zu senden, muss zusätzlich **Senden, wenn ich es sage** aktiviert sein.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht zusammen mit den Antworten in der Nähe und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder von der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesezugriff werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kleineren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie gemeinsam vorkommen müssen. Exakte Treffer werden zuerst angezeigt. Die KI kann außerdem Nachrichten nach ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, durchsucht die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, wenn du nur ein Konto durchsuchen möchtest. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

Die Suche zeigt, wo sie gesucht hat und wie weit Nachrichten des Kontos zurückreichen, sofern das bekannt ist. Handy-Benachrichtigungen werden nicht durchsucht. In Telegram werden Bots und Kanäle ausgelassen. Stummgeschaltete oder archivierte Chats werden nur gelesen, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, Notizen von The Machine und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben, ebenso wenig wie Notizen zu einer Besprechung, die die KI nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in Nachrichten nicht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drück bei einer Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt oder nicht nötig zu markieren, sie zurückzustellen oder umzubenennen, muss nicht bestätigt werden. Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** wird die Aktion rückgängig gemacht.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert, zum Beispiel wenn eine neue Aufgabe angelegt wird, eine Besprechung für morgen ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist deaktiviert, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen könnte, und niemals Inhalte von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI deaktivierst, wird die Verarbeitung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede verbundene KI mit ihrem Zugriff, Bereich, Ablaufdatum und Zeitpunkt der letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Gültigkeitsdauer zu ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden alle Anmeldungen beendet. Die KI muss sich erneut anmelden, nachdem du den Zugriff wieder aktiviert hast. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder aktivierst.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge gleichzeitig angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht weitergegeben. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe angezeigt, auch abgelehnte. Mit **Jetzt ausschalten** wird die Verbindung pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung mitsamt ihrem Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und gewährter Zugriff. Gespeichert wird nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits an anderer Stelle angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, außer die frühere Freigabe war deaktiviert, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird diese Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Der Uploader für Programmier-Chats aus dem Claude-Plugin meldet sich auf einer eigenen Seite an. Dort wird nur nach der gewünschten Dauer gefragt. Der Uploader kann nichts lesen. Drück danach bei ihm auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann als Notizen importiert, die nur du sehen kannst. So kannst du später nachsehen, sie erstellen oder schließen aber niemals Aufgaben und zählen auch nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine deaktiviert sind oder du dort einen Chat gelöscht hast, sendet dieser Computer sie nicht.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib dem Schlüssel unter **Schlüssel hinzufügen** einen Namen, wähle den Zugriff und die Dauer (standardmäßig 1 Jahr, falls du nichts Kürzeres auswählst) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Verbindungen, die abgelaufen oder deaktiviert sind, werden abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten reicht deshalb nicht aus, um etwas zu öffnen.
