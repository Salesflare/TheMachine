---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit **Lesen und Bearbeiten** können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: a1e8c5eb4103f9f8
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die die Vorbereitung gelesen hat, einschließlich verwandter Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten festgehalten hat, zum Beispiel wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: Fakten speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann die KI eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür eingerichtet ist. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, um sie nacheinander zu bearbeiten: zuerst die dringendste, mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und das Verschieben zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Aufgabe zur Rechnung bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. **Nicht nötig**, **Umbenennen** und **Verschieben** werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum ändern, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du bei einer als erledigt markierten Aufgabe auf **Rückgängig** tippst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer umbenannten der alte Titel wiederhergestellt und bei einer verschobenen der vorherige Ort. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Für **Nicht nötig** gibt es wie in der App fünf Minuten lang die Option **Rückgängig**.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt keine Datensätze zusammen, löscht sie nicht und teilt sie nicht. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als ihre Aussage, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ getippt hast. Eine verbundene KI versendet keine Nachrichten und erledigt keine Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Auf jeder Karte gibt es die Optionen **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Beschränkungen, und jede Änderung erscheint unter **Aktivität** mit **Rückgängig**.

**Ausführen** startet die Aufgabe so, wie es die Schaltfläche in The Machine tut. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts versendet. Mit **Rückgängig** wird die Aufgabe gestoppt, solange sie noch bearbeitet wird.

Diese Funktion wird gerade erprobt: `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) aktiviert sie.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Übersicht: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Übersicht nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann Regeln und Fakten nach Bedeutung oder exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, was ihr im Chat vereinbart. Ein Fakt wird sofort gespeichert und erscheint unter **Aktivität** mit **Rückgängig**. Eine Regel beeinflusst die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** tippst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine darin erwähnte, aber nicht vorhandene Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, tippe unter **Adresse holen** zuerst auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist nötig. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Anmeldedaten für die Kopplung über einen hybriden postquantenkryptografischen Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet dann automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude kannst du auf **In Claude hinzufügen** tippen oder [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) öffnen und dann auf Connect tippen. Bei Team und Enterprise muss ein Inhaber sie in den Organisationseinstellungen hinzufügen.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie beim ersten Durchsehen bisher gelesen hat und wann deine ersten Aufgaben ungefähr bereitstehen. Eine leere Liste bedeutet also nicht, dass es noch nichts für dich gibt.

Der Skill von The Machine erklärt Claude, wann deine Machine zum Einsatz kommen soll: zuerst die Übersicht, dann deine Regeln und deinen Schreibstil, bevor etwas entworfen wird. Tippe neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Customize“ und „Connectors“, tippe auf + Add und dann auf Add custom connector. Nenne die Verbindung The Machine, füge die Adresse ein, tippe auf Continue und dann auf Add.

Für ChatGPT kannst du auf **In ChatGPT hinzufügen** tippen oder [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) öffnen und dann auf Install plugin tippen. Bei Business und Enterprise muss ein Admin die Verbindung möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald sie deren Adresse hat.

Wenn du deine private Adresse oder eine Machine verwenden möchtest, die nicht im Network ist, füge stattdessen einen eigenen MCP-Server in ChatGPT hinzu: Öffne chatgpt.com/plugins, tippe auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und tippe auf Create as a plugin. Dein Tarif oder Workspace muss eigene MCP-Server zulassen.

Bei Verwendung der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Bist du neu dabei? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht erneut gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** kannst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto entfernen.

Deine Machine zeigt an, welche KI die Anfrage stellt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du gerade selbst damit begonnen hast.

Wähle den Zugriff **Lesen** oder **Lesen und Bearbeiten**. Wenn du Work- und Personal-Konten hast, wählst du aus, was die KI sehen darf. Lege dann fest, wie lange der Zugriff gilt: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Tippe auf **Verbinden** oder auf **Abbrechen**, um die Anfrage ohne Änderungen abzulehnen.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie funktioniert dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Ein Fakt, den du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Für jede KI legst du Zugriff, Sichtbarkeit, **Nachrichten** und Gültigkeitsdauer neu fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Übersicht umfasst die letzten sieben Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben werden mit dem Modell unter **Einstellungen** und **Modell** ausgeführt. Sie laufen also weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei Verwendung deiner privaten Adresse sind alle Daten bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält mit dem von dir gewählten Zugriff Zutritt. Unter **Einstellungen** und **Apps** ist eine KI, die über die offizielle App verbunden wurde, mit **Offizielle App** gekennzeichnet.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst die Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus dem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph von Teamkollegen werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack, WhatsApp und andere Chats sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einem PDF- oder Office-Anhang in einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, zusammen mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Seite aktivieren, auf der du die KI verbindest, oder später unter **Einstellungen** und **Apps**. Die KI kann nur lesen. Sie versendet und löscht nichts und markiert auch nichts.

Die KI kann Nachrichten nach ihrer Bedeutung finden, selbst wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Die KI liest nur Nachrichten aus ihrem Bereich. Manche Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit ihrem Text. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Tippe bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung. Dabei ändert sich nichts in deinem Graph, und mit **Rückgängig** machst du die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: eine neue Aufgabe, ein Briefing für ein morgiges Meeting oder ein morgen fälliges Versprechen. Jeder Termin ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin schon lesen könnte, und niemals Informationen aus der Zeit davor.

Die KI kann weiterhin nichts versenden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Aktion sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich einmal verbunden haben, einschließlich ihres Zugriffs, Bereichs, Ablaufdatums und der letzten Verwendung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Tippe auf **Ändern**, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Der nächste Aufruf verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** setzt, werden auch alle Anmeldungen beendet. Wenn du ihn wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder einschaltest.

Wenn eine Suche noch auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine die neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden die Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die KI samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: wann der Aufruf stattfand, welche Verbindung genutzt wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und welche Zugriffsrechte galten. Darin stehen keine Inhalte, die die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, außer der vorherige Zugriff war ausgeschaltet, abgelaufen oder eingeschränkter. In diesem Fall wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Tippe unter **Schlüssel hinzufügen** auf **Schlüssel hinzufügen**, gib einen Namen ein und wähle den Zugriff und die Gültigkeitsdauer aus (standardmäßig ein Jahr, sofern du keine kürzere Dauer wählst). Tippe dann auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort: Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie ihrer Daten reicht daher nicht aus, um Zugriff zu erhalten.
