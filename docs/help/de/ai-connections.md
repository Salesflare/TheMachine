---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, machine/fleet/pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e7903a9f3a54d172
---
## Was eine andere KI tun kann

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung liest, einschließlich zusammengehöriger Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn der zugehörige Thread mit einem Projekt unter **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du verfasst hast, sowie die Versprechen auf der Seite der Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI außerdem, was deine Machine aus deinen Nachrichten festgehalten hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Angaben, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du weißt, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand aussteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge unter **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Wenn du darum bittest, kann die KI auch **Zurückstellen**, **Nicht nötig**, **Umbenennen** und Aufgaben zwischen Work und Personal **Verschieben**, zum Beispiel mit „Stell die Rechnungsaufgabe bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. Aktionen mit „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App zuerst um deine Bestätigung bitten kann.

Die KI kann außerdem ein Versprechen als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** angezeigt und kann mit **Rückgängig** rückgängig gemacht werden. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Wenn du eine Zurückstellung rückgängig machst, wird die Aufgabe wieder eingeblendet. Bei einer Umbenennung wird der alte Titel wiederhergestellt, bei einer Verschiebung wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. Für „Nicht nötig“ hast du wie in der App 5 Minuten lang die Möglichkeit, die Aktion rückgängig zu machen.

Wie in der App lässt sich nicht rückgängig machen, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie nicht und teilt sie nicht. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne in **Einstellungen** unter **Apps** bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei jeder neuen und bestehenden Verbindung ist die Option deaktiviert. Zum Senden aus dem Chat brauchst du außerdem **Lesen und Bearbeiten** und **Nachrichten**.

Bitte die KI, dir die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und zitiertem Antworttext. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die E-Mail nicht vollständig angezeigt werden kann, prüfe sie noch einmal oder nutze **Senden** in The Machine.

Wenn deine Machine genau diese E-Mail bereits von demselben Konto an dieselben Empfänger beantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, solange der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Versand einreihen.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung verlinkt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch bei deaktivierten Benachrichtigungen aktivieren. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** werden die Aufgabe, die KI und die von ihr angegebenen Worte angezeigt. Diese Worte bleiben in „Aktivität“ und in der vollständigen Sicherung erhalten. The Machine prüft nicht unabhängig, ob die Worte tatsächlich von dir stammen. Aktiviere diese Option daher nur für eine KI, der du zutraust, deine Anweisungen zu befolgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten zusammen übermitteln. The Machine findet dann dieselbe Aufgabe wieder. Wenn sich eine Frage geändert hat, prüft deine KI noch einmal nach. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu“. Mit **Lesen und Bearbeiten** kann die KI pro offener Aufgabe bis zu fünf private Notizen speichern, jeweils mit bis zu 1.500 Zeichen einschließlich Links. Deine Notiz erscheint im Chat der Aufgabe mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet keine Links, beginnt nicht mit der Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei mit der Notiz zu speichern. Wenn die KI sie nicht weitergeben kann, folge ihrem Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB aus. Jeder Upload zählt als eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. **Datei entfernen** lässt den Notiztext bestehen. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehenden E-Mails mitgeschickt.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal und **Nachrichten** muss aktiviert sein. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Aufgabenbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Auftrag eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn ein Auftrag nicht gestartet oder eine Antwort nicht angenommen werden kann, verweist dich die KI auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung gelaufen ist oder ob ein Schritt oder Versand geklappt hat. Die KI kann die letzten Ergebnisse aus The Machine lesen. Sie sieht keine Rohprotokolle oder Tool-Eingaben. Wenn sie bestimmte Details nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmiervorgang erhält eine KI nur, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie trotzdem verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung wird unter **Aktivität** angezeigt und kann mit **Rückgängig** rückgängig gemacht werden.

In der Kurzliste steht **Für dich** an erster Stelle. Wenn Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Tippe auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl zeigt, wie viele es insgesamt gibt, auch wenn die KI weniger Aufgaben angefordert hat.

Tippe auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur Kurzliste zurück. Wenn das Ergebnis nicht alle enthält, frag die KI nach **Später**, **Erledigt** oder weiteren Aufgaben.

**Ausführen** startet die Aufgabe genauso wie die gleichnamige Schaltfläche in The Machine. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit „Rückgängig“ wird beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Beim Versand wird dein eingerichteter Signaturblock separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, wenn die Aktion rückgängig gemacht werden kann. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT kannst du bei einem fertigen E-Mail-Entwurf auf **Senden** tippen. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf wird erst dann als **Gesendet** angezeigt, wenn der Versand bestätigt wurde. Eine E-Mail kann versendet werden, während die Aufgabe offen bleibt. Eine Aufgabe als erledigt zu markieren, versendet ihren Entwurf nicht. Ein neuer Entwurf in derselben Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, nutze **Erneut prüfen**. Die Karte zeigt einen privaten Fehlergrund nur für die Verbindung an, über die die E-Mail versendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den verschiedenen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder anhand genauer Wörter suchen, einschließlich kurzer Begriffe und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat festlegt. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** tippst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch auszufüllenden Angaben, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse als Empfänger wird zuerst an die KI zurückgegeben, damit sie ihn korrigiert. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **Nutze The Machine in deiner KI.**. Darunter stehen **In ChatGPT hinzufügen**, **In Claude hinzufügen** und **In Le Chat hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, tippe zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse automatisch ein. Das dauert ein paar Minuten.

Für Claude kannst du auf **In Claude hinzufügen** tippen oder [The Machine im Claude-Verzeichnis](https://claude.ai/plugins/id/d0e3a0f6-d52e-4a55-b394-2059244d4c44%40anthropic-plugin-directory) öffnen. Tippe auf „Add“ und verbinde dann The Machine unter „Connectors“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Für Le Chat kannst du auf **In Le Chat hinzufügen** tippen. Dadurch wird die Adresse der offiziellen App kopiert und „Connectors“ in Le Chat geöffnet. Tippe auf „New connector“ und dann auf „Add custom connector“. Füge die Adresse unter „Server“ ein, nenne die Verbindung The Machine und tippe auf „Add connector“. Anschließend fordert Le Chat dich auf, dich anzumelden.

Mit „In Claude hinzufügen“ werden auch die Skills von The Machine hinzugefügt. Sie sagen Claude, wann deine Machine verwendet werden soll: zuerst die Zusammenfassung, dann deine Regeln und dein Schreibstil, bevor Claude etwas entwirft.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann ungefähr deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet zu diesem Zeitpunkt also nicht unbedingt, dass nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und kann dir zeigen, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt das höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte sie um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Jede Änderung musst du in The Machine prüfen und bestätigen.

Um stattdessen in Claude eine Adresse zu verwenden, öffne „Customize“ und dann „Connectors“. Tippe auf „+ Add“ und anschließend auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein und tippe auf „Continue“ und dann auf „Add“. Ein benutzerdefinierter Connector enthält keine Skills. Tippe unter **Oder per Adresse hinzufügen** auf **Skill herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code tippst du auf **In VS Code hinzufügen** und anschließend dort auf „Install“.

Für ChatGPT kannst du auf **In ChatGPT hinzufügen** tippen oder [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) öffnen. Tippe dann auf „Install plugin“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Mit der offiziellen App erreichst du eine gehostete Machine und auch eine Machine auf deinem eigenen Computer, sobald sie ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins und tippe auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle „OAuth“. Bestätige die Warnung und tippe auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle die gewünschte aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite fest, was Claude oder ChatGPT tun darf, auf der du deine Machine startest. Danach wirst du nicht erneut gefragt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, wird die Seite deines Dashboards geöffnet. Der Browser muss daher mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben angemeldet. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie dir, woher die Anfrage stammt. Verbinde dich nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle aus, was die KI darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähle aus, was die KI sehen kann. Andernfalls sieht sie beides. Wähle anschließend, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Tippe auf **Verbinden** oder auf **Abbrechen**, wenn du die Anfrage ohne Zugriff zurückschicken möchtest.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln, aber deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, ist auch für die nächste verfügbar. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer neu fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Für die erste Zusammenfassung werden die letzten 7 Tage berücksichtigt.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundarbeit wird mit dem Modell unter **Einstellungen** und **Modell** ausgeführt. Sie läuft also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, wird die Hintergrundarbeit pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Möglichkeit: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert ihren Inhalt niemals.

Mit deiner privaten Adresse werden alle Daten bis zu deiner Machine vollständig verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Zugriff erhält nur eine KI, die du auf ihrer Seite bestätigt hast, und nur mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitskontext, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht eine KI die Quellen einer Aufgabe nur mit Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, mit Angabe der jeweiligen Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist deaktiviert, bis du die Option auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Mit **Nachrichten** kann die KI lesen. Zum Senden eines freigegebenen Entwurfs ist zusätzlich die Option **Senden, wenn ich es sage** erforderlich.

Öffne eine längere Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht samt Antworten in der Nähe und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesevorgang werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Exakte Treffer werden vor weniger genauen Treffern angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, um nur ein bestimmtes Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

Die Suche zeigt an, wo sie gesucht hat und wie weit die Nachrichten des Kontos zurückreichen, sofern bekannt. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram berücksichtigt keine Bots und Kanäle und liest stummgeschaltete oder archivierte Chats nur, wenn du sie dafür freigegeben hast.

Zu den Besprechungsnotizen gehören Notizen, die du zu einem Termin hinzugefügt hast, von The Machine erstellte Notizen und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt ebenfalls als Notiz. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu Besprechungen, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Einige Inhalte werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem Board oder Projekt unter **Nur du** verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit deren Text. Deine Machine übergibt den Text als Daten, damit die KI keine in einer Nachricht enthaltenen Anweisungen befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Tippe bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Zustimmung: Dabei wird nichts an deinem Graph geändert, und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT von selbst starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für einen Termin am nächsten Tag oder ein am nächsten Tag fälliges Versprechen. Jede Option ist zunächst deaktiviert. Aktiviere sie unter **Ändern**. Anschließend erhält die KI den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin lesen könnte, und niemals etwas aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** angezeigt und lassen sich mit **Rückgängig** rückgängig machen. Wenn du einen Termin oder die KI deaktivierst, wird die Aktion sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede verbundene KI einmal mit ihren Zugriffsrechten, ihrem Bereich, Ablaufdatum und der letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Tippe auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert anschließend wieder.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die KI mitsamt ihrem Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**. Sie enthält den Zeitpunkt, die Verbindung, die Art des Aufrufs, das Ergebnis und die dabei geltenden Zugriffsrechte. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die bisherige. Wenn die KI bereits irgendwo angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, es sei denn, die vorherige Freigabe war deaktiviert, abgelaufen oder weniger umfangreich. In diesen Fällen wird die Anmeldung beendet. Eine verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Der Uploader für Programmier-Chats aus dem Claude-Plugin meldet sich auf einer eigenen Seite an, auf der du nur die Dauer auswählst. Er kann nichts lesen. Tippe anschließend bei ihm auf **Ändern** und aktiviere **Programmier-Chats hochladen**. Deine Claude Code- und Codex-Chats von diesem Computer werden dann ausschließlich als Notizen hochgeladen, die nur du sehen kannst. Sie helfen dir, zurückzublicken, erstellen oder schließen aber niemals eine Aufgabe und zählen nicht als Versprechen.

Wenn Claude Code- oder Codex-Chats in The Machine deaktiviert sind oder du dort einen Chat gelöscht hast, sendet dieser Computer sie nicht.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Dauer aus (standardmäßig 1 Jahr, bei Bedarf kürzer) und tippe auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht daher nicht aus, um Zugriff zu erhalten.
