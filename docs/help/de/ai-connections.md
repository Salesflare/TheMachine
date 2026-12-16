---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 1c232e5ba3faf1c8
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit MCP-Prompt-Unterstützung können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen werden, auch zugehörige Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person, dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht sie außerdem, was deine Machine aus deinen Nachrichten erfasst hat, zum Beispiel wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Work oder Personal abdeckt, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Vertragssache als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen sie dann ebenfalls als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe wird angezeigt, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag sind höchstens 20 möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie nacheinander zu bearbeiten, beginnend mit der dringendsten und inklusive des vollständigen Entwurfs. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt, wenn du darum bittest: **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal. Zum Beispiel: „Stell die Rechnungssache bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App und ist auf höchstens 20 pro Tag begrenzt. Aktionen mit „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine und ist auf höchstens 20 pro Tag begrenzt. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Wenn du das Zurückstellen rückgängig machst, wird die Aufgabe wiederhergestellt. Bei einer Umbenennung wird der alte Titel wiederhergestellt, bei einer Verschiebung wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App kannst du nicht rückgängig machen, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Gespeicherte Inhalte werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als deren Behauptung, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen und selbst auf „Senden“ gedrückt hast. Eine verbundene KI verschickt niemals Nachrichten und erledigt niemals Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Aufforderung an die KI: Es gelten dieselben Grenzen und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

**Ausführen** startet die Aufgabe wie die gleichnamige Schaltfläche in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ kannst du den Vorgang abbrechen, solange er noch läuft.

Bei einem versandfertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsmöglichkeiten. Du kannst im Chat auch sagen, was geändert werden soll. The Machine schreibt nur den Text des Entwurfs um und zeigt dir die neue Fassung. Empfänger und Anhänge bleiben erhalten. Senden musst du weiterhin selbst. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach dem Drücken einer Schaltfläche zeigt die Karte direkt an, was passiert ist, und bietet **Rückgängig** an. Wenn du selbst eine Schaltfläche auf der Karte drückst, zählt das nicht zum Tageslimit der KI.

In ChatGPT wird eine versandfertige E-Mail mit **Senden** auf der Karte angezeigt. Sie wird erst verschickt, wenn du darauf drückst. Danach kannst du sie einige Sekunden lang **Rückgängig** machen. Die KI selbst kann nichts versenden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Diese Funktion wird gerade getestet: `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schaltet sie ein.

## Was die KI von dir lernt

Zu Beginn eines Chats erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** nach relevanten Regeln und Fakten suchen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du einer Person kürzlich geschrieben hast, damit ein Entwurf an sie nach dir klingt.

Die KI kann nach Regeln und Fakten anhand ihrer Bedeutung oder nach genauen Begriffen suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Fakten werden sofort gespeichert und lassen sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du **Freigeben** oder **Verwerfen** auswählst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine erwähnte, aber fehlende Datei oder ein Entwurf, der nur deine eigene Adresse als Empfänger enthält, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen.

## Eine Verbindung einrichten

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du über **Kopieren** kopieren.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Verbindungswege benötigen diesen Schritt. Im Terminal führt `assistant pair` dasselbe aus.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Anmeldedaten für die Kopplung mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf Connect. In Team- und Enterprise-Tarifen fügt ein Inhaber die Verbindung in den Organisationseinstellungen hinzu.

Du hast deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bisher beim ersten Durchsehen gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du die Verbindung unter **Verbindungen** einrichtest. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard zurückgestellt hast, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann sie deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor sie etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Stattdessen eine Adresse in Claude verwenden: Öffne „Customize“, „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Gib The Machine als Namen ein, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. In Business- und Enterprise-Tarifen muss ein Admin die Verbindung möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine außerhalb des Network kannst du stattdessen einen eigenen MCP-Server in ChatGPT hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Gib The Machine als Namen ein, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss eigene MCP-Server zulassen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Noch neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Mit einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI freigibst, wird die Seite deines Dashboards geöffnet. Der Browser muss daher mit deinem Tailscale-Netzwerk verbunden sein. Damit du die Freigabe in einem beliebigen Browser bestätigen kannst, führ `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach dem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung anfragt. Wenn sie das nicht erkennen kann, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähl den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wähl aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen zurückzusenden.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Für jede KI wählst du Zugriff, sichtbaren Bereich, **Nachrichten** und Dauer erneut aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie werden also fortgesetzt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif kündigst, den dieses Modell verwendet, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalte.

Mit deiner privaten Adresse sind alle Daten auf dem gesamten Weg bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Work-Konten, Personen aus dem Arbeitsbereich, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, es sei denn, du aktivierst **Nachrichten**. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teamkollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer an eine E-Mail angehängten PDF- oder Office-Datei erhält die KI die Abschnitte, die ihre Frage beantworten, mit Angabe der jeweiligen Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist ausgeschaltet, bis du es auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Die KI kann nur lesen. Sie kann niemals etwas versenden, löschen oder markieren.

Die KI kann Nachrichten nach ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Zu den Besprechungsnotizen zählen Notizen, die du einer Besprechung hinzugefügt hast, von The Machine verfasste Notizen sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu Besprechungen, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem jeweiligen Bereich. Einige Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads mit Verknüpfung zu einem Board oder Projekt **Nur du**, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit dem Text. Deine Machine übergibt der KI den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Aufgaben als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei ändert sich nichts an deinem Graph und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: wenn eine neue Aufgabe erstellt wird, ein Briefing für eine Besprechung am nächsten Tag ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts versenden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Aktion sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle verbundenen KIs zu sehen. Jede wird einmal mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung aufgeführt. **Nachrichten** lässt sich direkt dort ein- und ausschalten. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Die nächste Anfrage verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Aktivieren muss sich die KI wieder anmelden. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder aktivierst.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine die neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die Verbindung und beendet alle Anmeldungen. Der Verlauf bleibt erhalten. **Entfernen** entfernt die Verbindung samt Verlauf.

Unter **Aktivität** werden die Details jeder Anfrage 90 Tage lang gespeichert. Eine verkürzte Zeile pro Anfrage bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und gewährter Zugriff. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die bisherige. Falls du bei dieser KI bereits angemeldet warst, bleibt sie mit den neuen Berechtigungen verbunden. Ausnahme: Wenn die vorherige Freigabe ausgeschaltet oder abgelaufen war oder weniger Zugriff gewährte, wird diese Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine 90 Tage lang nicht verwendete KI fordert dich auf, dich erneut anzumelden.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähl den Zugriff und die Dauer (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drück auf **Schlüssel erstellen**. Kopier den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## So bleibt alles sicher

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht also nicht aus, um Zugriff zu erhalten.
