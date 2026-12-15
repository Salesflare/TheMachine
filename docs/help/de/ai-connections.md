---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3d3365c32d8a65f9
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps mit MCP-Unterstützung für Prompts können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die bei der Vorbereitung gelesen wurden, einschließlich verwandter Nachrichten, müssen vom Zugriff der Verbindung auf Arbeit oder Privat abgedeckt sein.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** kann sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie offene Aufgaben auch als erledigt markieren, zum Beispiel: „Markiere die Vertragsaufgabe als erledigt.“ Das funktioniert wie **Erledigt** in der App: Auch eine geteilte Aufgabenseite und deine Fleet zeigen die Aufgabe als erledigt an, genauso wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 Aufgaben pro Tag möglich.

Dasselbe gilt, wenn du sie darum bittest, eine Aufgabe **Zurückzustellen**, als **Nicht nötig** zu markieren, **Umbenennen** oder zwischen Arbeit und Privat zu **Verschieben**, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Arbeit und Privat. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie mit **Rückgängig** in der App. Machst du ein Zurückstellen rückgängig, wird die Aufgabe wieder eingeblendet. Bei einer Umbenennung wird der alte Titel wiederhergestellt und bei einer Verschiebung wird die Aufgabe zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht ungeschehen, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI sendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch relevante Regeln und Fakten unter **Lernen** nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder mit exakten Begriffen suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat einigt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** rückgängig machen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Art, wie du schreibst, ändert sie nie.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat hältst, bleibt außen vor.

Ein Entwurf, in dem noch etwas fehlt, der eine nicht vorhandene Datei erwähnt oder nur deine eigene Adresse enthält, wird zur Korrektur an die KI zurückgegeben. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfordert, erhältst du nur einen.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse, die für jede Machine gleich ist, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet: Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Das ist bei beiden Methoden nötig. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsdaten über einen hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann selbstständig ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Du hast deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchsehen bisher gelesen wurden und ungefähr, wann deine ersten Aufgaben erscheinen. Eine leere Liste bedeutet dann nicht, dass noch nichts deine Aufmerksamkeit braucht.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor die KI etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Customize“ und „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Gib der Verbindung den Namen The Machine, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen einen benutzerdefinierten MCP-Server in ChatGPT hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Add custom MCP server“. Gib dem Server den Namen The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drücke auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wählst du diese Machine aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Noch neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt an, welche KI eine Anfrage stellt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du gerade selbst damit begonnen hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Konten für Arbeit und Privat hast, wähle aus, worauf sie zugreifen darf. Wähle dann die Dauer aus: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (die Standardeinstellung). Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI wählst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer aus. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Die Hintergrundarbeit läuft mit dem Modell unter **Einstellungen** und **Modell**. Sie wird also fortgesetzt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, wird die Hintergrundarbeit pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert nie deren Inhalte.

Mit deiner privaten Adresse werden alle Daten bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Arbeit umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Privat umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht die KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden nie an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack, WhatsApp und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs, Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, und dazu die jeweilige Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist ausgeschaltet, bis du die Funktion auf der Seite zum Verbinden oder später unter **Einstellungen** und **Apps** aktivierst. Die KI kann nur lesen: Sie sendet, löscht oder markiert nichts.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn die Suche andere Wörter verwendet. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Sie liest nur Nachrichten aus ihrem Bereich. Einige Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat hältst, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht mehr verfügbar.

Jeder Lesezugriff wird in der **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung in der **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dadurch wird nichts in deinem Graph geändert und mit **Rückgängig** machst du die Änderung rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig aktiv werden, wenn etwas passiert: eine neue Aufgabe, ein Briefing zu einem morgigen Meeting oder ein morgen fälliges Versprechen. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen konnte, und niemals etwas von davor.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen mit **Rückgängig** in der **Aktivität**. Wenn du einen Termin oder die KI ausschaltest, wird sie sofort angehalten.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die verbunden waren. Du siehst jeweils ihren Zugriff, ihren Bereich, das Ablaufdatum und die letzte Verwendung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert wieder, sobald der Zugriff erneut aktiviert ist.

Wenn gerade eine Suche nach Ergebnissen anhand ihrer Bedeutung läuft oder die KI mehrere Dinge gleichzeitig angefragt hat, prüft deine Machine vor der Rückgabe der Antworten deine neuen Einstellungen. Wenn du den Zugriff ausschaltest, werden die Antworten nicht mehr mit deinen Daten erstellt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du eine KI: Alle Anmeldungen werden beendet, ihr Verlauf bleibt erhalten. Mit **Entfernen** entfernst du sie samt Verlauf.

Die **Aktivität** speichert die Details jeder Anfrage 90 Tage lang. Eine einfache Zeile pro Anfrage bleibt dauerhaft erhalten, auch nach dem **Entfernen**: Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und gewährter Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, es sei denn, der vorherige Zugriff war ausgeschaltet, abgelaufen oder eingeschränkter. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine 90 Tage lang nicht verwendete KI fordert dich auf, dich erneut anzumelden.

Eine KI, die sich nicht selbst anmelden kann, lässt sich mit einem Schlüssel verbinden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Dauer aus (standardmäßig 1 Jahr, kürzer, wenn du das auswählst) und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jede Anfrage wird protokolliert, auch abgelehnte. Eine Verbindung, die abgelaufen oder ausgeschaltet ist, wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten lässt sich damit nicht öffnen.
