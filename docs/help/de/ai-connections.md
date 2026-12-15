---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: 3e251d3116fe8174
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung gelesen hat, auch zugehörige Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Sie sehen jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine erledigte Aufgabe steht bei den erledigten, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich erledigt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du verfasst hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel, wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Auf deine Bitte kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel mit „Markiere den Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe ebenfalls als erledigt angezeigt, so wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie einzeln abzuarbeiten: zuerst die dringendste, mit dem vollständigen Entwurf dazu. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt auf deine Bitte für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, zum Beispiel: „Stell die Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App, höchstens 20-mal pro Tag. Nicht nötig, Umbenennen und Verschieben werden als Änderungen markiert, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine, höchstens 20-mal pro Tag. Für Routinen braucht es eine Verbindung, die sowohl Work als auch Personal sehen kann. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, wie mit **Rückgängig** in der App. Beim Zurückstellen wird sie wieder eingeblendet, beim Umbenennen wird der alte Titel wiederhergestellt und beim Verschieben wird sie zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Für „Nicht nötig“ gibt es wie in der App 5 Minuten lang die Möglichkeit, die Aktion rückgängig zu machen.

Wie in der App wird durch „Rückgängig“ nicht zurückgenommen, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie nicht und gibt sie nicht weiter. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI sendet niemals eine Nachricht und erledigt auch keine Aufgabe für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch relevante Regeln und Fakten unter **Lernen** nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder mit exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann unter **Aktivität** mit **Rückgängig** rückgängig gemacht werden. Eine Regel beeinflusst, wie deine Machine selbst arbeitet. Deshalb wartet sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Art, wie du schreibst, ändert sie nie.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit etwas, das noch ausgefüllt werden muss, einer darin erwähnten, aber nicht vorhandenen Datei oder nur deiner eigenen Adresse geht zur Überarbeitung an die KI zurück. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfordert, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drücke auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Kopplung mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Drücke für Claude auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drücke dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Durchlauf bisher gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet dann nicht, dass du noch nichts zu tun hast.

Der Skill von The Machine sagt Claude, wann Claude deine Machine verwenden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor etwas entworfen wird. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“, „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Customize“ und „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Gib als Namen The Machine ein, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Drücke für ChatGPT auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drücke dann auf „Install plugin“. Bei Business und Enterprise muss ein Admin die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Um deine private Adresse oder eine Machine zu verwenden, die nicht im Network ist, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Add custom MCP server“. Gib als Namen The Machine ein, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drücke auf „Create as a plugin“. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wählst du diese Machine aus und bestätigst die Verbindung auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht erneut gefragt. Bei Verwendung der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto entfernen.

Deine Machine zeigt dir, welche KI anfragt. Wenn sie das nicht erkennen kann, zeigt sie dir, woher die Anfrage stammt. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du, was die KI sehen kann. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine weitere hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigibst.

Für jede KI legst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Zusammenfassung umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie laufen also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei einer privaten Adresse ist alles bis zu deiner Machine Ende-zu-Ende-verschlüsselt. Die Cloud leitet die Inhalte nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält mit dem von dir gewählten Zugriff Einlass. Unter **Einstellungen** und **Apps** wird eine KI, die über die offizielle App verbunden ist, mit **Offizielle App** gekennzeichnet.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, berufliche Kontakte, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, sofern du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, samt der Seite, Überschrift, Zellen oder Folie, aus denen sie stammen. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Einstellung auf der Seite aktivieren, auf der du die Verbindung herstellst, oder später unter **Einstellungen** und **Apps**. Die KI kann nur lesen. Sie kann niemals etwas senden, löschen oder markieren.

Die KI kann eine Nachricht nach ihrer Bedeutung finden, selbst wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Die KI liest nur Nachrichten aus ihrem Bereich. Einige Inhalte werden nie weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr mit dir geteilt wird, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betroffenen Threads, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt markieren, zurückstellen, umbenennen oder als nicht nötig markieren muss nicht bestätigt werden: Dabei wird nichts an deinem Graph geändert, und mit **Rückgängig** wird die Aktion rückgängig gemacht.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: zum Beispiel, wenn eine neue Aufgabe hinzukommt, eine Besprechungszusammenfassung für morgen ansteht oder ein Versprechen morgen fällig ist. Jeder Termin ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin schon lesen könnte, und niemals Informationen aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI deaktivierst, wird die Aktion sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um einmalig jede verbundene KI mit ihrem Zugriff, Bereich, Ablaufdatum und ihrer letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort aktivieren und deaktivieren. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wird der Zugriff auf **Aus** gesetzt, werden auch alle Anmeldungen beendet. Wenn du ihn wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden die Antworten nicht mit deinen Daten geteilt. Schränkst du den Zugriff ein, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Einzelheiten jeder Anfrage 90 Tage lang gespeichert. Eine knappe Zeile pro Anfrage bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und der dafür geltende Zugriff. Gespeichert wird nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, außer der vorherige Zugriff war deaktiviert, abgelaufen oder eingeschränkter. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Dauer aus (standardmäßig 1 Jahr, sofern du keine kürzere Dauer wählst) und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten lässt sich damit nicht öffnen.
