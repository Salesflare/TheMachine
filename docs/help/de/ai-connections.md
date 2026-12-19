---
title: Andere KI-Systeme verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Le Chat, Mistral, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fc8a33eeca5f578d
---
## Was andere KI-Systeme tun können

Claude, ChatGPT, Le Chat, Cursor, Codex, GBrain und andere KI-Systeme können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen werden, einschließlich zusammengehöriger Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht gespeichert wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine scheinbar erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person: Die KI sieht die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet sehen die Aufgabe als erledigt, so wie wenn du sie selbst als erledigt markierst. Die Aufgabe zeigt, welche KI sie als erledigt markiert hat, damit du siehst, dass du es nicht warst. Eine Aufgabe lässt sich nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür vorliegt. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie eine nach der anderen in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Wenn du die KI darum bittest, kann sie Aufgaben auch **Zurückstellen**, als **Nicht nötig** markieren, **Umbenennen** und zwischen Work und Personal **Verschieben**. Sag zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 je Aktion möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 je Aktion möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Wenn du das Zurückstellen rückgängig machst, wird die Aufgabe wiederhergestellt. Beim Umbenennen wird der alte Titel wiederhergestellt, beim Verschieben der vorherige Bereich. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI-Systeme führen Datensätze nie zusammen, löschen sie nicht und geben sie nicht weiter. Gespeicherte Angaben werden mit **KI:** und dem Namen der KI markiert. Deine Machine behandelt sie als deren Aussage, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erlaube einer verbundenen KI, eine fertige E-Mail zu senden, wenn du sie darum bittest.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** den Bereich **Apps**, wähle die verbundene KI und aktiviere unter **Ändern** die Option **Senden, wenn ich es sage**. Bei jeder neuen und bestehenden Verbindung ist diese Option ausgeschaltet. Um E-Mails aus dem Chat zu senden, müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und aller zitierten Antworten. Sag dann im selben Chat „Senden“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn etwas geändert wurde oder sich nicht vollständig anzeigen lässt, prüfe die E-Mail noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine bereits von demselben Konto aus genau auf diese E-Mail an dieselben Empfänger geantwortet hat, kann die KI anzeigen, wann das war, und zur früheren Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter „Aktivität“ oder im Chat der Aufgabe verwenden. Wenn du der KI den Zugriff zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, sofern der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Versand vormerken.

Unter **Ergebnisse und Fragen** in den Benachrichtigungen legst du fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung führt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst den Versand auch aktivieren, wenn Benachrichtigungen ausgeschaltet sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** werden die Aufgabe, die KI und die von ihr gemeldeten Worte angezeigt. Diese Worte bleiben in „Aktivität“ und in der vollständigen Sicherung gespeichert. The Machine prüft nicht unabhängig, ob die Worte wirklich von dir stammen. Aktiviere diese Option deshalb nur für eine KI, der du zutraust, deinen Anweisungen zu folgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann die KI deine Antworten gesammelt weitergeben, und The Machine setzt dieselbe Aufgabe fort. Wenn sich eine Frage geändert hat, prüft deine KI erneut nach. Antworten geben niemals etwas zur Veröffentlichung frei. Eine private Notiz setzt die Arbeit nicht fort.

## Kontext hinzufügen oder Arbeit übergeben

Sag: „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu.“ Mit **Lesen und Bearbeiten** kann die KI pro offener Aufgabe bis zu fünf private Notizen speichern, jeweils mit bis zu 1.500 Zeichen einschließlich Links. Deine Notiz erscheint im Chat der Aufgabe unter dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz entfernen.

Bitte die KI, einen Screenshot oder eine Datei zusammen mit der Notiz zu speichern. Wenn die KI die Datei nicht weitergeben kann, öffne ihren Link und wähle im Chat der Aufgabe **Weitere Aktionen** → **Private Datei hinzufügen**. Wähle ein Bild mit bis zu 5 MB oder eine PDF-, Text- oder Office-Datei mit bis zu 10 MB aus. Jeder Upload verbraucht eine Notiz.

Tippe auf das Bild, um eine Vorschau zu sehen, oder auf den Dateinamen, um die Datei herunterzuladen. **Datei entfernen** lässt den Notiztext bestehen. The Machine kann die Datei lesen, wenn sie für diese Aufgabe hilfreich ist. Private Dateien werden nicht in ausgehenden E-Mails verwendet.

Eine KI-Verbindung kann die Notizen lesen, die sie selbst gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal sowie aktivierte **Nachrichten**. Andernfalls sieht sie nur, wie viele weitere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Kurzbeschreibung und Ausführungsumgebung wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn ein Auftrag eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn ein Auftrag nicht gestartet oder eine Antwort nicht angenommen werden kann, verweist die KI dich auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand geklappt hat. Die KI kann die letzten Ergebnisse von The Machine lesen. Rohprotokolle oder Werkzeugeingaben sieht sie nicht. Wenn sie bestimmte Details nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zu einem Programmiervorgang erhält eine KI nur, wenn sie das gesamte Quellenmaterial der Aufgabe lesen kann. Einen Link zur Aufgabe selbst kann sie trotzdem anzeigen.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

Die Kurzliste zeigt zuerst **Für dich**. Wenn genug Platz ist, erscheinen auch Aufgaben unter **Wartet auf andere**. Tippe auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zähler zeigen die Gesamtzahl, auch wenn die KI weniger Aufgaben angefordert hat.

Tippe auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn das Ergebnis sie nicht enthält.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du die Aufgabe stoppen, solange sie noch bearbeitet wird.

Bei einem fertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch beschreiben, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird sie ebenfalls aktualisiert. Mit „Rückgängig“ werden beide Änderungen zurückgenommen.

Der E-Mail-Entwurf behält den Gruß und deinen Vornamen. Beim Senden wird deine eingerichtete Signatur separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, sofern die Aktion rückgängig gemacht werden kann. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Tippe in ChatGPT bei einem fertigen E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf zeigt erst dann **Gesendet**, wenn der Versand bestätigt wurde. Eine Aufgabe kann nach dem Versand offen bleiben. Eine Aufgabe als erledigt zu markieren, versendet ihren Entwurf nicht. Ein neuer Entwurf derselben Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, verwende **Erneut prüfen**. Nur die Verbindung, über die gesendet wurde, kann den Grund für einen privaten Fehler anzeigen.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** nach relevanten Regeln und Fakten suchen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem ansehen, was du jemandem kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann anhand der Bedeutung oder genauer Wörter nach Regeln und Fakten suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat gemeinsam festlegt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** tippst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, der nur deine eigene Adresse enthält, wird zuerst zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, bekommst du nur eine Kopie.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Für beide gibt es die Option **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto: Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine verbindet sich selbstständig, ohne Neustart. Beide Methoden benötigen diesen Schritt. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, übermittelt es deiner Machine die Zugangsdaten für die Kopplung mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude kannst du auf **In Claude hinzufügen** tippen oder [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) öffnen und dann auf „Verbinden“ tippen. Bei Team- und Enterprise-Konten fügt ein Inhaber die App unter „Organization settings“ hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es vorangeht. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann deine ersten Aufgaben ungefähr bereitstehen. Eine leere Liste bedeutet nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und kann dir sagen, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard zurückgestellt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und mit wem du dich triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI liest deinen Kalender, kann aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Änderungen prüfst und bestätigst du in The Machine.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Tippe neben **Claude-Skill** auf **Herunterladen**. Öffne in Claude „Customize“ und dann „Skills“, und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und dann „Connectors“, tippe auf „+ Add“ und anschließend auf „Add custom connector“. Gib The Machine als Namen ein, füge die Adresse ein, tippe auf „Continue“ und dann auf „Add“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code tippst du auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT kannst du auf **In ChatGPT hinzufügen** tippen oder [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) öffnen und anschließend auf „Install plugin“ tippen. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine, die nicht mit dem Network verbunden ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, tippe auf „+“ und dann auf „Add custom MCP server“. Gib The Machine als Namen ein, füge die Adresse ein und wähle OAuth aus. Bestätige den Warnhinweis und tippe auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du diese Machine aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite, auf der du deine Machine startest, fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KI-Systeme auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du eine KI auf einer Machine auf deinem eigenen Computer bestätigst, öffnet sich die Seite deines Dashboards. Der Browser muss sich deshalb in deinem Tailscale-Netzwerk befinden. Um die Bestätigung stattdessen in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KI-Systeme bleiben verbunden. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt dir, welche KI die Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie an, woher die Anfrage stammt. Verbinde dich nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, legst du fest, welchen Bereich die KI sehen darf. Andernfalls sieht sie beide. Wähle dann aus, wie lange der Zugriff gilt: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Tippe auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KI-Systeme gleichzeitig oder wechsle zu einem anderen: Verbinde es wie oben beschrieben. Es funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KI-Systeme, sobald du sie freigegeben hast.

Für jedes KI-System wählst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Das erste Briefing der neuen KI berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Aufgaben im Hintergrund laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie werden also fortgesetzt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Kündigst du den Tarif für dieses Modell, pausieren die Aufgaben im Hintergrund, bis du dich bei einem anderen anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals ihren Inhalt.

Mit deiner privaten Adresse werden alle Daten bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir ausgewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Berechtigung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze von Teammitgliedern in Team Graph werden niemals an externe KI-Systeme weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, zusammen mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Seite aktivieren, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. Mit **Nachrichten** kann die KI lesen. Um einen freigegebenen Entwurf zu senden, muss zusätzlich **Senden, wenn ich es sage** aktiviert sein.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht zusammen mit den Antworten in ihrer Nähe und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle in einer Aufgabe oder auf der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesevorgang werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kleineren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine Person zu suchen. Setze Wörter in Anführungszeichen, wenn sie gemeinsam vorkommen müssen. Genaue Treffer werden vor weniger passenden angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den angefragten Kanälen. Gib die Konto-ID an, um nur ein bestimmtes Konto zu durchsuchen. Absender in Chats werden anhand ihrer Kontoidentität zugeordnet, wenn die App diese bereitstellt.

Die Suche zeigt, wo sie gesucht hat und wie weit die Kontodaten zurückreichen, sofern das bekannt ist. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie ausdrücklich einbezogen hast.

Besprechungsnotizen sind Notizen, die du einem Termin hinzugefügt hast, die The Machine erstellt hat oder die aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion stammen. Was du unter **Notizen** einfügst, zählt ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu Besprechungen, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Recht, Gesundheit oder Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Gelöschte Dokumente und Dokumente, die nicht mehr für dich freigegeben sind, sind ebenfalls nicht verfügbar.

Jeder Lesevorgang erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Tippe bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei wird nichts an deinem Graph geändert, und **Rückgängig** macht die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: eine neue Aufgabe, ein Briefing für den morgigen Termin oder ein morgen fälliges Versprechen. Jede Option ist zunächst ausgeschaltet. Du kannst sie unter **Ändern** einschalten. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte. Frühere Inhalte werden niemals weitergegeben.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede verbundene KI samt Zugriff, Bereich, Ablaufdatum und letzter Nutzung einmalig anzuzeigen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Mit **Ändern** kannst du den Zugriff, den Bereich oder die Dauer ändern. Beim nächsten Aufruf gelten die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem Wiedereinschalten muss sich die KI erneut anmelden. Ein Schlüssel funktioniert wieder, sobald du den Zugriff erneut einschaltest.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden keine Antworten mit deinen Daten mehr geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du sie samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und damaliger Zugriff. Gespeichert wird nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wenn die KI bereits irgendwo angemeldet war, bleibt sie dort mit den neuen Berechtigungen verbunden, außer die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird diese Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich erneut zur Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Tippe unter **Schlüssel hinzufügen** auf den Namen, wähle den Zugriff und die Dauer aus (standardmäßig 1 Jahr, falls du keine kürzere Dauer auswählst) und tippe auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie der Daten reicht also nicht aus, um etwas zu öffnen.
