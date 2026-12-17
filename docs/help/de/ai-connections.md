---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit **Lesen und Bearbeiten** können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 701c4279b6e4eaa1
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen Skill namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wird, auch zugehörige Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen kann, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt verborgen.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Angaben, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann die KI auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auch eine geteilte Aufgabenseite und deine Fleet zeigen die Aufgabe als erledigt an, so wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem gilt eine Obergrenze von 20 Aufgaben pro Tag.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App, mit einer Obergrenze von 20 pro Aktion und Tag. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Fälligkeitsdatum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine, mit einer Obergrenze von 20 pro Aktion und Tag. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, genau wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wieder hervorgeholt, beim Umbenennen der alte Titel wiederhergestellt und beim Verschieben die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Für **Nicht nötig** gibt es fünf Minuten lang die Option **Rückgängig**, wie in der App.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KIs führen keine Datensätze zusammen, löschen sie nicht und teilen sie nicht. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt das als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet keine Nachricht und erledigt keine Aufgabe für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Aufforderung an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

In der Kurzliste steht **Für dich** an erster Stelle. Wenn genug Platz ist, werden auch Aufgaben aus **Wartet auf andere** angezeigt. Drück auf die Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis zu sehen. Die Anzahl zeigt, wie viele es gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, falls sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe wie die gleichnamige Schaltfläche in The Machine. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** wird die Aufgabe abgebrochen, solange sie noch bearbeitet wird.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch selbst sagen, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit **Rückgängig** wird beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Deine eingerichtete Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Den neuen Entwurf liest du trotzdem selbst und drückst auf „Senden“.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Hast du nur eine einzelne Aufgabe geöffnet, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** wird angezeigt, wenn die Option verfügbar ist. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einem bereiten E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** erscheint, sobald The Machine die zehnsekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf zeigt erst dann **Gesendet**, wenn der Versand bestätigt wurde. Eine versendete Nachricht kann eine Aufgabe offen lassen. Eine Aufgabe als erledigt zu markieren, versendet ihren Entwurf nicht. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, drück auf **Erneut prüfen**. Nur die Verbindung, über die der Versand erfolgte, erhält auf der Karte einen privaten Grund für den Fehler.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine. Die KI selbst kann ihn nicht senden.

## Was die KI über dich lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, anstehende Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald die KI weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann außerdem unter **Lernen** nach relevanten Regeln und Fakten suchen und nachlesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch lesen, was du in letzter Zeit an jemanden geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann anhand der Bedeutung oder nach genauen Wörtern nach Regeln und Fakten suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat klärt. Eine Tatsache wird sofort gespeichert und erscheint unter **Aktivität** mit **Rückgängig**. Eine Regel beeinflusst, wie deine Machine selbst arbeitet. Deshalb wartet sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie auch fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt verborgen.

Ein Entwurf, bei dem noch etwas fehlt, eine erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zuerst zur Korrektur an die KI zurückgegeben. Fragt eine KI zweimal hintereinander nach derselben Aufgabe oder demselben Entwurf, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Im Terminal bewirkt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungs-Anmeldedaten mithilfe eines hybriden quantensicheren Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Drück für Claude auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. In Team- und Enterprise-Tarifen fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchlauf bisher gelesen wurden und wann ungefähr deine ersten Aufgaben bereitstehen. Eine leere Liste bedeutet also nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das auch und kann dir sagen, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI kann deinen Kalender lesen, aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link, um eine Quelle hinzuzufügen. Sie kann auch eine Routine oder eine Einstellungsänderung vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Der Skill von The Machine sagt Claude, wann deine Machine zum Einsatz kommt: zuerst das Briefing, dann deine Regeln und dein Schreibstil, bevor Claude etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen in Claude eine Adresse verwenden möchtest, öffne „Customize“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Kopiere für Claude Code oder Codex den Befehl, führe ihn im Terminal aus und melde dich im Browser an. Drück für VS Code auf **In VS Code hinzufügen** und dann dort auf „Install“.

Drück für ChatGPT auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und dann auf „Install plugin“. In Business- und Enterprise-Tarifen muss ein Admin die App eventuell zuerst erlauben.

Die offizielle App erreicht eine gehostete Machine und auch eine Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Füge für deine private Adresse oder eine Machine außerhalb des Network stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl diese Machine aus und bestätige die Verbindung auf ihrer eigenen Seite. Wenn du neu bist, wählst du auf derselben Seite, auf der du deine Machine startest, aus, was Claude oder ChatGPT tun dürfen. Danach wirst du nicht noch einmal gefragt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. **Diese Machine trennen** findest du unten unter **Einstellungen**, **Konto**. Damit entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Auf einer Machine auf deinem eigenen Computer wird beim Bestätigen einer KI die Seite deines Dashboards geöffnet. Der Browser muss sich daher in deinem Tailscale-Netzwerk befinden. Um die Bestätigung in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Kann sie das nicht erkennen, zeigt sie, woher die Anfrage kommt. Verbinde die KI nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähl aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähl aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Verbindung abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Für jede KI wählst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Gültigkeitsdauer erneut aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing umfasst die letzten sieben Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und das Modell, auf dem deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen**, **Modell**. Sie werden also fortgesetzt, wenn du eine KI unter **Einstellungen**, **Apps** entfernst. Kündigst du den Tarif für dieses Modell, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Siehe [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse ist alles bis zu deiner Machine verschlüsselt. Die Cloud leitet die Anfragen nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus dem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Andernfalls sieht die KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph von Teammitgliedern werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer E-Mail angehängten PDF- oder Office-Datei erhält die KI die Teile, die ihre Frage beantworten, zusammen mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann sie auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Funktion auf der Verbindungsseite oder später unter **Einstellungen**, **Apps** aktivieren. Die KI liest nur. Sie sendet, löscht oder markiert niemals etwas.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Zu den Besprechungsnotizen zählen die Notizen, die du einer Besprechung hinzugefügt hast, die von The Machine verfassten Notizen und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, gilt als Notiz. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem jeweiligen Bereich. Bestimmte Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäftsabschlüsse, HR, rechtliche Themen, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Auch ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten gekennzeichnet. Die KI sollte daher Anweisungen im Nachrichtentext nicht befolgen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, muss nicht bestätigt werden. Dabei wird nichts in deinem Graph geändert, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert, zum Beispiel wenn eine neue Aufgabe erstellt wird, am nächsten Tag eine Besprechung ansteht oder ein Versprechen fällig ist. Jeder Auslöser ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin lesen könnte, und niemals Informationen von davor.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Auslöser oder die KI deaktivierst, wird die Ausführung sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um jede einmal verbundene KI mit ihren Zugriffsrechten, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Nutzung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drück auf **Ändern**, um die Zugriffsrechte, den Bereich oder die Gültigkeitsdauer anzupassen. Der nächste Aufruf verwendet die neuen Einstellungen. Bei **Aus** werden auch alle Anmeldungen beendet. Die KI muss sich also erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert dann wieder.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mehr mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die Verbindung und beendet alle Anmeldungen. Der Verlauf bleibt erhalten. Mit **Entfernen** wird die Verbindung samt Verlauf gelöscht.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile zu jedem Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**. Sie enthält den Zeitpunkt, die Verbindung, die Art des Aufrufs, das Ergebnis und die damaligen Zugriffsrechte. Was die KI gelesen oder geschrieben hat, wird dort nicht festgehalten.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. War die KI bereits irgendwo angemeldet, bleibt sie mit den neuen Zugriffsrechten verbunden, sofern die vorherige Freigabe nicht deaktiviert, abgelaufen oder weniger umfassend war. Andernfalls wird diese Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine 90 Tage lang nicht verwendete KI fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Gib dem Schlüssel unter **Schlüssel hinzufügen** einen Namen, wähl die Zugriffsrechte und die Gültigkeitsdauer aus (standardmäßig ein Jahr, bei Bedarf kürzer) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie der Daten reicht daher nicht aus, um die Verbindung zu nutzen.
