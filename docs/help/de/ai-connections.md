---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: c03d0a13cbe97c08
---
## Was andere KI-Assistentinnen tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KI-Assistentinnen können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen wurden, einschließlich zusammenhängender Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt für **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben, nicht bei den offenen.

Frag, wem du noch etwas schuldest, was du versprochen hast oder was zuletzt erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten festgehalten hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal sehen darf, sieht nur diesen Bereich. Inhalte aus Nachrichten, die du privat gehalten hast, bleiben außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch Aufgaben oder E-Mail-Entwürfe hinzufügen und deinen Graph aktualisieren: Fakten speichern, Personen oder Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte hin kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe mit dem Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch eine gemeinsame Aufgabenseite und deine Fleet sehen die Aufgabe als erledigt, so wie wenn du sie selbst als erledigt markierst. An der Aufgabe wird vermerkt, welche KI sie erledigt hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, damit die KI sie einzeln in der Reihenfolge von **Für dich** mit dem vollständigen Entwurf durchgeht. Du entscheidest, was mit jeder Aufgabe geschieht.

Dasselbe gilt, wenn du darum bittest: **Zurückstellen**, **Nicht nötig**, **Umbenennen** und zwischen Work und Personal **Verschieben**. Zum Beispiel: „Stell die Aufgabe mit der Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen markiert, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** und lässt sich **Rückgängig** machen. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wieder hervorgeholt, beim Umbenennen der alte Titel wiederhergestellt und beim Verschieben die Aufgabe zurückverschoben. Ein erledigtes Versprechen wird wieder geöffnet. Für „Nicht nötig“ hast du wie in der App 5 Minuten lang die Möglichkeit, die Aktion rückgängig zu machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt Datensätze nie zusammen, löscht sie nicht und teilt sie nicht. Gespeicherte Inhalte werden mit **KI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt diese Inhalte als Angaben der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen und selbst auf „Senden“ gedrückt hast. Eine verbundene KI sendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Karten in Claude und ChatGPT

Bei einer Aufgabe, die auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Einschränkungen, und jede Änderung erscheint unter **Aktivität** und lässt sich **Rückgängig** machen.

In der Kurzliste steht **Für dich** ganz oben. Wenn Platz ist, zeigt sie auch Aufgaben aus **Wartet auf andere**. Tippe auf diese Überschrift, um die übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zahlen zeigen, wie viele es sind, auch wenn die KI um weniger Aufgaben gebeten hat.

Tippe auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kommst du zurück zur Kurzliste. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

Mit **Ausführen** wird die Aufgabe gestartet, wie mit der entsprechenden Schaltfläche in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ stoppst du die Aufgabe, solange sie noch bearbeitet wird.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst auch im Chat sagen, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Aufgabenbeschreibung nicht mehr zum Entwurf passt, wird sie ebenfalls aktualisiert. Mit „Rückgängig“ werden beides wiederhergestellt.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Deine festgelegte Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Den neuen Entwurf liest du trotzdem selbst und drückst selbst auf „Senden“.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe dort geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, wenn die Aktion rückgängig gemacht werden kann. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

In ChatGPT kannst du bei einem bereiten E-Mail-Entwurf auf **Senden** drücken. Wenn du aus einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt hat. Wenn die Antwort verloren geht, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf erhält erst dann den Status **Gesendet**, wenn der Versand bestätigt wurde. Ein Versand kann eine Aufgabe offen lassen, und wenn du eine Aufgabe als erledigt markierst, wird ihr Entwurf nicht gesendet. Ein neuer Entwurf für dieselbe Aufgabe hat einen eigenen Status. Dauert die Bestätigung länger, nutze **Erneut prüfen**. Die Karte zeigt einen privaten Fehlergrund nur bei der Verbindung an, über die der Entwurf gesendet wurde.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine. Die KI selbst kann ihn nicht senden.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch passende Regeln und Fakten unter **Lernen** nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du jemandem zuletzt geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach genauen Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat vereinbart. Ein Fakt wird sofort gespeichert und lässt sich unter **Aktivität** **Rückgängig** machen. Eine Regel beeinflusst die Arbeit deiner Machine. Sie wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Regel ändert nie, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas ergänzt werden muss, der eine nicht vorhandene Datei erwähnt oder nur deine eigene Adresse enthält, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur eine Version.

## Eine KI verbinden

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Bei einer Machine auf deinem eigenen Computer drückst du zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und gib einen Namen ein. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten mithilfe eines hybriden quantensicheren Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es vorangeht. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie bisher beim ersten Durchlauf gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet dann nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI Bescheid und kann dir sagen, wo du sie unter **Verbindungen** verbindest. Sie weist höchstens einmal pro Unterhaltung darauf hin. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Die KI liest deinen Kalender, kann Termine aber weder hinzufügen noch ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte sie um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an einer Einstellung vorschlagen. Jede Änderung prüfst und bestätigst du in The Machine.

Der Skill von The Machine erklärt Claude, wann die KI deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor sie etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne in Claude „Anpassen“ und „Skills“ und lade ihn hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“ und „Connectors“, drücke auf „+ Hinzufügen“ und dann auf „Benutzerdefinierten Connector hinzufügen“. Nenne ihn The Machine, füge die Adresse ein, drücke auf „Weiter“ und dann auf „Hinzufügen“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und dann dort auf „Installieren“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Plugin installieren“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese eine Adresse hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Benutzerdefinierten MCP-Server hinzufügen“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf „Als Plugin erstellen“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server unterstützen.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du die passende aus und bestätigst sie auf der eigenen Seite deiner Machine. Wenn du neu bist, legst du auf derselben Seite, auf der du deine Machine startest, fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht erneut gefragt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KI-Assistentinnen auf einem Gerät in deinem privaten Netzwerk (Tailscale), wie Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Bei einer Machine auf deinem eigenen Computer wird beim Bestätigen einer KI die Seite deines Dashboards geöffnet. Der Browser muss daher mit deinem Tailscale-Netzwerk verbunden sein. Wenn du stattdessen über einen beliebigen Browser bestätigen möchtest, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KI-Assistentinnen bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI eine Verbindung anfragt. Wenn sie das nicht erkennen kann, wird angezeigt, woher die Anfrage kommt. Verbinde die KI nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wählst du aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standardeinstellung). Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## KI wechseln oder hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KI-Assistentinnen gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Ein Fakt, den du mit einer KI speicherst, ist auch für die nächste da. Eine Regel gilt für alle KI-Assistentinnen, sobald du sie freigegeben hast.

Für jede KI wählst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Gültigkeitsdauer erneut aus. Eine neue KI übernimmt diese Einstellungen nie von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell** weiter, auch wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif kündigst, den dieses Modell verwendet, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert nie, was darin steht.

Mit deiner privaten Adresse sind alle Daten bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, berufliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht die KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze von Teammitgliedern im Team Graph werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen und die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Teile, die ihre Frage beantworten, einschließlich der Seiten, Überschriften, Zellen oder Folien, aus denen sie stammen. Außerdem findet sie frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Funktion auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivieren. Die KI kann nur lesen. Sie sendet, löscht oder markiert nichts.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto zu suchen, in einem bestimmten Zeitraum oder nach Nachrichten von oder an eine Person. Setze Wörter in Anführungszeichen, wenn sie gemeinsam vorkommen müssen. Genaue Treffer werden vor weniger passenden angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, umfasst die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, wenn du nur ein Konto durchsuchen möchtest. Chat-Absender werden anhand ihrer Kontoidentität zugeordnet, sofern die App diese bereitstellt.

Die Suche zeigt, wo sie gesucht hat und wie weit das Konto zurück durchsucht wurde, sofern diese Information verfügbar ist. Handy-Mitteilungen werden nicht durchsucht. Telegram-Suche berücksichtigt keine Bots oder Kanäle. Stummgeschaltete oder archivierte Chats werden nur gelesen, wenn du sie ausdrücklich einbezogen hast.

Besprechungsnotizen umfassen Notizen, die du zu einer Besprechung hinzugefügt hast, Notizen von The Machine und Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Inhalte, die du unter **Notizen** einfügst, zählen ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu Besprechungen, die die KI nicht sehen darf.

Die KI liest nur Nachrichten in ihrem Bereich. Bestimmte Inhalte werden nie weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem Board oder Projekt für **Nur du** verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betreffenden Threads, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in Nachrichten nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, musst du Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** bestätigen. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei wird nichts in deinem Graph geändert, und mit **Rückgängig** kannst du die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: wenn eine neue Aufgabe erstellt wird, ein Briefing für eine morgige Besprechung ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin lesen könnte, und niemals ältere Inhalte.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** und lassen sich **Rückgängig** machen. Wenn du einen Termin oder die KI ausschaltest, wird die Ausführung sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede verbundene KI einmal mit ihrem Zugriff, Bereich, Enddatum und der letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Die nächste Anfrage verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** setzt, werden auch alle Anmeldungen beendet. Nach dem Wiedereinschalten muss sich die KI erneut anmelden. Ein Schlüssel funktioniert wieder, sobald der Zugriff erneut aktiviert ist.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mehr mit deinen Daten erstellt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jeder Anfrage 90 Tage lang erhalten. Eine einfache Zeile pro Anfrage bleibt dauerhaft gespeichert, auch nach **Entfernen**: wann sie erfolgte, welche Verbindung verwendet wurde, um welche Art von Anfrage es sich handelte, das Ergebnis und welche Berechtigungen galten. Gespeichert wird nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, außer die vorherige Freigabe war deaktiviert, abgelaufen oder hatte weniger Berechtigungen. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Enddatum angemeldet. Bei einer KI, die 90 Tage lang nicht verwendet wurde, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Drücke unter **Schlüssel hinzufügen** auf **Schlüssel erstellen**, gib einen Namen ein und wähle die Berechtigungen sowie die Gültigkeitsdauer aus (standardmäßig 1 Jahr, wenn du keine kürzere Dauer wählst). Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Mit einer Kopie der Daten lässt sich daher nichts öffnen.
