---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6ed5a55bdcc06b17
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen wurden, einschließlich zugehöriger Nachrichten, müssen vom Work- oder Personal-Zugriff der Verbindung abgedeckt sein.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe erscheint bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person: Die KI sieht die Fakten und Zusammenfassungszeilen, die du verfasst hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung mit nur Work- oder Personal-Zugriff sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Angaben, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie „**Erledigt markieren**“ in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt. Die Aufgabe zeigt an, welche KI sie als erledigt markiert hat, damit du weißt, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Außerdem gilt ein Limit von 20 pro Tag.

Sag „Lass uns meine Aufgaben durchgehen“, um sie eine nach der anderen in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Auf deine Bitte kann die KI auch **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal ausführen. Zum Beispiel: „Stell die Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Für jede gilt ein Limit von 20 pro Tag. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Für jede gilt ein Limit von 20 pro Tag. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** und lässt sich mit **Rückgängig** zurücknehmen. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Machst du das Zurückstellen rückgängig, wird die Aufgabe wieder angezeigt. Bei einer Umbenennung wird der alte Titel wiederhergestellt, bei einer Verschiebung wird die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. **Nicht nötig** lässt sich wie in der App innerhalb von 5 Minuten rückgängig machen.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie nicht und gibt sie nicht weiter. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Behauptung der KI, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst liest und auf „**Senden**“ drückst. Eine verbundene KI versendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben als eigene Karten von The Machine im Chat anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Limits, und jede Änderung erscheint unter **Aktivität** und lässt sich mit **Rückgängig** zurücknehmen.

In der kurzen Liste steht **Für dich** ganz oben. Wenn Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis zu sehen. Die Zähler zeigen, wie viele Aufgaben es gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn das Ergebnis sie nicht enthält.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts versendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine schreibt nur den Text des Entwurfs um und zeigt dir die neue Fassung. Empfänger und Anhänge bleiben unverändert. Du musst weiterhin selbst auf „**Senden**“ drücken. Mit **Rückgängig** wird der alte Entwurf wiederhergestellt.

Nach einem Klick zeigt die Karte, was passiert ist, und **Rückgängig** steht direkt daneben. Deine eigenen Klicks auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird ein bereiter E-Mail-Entwurf auf der Karte mit **Senden** angezeigt. Er wird erst versendet, wenn du darauf drückst. Danach hast du einige Sekunden Zeit, um den Versand mit **Rückgängig** rückgängig zu machen. Die KI selbst kann nichts versenden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Zu Beginn eines Chats erhält die KI ein kurzes Briefing: Wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch ansehen, was du einer Person kürzlich geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach genauen Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel steuert die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie angelegt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf mit noch offenen Platzhaltern, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse als Empfänger geht zuerst zur KI zurück, damit sie ihn korrigiert. Fragt eine KI zweimal hintereinander nach derselben Aufgabe oder demselben Entwurf, erhältst du nur einen davon.

## Eine KI verbinden

Öffne „**Einstellungen**“ und „**Apps**“. Unter „**Die Apps von The Machine**“ findest du „**In ChatGPT hinzufügen**“ und „**In Claude hinzufügen**“. Unter „**Oder per Adresse hinzufügen**“ stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und „**Deine Adresse**“, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit „**Kopieren**“.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter „**Adresse holen**“ auf „**Einrichten**“. Es öffnet sich eine Seite in deinem Konto: Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Im Terminal führt `assistant pair` dieselben Schritte aus.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Kopplung mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse selbst ein. Das dauert einige Minuten.

Für Claude drück auf „**In Claude hinzufügen**“ oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Connect“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie beim ersten Durchsehen bisher gelesen hat und wann deine ersten Aufgaben ungefähr bereitstehen. Eine leere Liste bedeutet dann nicht, dass es noch nichts gibt, was deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du die Verbindung unter **Verbindungen** herstellen kannst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du den Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor es etwas entwirft. Drück neben „**Claude-Skill**“ auf „**Herunterladen**“. Öffne in Claude „Customize“ und dann „Skills“, und lade den Skill dort hoch.

Du kannst in Claude stattdessen auch eine Adresse verwenden: Öffne „Customize“ und dann „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Gib der Verbindung den Namen The Machine, füge die Adresse ein und drück auf „Continue“ und dann auf „Add“.

Öffne auf einem Computer „**Claude Code, Codex, VS Code**“. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf „**In VS Code hinzufügen**“ und dann auf „Install“.

Für ChatGPT drück auf „**In ChatGPT hinzufügen**“ oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald sie eine Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen eigenen MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Gib dem Server den Namen The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss eigene MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl die gewünschte aus und bestätige sie auf der eigenen Seite deiner Machine. Bist du neu? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Die Frage wird dir danach nicht noch einmal gestellt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit „**Diese Machine trennen**“ ganz unten unter „**Einstellungen**“ und „**Konto**“ entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, öffnet sich eine Seite auf deinem Dashboard. Der Browser muss dafür also mit deinem Tailscale-Netzwerk verbunden sein. Damit du die Bestätigung stattdessen in jedem Browser vornehmen kannst, führ `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei „**Verbinden**“ wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben weiterhin verbunden. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du die Verbindung gerade selbst gestartet hast.

Wähl den Zugriff: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähl aus, was die KI sehen darf. Andernfalls sieht sie beides. Leg dann fest, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf „**Verbinden**“ oder auf „**Abbrechen**“, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Für jede KI legst du Zugriff, sichtbare Bereiche, **Nachrichten** und Gültigkeitsdauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die auf deiner Machine läuft, sind zwei getrennte Dinge. Hintergrundaufgaben laufen mit dem Modell unter „**Einstellungen**“ und „**Modell**“. Sie laufen also weiter, wenn du eine KI unter „**Einstellungen**“ und „**Apps**“ entfernst. Kündigst du den Tarif, den dieses Modell verwendet, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist die einfache Möglichkeit: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Bei deiner privaten Adresse ist alles bis zu deiner Machine Ende-zu-Ende-verschlüsselt. Die Cloud leitet die Inhalte nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den Rechten, die du festgelegt hast. Unter „**Einstellungen**“ und „**Apps**“ ist eine KI, die über die offizielle App verbunden ist, mit **Offizielle App** gekennzeichnet.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Arbeitskontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, bis du **Nachrichten** aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- bzw. Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse, die entsprechend gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Seite aktivieren, auf der du die KI verbindest, oder später unter „**Einstellungen**“ und „**Apps**“. Die KI liest nur: Sie versendet, löscht oder markiert niemals etwas.

Die KI kann Nachrichten nach ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn eine Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Zu den Besprechungsnotizen zählen Notizen, die du zu einer Besprechung hinzugefügt hast, solche, die The Machine verfasst hat, sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter „**Notizen**“ einfügst, gilt als Notiz. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu einer Besprechung, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Einige Inhalte werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als vertraulich eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt markieren, zurückstellen, umbenennen oder als nicht nötig markieren muss nicht bestätigt werden: Dabei ändert sich nichts an deinem Graph, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: eine neue Aufgabe, ein Briefing zu einer Besprechung am nächsten Tag oder ein morgen fälliges Versprechen. Jeder Termin ist zunächst ausgeschaltet. Du kannst ihn unter „**Ändern**“ aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts versenden. Ihre Änderungen erscheinen unter **Aktivität** und lassen sich mit **Rückgängig** zurücknehmen. Wenn du einen Termin oder die KI ausschaltest, wird der Vorgang sofort beendet.

## In den Einstellungen

Öffne „**Einstellungen**“ und „**Apps**“, um jede KI zu sehen, die sich verbunden hat. Jede wird einmal angezeigt, zusammen mit ihrem Zugriff, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Nutzung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf „**Ändern**“, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Beim nächsten Aufruf gelten die neuen Einstellungen. Mit dem Zugriff **Aus** werden auch alle Anmeldungen beendet. Wenn du den Zugriff wieder einschaltest, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert danach wieder.

Wenn eine Suche nach Ergebnissen zur Bedeutung noch läuft oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mehr mit deinen Daten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgelistet, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine knappe Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und gewährter Zugriff. Darin stehen keine Inhalte, die die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Bestätigung die frühere. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, es sei denn, die frühere Verbindung war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Drück unter „**Schlüssel hinzufügen**“ auf „**Schlüssel hinzufügen**“, gib dem Schlüssel einen Namen, leg den Zugriff und die Gültigkeitsdauer fest (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drück auf „**Schlüssel erstellen**“. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Verbindungen, die abgelaufen oder ausgeschaltet sind, werden abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie dieser Daten öffnet daher nichts.
