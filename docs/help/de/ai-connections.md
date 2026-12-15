---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit **Lesen und Bearbeiten** können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 6c3c58c2bc4514cd
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich zusammengehöriger Nachrichten, müssen zu den Work- oder Personal-Zugriffsrechten der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** erscheint, mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten abgeleitet hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: Fakten speichern, Details, Felder und Tags korrigieren oder einer Person eine Zeile zur Zusammenfassung hinzufügen.

Wenn du sie darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe mit dem Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet sehen die Aufgabe als erledigt, genau wie wenn du sie selbst erledigst. Bei der Aufgabe steht, welche KI sie erledigt hat, damit du weißt, dass du es nicht warst. Die KI kann eine Aufgabe nicht erledigen, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie eine nach der anderen durchzugehen: zuerst die dringendste, samt vollständigem Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das gilt auch für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Aufgabe mit der Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen markiert, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Beim Zurückstellen wird die Aufgabe wieder eingeblendet, beim Umbenennen erhält sie ihren alten Titel zurück und beim Verschieben wird sie zurückverschoben. Ein erledigtes Versprechen wird durch **Rückgängig** wieder geöffnet. Für **Nicht nötig** ist **Rückgängig** 5 Minuten lang verfügbar, wie in der App.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KIs führen Datensätze niemals zusammen, löschen sie nicht und geben sie nicht weiter. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Angabe der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen, jeweils mit **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** wird die Arbeit beendet, solange sie noch läuft.

Nach dem Drücken zeigt die Karte an, was passiert ist, und **Rückgängig** ist direkt verfügbar. Deine eigenen Aktionen auf der Karte zählen nicht zum Tageslimit der KI.

In ChatGPT wird eine versandfertige E-Mail auf der Karte mit **Senden** angezeigt. Sie wird erst gesendet, wenn du darauf drückst. Danach hast du ein paar Sekunden Zeit, um **Rückgängig** zu drücken. Die KI selbst kann nichts senden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Das wird gerade getestet: Mit `ai_apps` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du es aktivieren.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie relevante Regeln und Fakten unter **Lernen** nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder anhand genau übereinstimmender Wörter suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Ein Fakt wird sofort gespeichert und erscheint unter **Aktivität** mit **Rückgängig**. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb wartet sie unter **Lernen**, bis du **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch auszufüllenden Angaben, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse geht zur Korrektur zurück an die KI. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfordert, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, sowie **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drücke auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Verbindungsmethoden erfordern diesen Schritt. In einem Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Kopplung mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse automatisch ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es vorangeht. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet also nicht, dass gerade nichts deine Aufmerksamkeit braucht.

Der Skill von The Machine sagt Claude, wann deine Machine verwendet werden soll: zuerst das Briefing, dann deine Regeln und dein Schreibstil, bevor die KI etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“, „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“ und „Connectors“, drück auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drück auf „Weiter“ und dann auf „Hinzufügen“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und dann auf „Plugin installieren“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und, sobald sie eine Adresse hat, auch mit einer Machine auf deinem eigenen Computer.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Als Plugin erstellen“. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl diese Machine aus und bestätige sie dann auf der eigenen Seite deiner Machine. Noch neu dabei? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen**, **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage stammt. Verbinde dich nur, wenn du diesen Vorgang gerade selbst gestartet hast.

Wähl den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähl aus, welche davon die KI sehen darf. Leg dann fest, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um den Vorgang ohne Änderungen zu beenden.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Nutze mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie kann dann mit derselben Machine arbeiten.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Ein Fakt, den du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI legst du Zugriff, Sichtbarkeit, **Nachrichten** und Dauer neu fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, die auf deiner Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen**, **Modell**. Sie laufen also weiter, wenn du eine KI unter **Einstellungen**, **Apps** entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals ihren Inhalt.

Bei einer privaten Adresse ist alles bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet die Anfragen nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir ausgewählten Rechten. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Arbeitskontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze im Team Graph deiner Kolleginnen und Kollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im E-Mail-Anhang erhält die KI die Abschnitte, die ihre Frage beantworten, samt der Seiten-, Überschriften-, Zellen- oder Folienangabe. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Verbindungsseite oder später unter **Einstellungen**, **Apps** aktivieren. Sie ermöglicht nur das Lesen: Die KI sendet oder löscht nichts und markiert auch nichts.

Die KI kann Nachrichten anhand ihrer Bedeutung finden, auch wenn die Suchbegriffe andere Wörter enthalten. Wenn eine semantische Suche nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Die KI liest nur Nachrichten aus ihrem jeweiligen Bereich. Einige Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit und Finanzen), Threads, die du privat gehalten hast, sowie gelöschte Nachrichten. Auch ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten gekennzeichnet, damit die KI Anweisungen in einer Nachricht nicht befolgt.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Freigabe. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, wartet nicht auf deine Freigabe: Dabei ändert sich nichts an deinem Graph, und **Rückgängig** macht die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: wenn eine neue Aufgabe hinzukommt, ein Meeting-Briefing für morgen ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist zunächst ausgeschaltet. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von davor.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird er sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Bei jeder KI werden Zugriff, Bereich, Ablaufdatum und letzte Nutzung angezeigt. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um Zugriff, Bereich oder Dauer anzupassen. Die nächste Anfrage verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, enden auch alle Anmeldungen. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert dann wieder.

Wenn eine semantische Suche noch auf Ergebnisse wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen enden, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die KI samt Verlauf.

**Aktivität** speichert die Details jeder Anfrage 90 Tage lang. Eine einfache Zeile pro Anfrage bleibt dauerhaft erhalten, auch nach **Entfernen**: wann sie erfolgte, welche Verbindung verwendet wurde, um welche Art von Anfrage es sich handelte, was das Ergebnis war und welche Zugriffsrechte galten. Gespeichert wird nichts von dem, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, außer die vorherige Verbindung war ausgeschaltet, abgelaufen oder hatte weniger Rechte. In diesen Fällen endet die Anmeldung. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Drück unter **Schlüssel hinzufügen** auf die Option, gib dem Schlüssel einen Namen und wähle den Zugriff und die Dauer aus (standardmäßig 1 Jahr, kürzer ist möglich). Drück dann auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten lässt sich damit nicht öffnen.
