---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: f4066746558db6a4
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich zusammengehöriger Nachrichten, müssen vom Work- oder Personal-Zugriff der Verbindung abgedeckt sein.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht aufgezeichnet wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Sie sehen jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten, nicht bei den offenen Aufgaben.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit erledigt wurde. Frag nach einer Person: Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht sie auch, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel: „Markiere die Aufgabe zum Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Auch auf einer geteilten Aufgabenseite und in deiner Fleet wird die Aufgabe als erledigt angezeigt, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Eine Aufgabe kann nicht als erledigt markiert werden, während deine Machine daran arbeitet oder ein geplanter Versand dafür aussteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Gehen wir meine Aufgaben durch“, um sie nacheinander in der Reihenfolge unter **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen brauchst du eine Verbindung, die sowohl Work als auch Personal sieht. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** und lässt sich mit **Rückgängig** widerrufen. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Beim Zurückstellen wird sie wiederhergestellt, beim Umbenennen erhält sie ihren alten Titel zurück und beim Verschieben wird sie zurückverschoben. Wenn du ein Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App kannst du nicht rückgängig machen, was eine geteilte Aufgabenseite oder deine Fleet bereits gesehen hat. Die KIs führen niemals Datensätze zusammen, löschen oder teilen sie. Alles, was sie speichern, ist mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen und selbst auf „Senden“ gedrückt hast. Eine verbundene KI versendet niemals Nachrichten und erledigt niemals Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben als eigene Karten von The Machine im Chat anzeigen. Auf jeder Karte gibt es **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Bitte an die KI: Es gelten dieselben Grenzen, und jede Änderung erscheint unter **Aktivität** und lässt sich mit **Rückgängig** widerrufen.

In der kurzen Liste stehen zuerst die Aufgaben unter **Für dich**. Wenn Platz ist, werden auch Aufgaben unter **Wartet auf andere** angezeigt. Drück auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Anzahl zeigt, wie viele es insgesamt gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe wie die entsprechende Schaltfläche in The Machine. Was dabei vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit „Rückgängig“ stoppst du den Vorgang, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsvorschläge. Du kannst im Chat auch sagen, was geändert werden soll. The Machine schreibt nur den Text des Entwurfs um und zeigt dir die neue Version. Empfänger und Anhänge bleiben gleich, und du musst weiterhin selbst auf „Senden“ drücken. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach **Ausführen**, **Als erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. Wenn verfügbar, wird **Rückgängig** angezeigt. Die Karte sucht nach Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einem bereiten E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste gekommen bist, kehrst du danach dorthin zurück. **Rückgängig** erscheint, sobald The Machine die 10-sekündige Wartezeit bestätigt hat. Geht die Antwort verloren, prüft die Aufgabe, ob du den Versand noch rückgängig machen kannst.

Die Aufgabe zeigt erst dann **Gesendet**, wenn der Versand bestätigt wurde. Dauert die Bestätigung länger, verwende **Erneut prüfen**. Wenn die Nachricht nicht gesendet wurde, nennt die Aufgabe den Grund, sofern du den Versand über diese Verbindung gestartet hast. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine. Die KI selbst kann ihn nicht senden.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** nach passenden Regeln und Fakten suchen und nachlesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du einer Person in letzter Zeit geschrieben hast, damit ein Entwurf an sie nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach genauem Wortlaut suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** widerrufen. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb bleibt sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals, wie du schreibst.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie auch fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine darin erwähnte, aber fehlende Datei oder ein Entwurf, in dem nur deine eigene Adresse steht, wird zuerst an die KI zurückgegeben, damit sie ihn korrigiert. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfragt, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse, die für jede Machine gleich ist, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Das ist bei beiden Varianten nötig. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Zugangsdaten für die Kopplung mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Deine Machine richtet dann automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drück auf **In Claude hinzufügen** oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie weit sie ist. Sie sagt dir, was verbunden ist, wie viele Nachrichten sie beim ersten Durchlauf bisher gelesen hat und wann ungefähr deine ersten Aufgaben angezeigt werden. Eine leere Liste bedeutet zu diesem Zeitpunkt nicht, dass noch nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mails oder dein Kalender noch nicht verbunden sind, weiß die KI Bescheid und auch, wo du die Verbindung unter **Verbindungen** einrichtest. Sie erwähnt das höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard beiseitegelegt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir mein Briefing vor“, um eine kurze gesprochene Version deiner morgendlichen Zusammenfassung zu hören. Sie liest deinen Kalender, kann aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte sie um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an einer Einstellung vorschlagen. Jede Änderung musst du in The Machine prüfen und bestätigen.

Der Skill von The Machine sagt Claude, wann deine Machine verwendet werden soll: zuerst das Briefing, dann deine Regeln und dein Schreibstil, bevor die KI etwas entwirft. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und „Connectors“, drück auf „+ Add“ und dann auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein, drück auf „Continue“ und dann auf „Add“.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drück auf **In VS Code hinzufügen** und dann dort auf „Install“.

Für ChatGPT drück auf **In ChatGPT hinzufügen** oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald sie ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle „OAuth“. Bestätige die Warnung und drück auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server erlauben.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähl diese Machine aus und bestätige sie dann auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Bei einer privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI freigibst, wird die Seite deines Dashboards geöffnet. Der Browser muss deshalb mit deinem Tailscale-Netzwerk verbunden sein. Um die Freigabe in einem beliebigen Browser zu bestätigen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. Bei **Verbinden** wirst du dann nach diesem Passkey gefragt. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt, welche KI eine Verbindung anfragt. Wenn sie das nicht erkennen kann, zeigt sie, woher die Anfrage kommt. Verbinde sie nur, wenn du selbst gerade die Verbindung gestartet hast.

Wähl aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wähl aus, was sie sehen darf. Andernfalls sieht sie beides. Wähl dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (die Standardeinstellung). Drück auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Zu einer anderen KI wechseln oder eine weitere hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigibst.

Für jede KI legst du erneut den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihr erstes Briefing umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Sie werden deshalb fortgesetzt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse werden alle Daten durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält mit dem von dir gewählten Zugriff Zugang. Unter **Einstellungen** und **Apps** ist eine KI, die über die offizielle App verbunden ist, mit **Offizielle App** gekennzeichnet.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, berufliche Kontakte und Unternehmen, Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht die KI als Nachrichtenquellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die von deiner Machine gespeicherten Dokumente durchsuchen und lesen (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, mit der jeweiligen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist zunächst deaktiviert. Du kannst die Einstellung beim Verbinden oder später unter **Einstellungen** und **Apps** aktivieren. Die KI kann nur lesen: Sie sendet, löscht oder markiert niemals etwas.

Die KI kann Nachrichten nach ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Besprechungsnotizen umfassen Notizen, die du einer Besprechung hinzugefügt hast, von The Machine verfasste Notizen sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Alles, was du unter **Notizen** einfügst, gilt als Notiz. Ein Transkript wird niemals weitergegeben. Das gilt auch für Notizen zu einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Bestimmte Nachrichten werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem **Nur du**-Board oder -Projekt verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personalwesen, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Auch ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist nicht mehr verfügbar.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads, niemals mit dem Text. Deine Machine übergibt den Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, musst du Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** bestätigen. Drück bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, muss nicht bestätigt werden. Das ändert nichts an deinem Graph, und mit **Rückgängig** kannst du die Aktion widerrufen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig aktiv werden, wenn etwas passiert: etwa bei einer neuen Aufgabe, einem Briefing für die morgige Besprechung oder einem morgen fälligen Versprechen. Jede Funktion ist zunächst deaktiviert. Du kannst sie unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin schon lesen könnte, und niemals Informationen von vor dem Ereignis.

Die KI kann weiterhin nichts versenden. Änderungen erscheinen unter **Aktivität** und lassen sich mit **Rückgängig** widerrufen. Wenn du ein Ereignis oder die KI deaktivierst, wird es sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Jede wird einmal angezeigt, zusammen mit ihrem Zugriff, ihrem Bereich, dem Ablaufdatum und der letzten Nutzung. **Nachrichten** kannst du direkt dort aktivieren und deaktivieren. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Der nächste Aufruf verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich erneut anmelden, nachdem du den Zugriff wieder aktiviert hast. Ein Schlüssel funktioniert danach wieder.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine die neuen Einstellungen, bevor sie Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die KI und beendet alle Anmeldungen. Der Verlauf bleibt erhalten. Mit **Entfernen** entfernst du die KI samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einzelne Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach dem **Entfernen**: wann er stattfand, welche Verbindung verwendet wurde, um welche Art von Aufruf es ging, das Ergebnis und der dafür gewährte Zugriff. Gespeichert wird nichts von dem, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit dem neuen Zugriff verbunden, außer wenn die vorherige Freigabe deaktiviert war, abgelaufen ist oder weniger Zugriff erlaubt hat. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine 90 Tage lang nicht verwendete KI fordert dich auf, dich erneut anzumelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib ihm unter **Schlüssel hinzufügen** einen Namen, wähl den Zugriff und die Dauer aus (standardmäßig 1 Jahr, du kannst eine kürzere Dauer wählen) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten öffnet deshalb nichts.
