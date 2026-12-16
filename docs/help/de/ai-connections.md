---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit Lesen und Bearbeiten können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: fcea21b9619b1e49
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen Skill namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, einschließlich verwandter Nachrichten, müssen zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem **Nur du**-Projekt verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was in letzter Zeit geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI auch, was deine Machine aus deinen Nachrichten zusammengestellt hat, zum Beispiel, wie ein Versprechen erfüllt wurde. Eine Verbindung, die nur Zugriff auf Work oder Personal hat, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Information speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere den Vertrag als erledigt.“ Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, so wie wenn du sie selbst als erledigt markierst. Bei der Aufgabe steht, welche KI sie als erledigt markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand ansteht. Außerdem gilt ein Limit von 20 pro Tag.

Sag „Gehen wir meine Aufgaben durch“, um sie einzeln in der Reihenfolge von **Für dich** durchzugehen, jeweils mit dem vollständigen Entwurf. Du entscheidest, was mit jeder Aufgabe passiert.

Dasselbe gilt, wenn du danach fragst, für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal. Zum Beispiel: „Stell die Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Es gilt ein Limit von 20 pro Aktion und Tag. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Es gilt ein Limit von 20 pro Aktion und Tag. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** angezeigt und lässt sich mit **Rückgängig** zurücknehmen. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Beim Zurückstellen wird sie wieder eingeblendet, beim Umbenennen erhält sie ihren alten Titel zurück und beim Verschieben wird sie zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Bei „Nicht nötig“ hast du wie in der App 5 Minuten lang die Möglichkeit, die Aktion rückgängig zu machen.

Wie in der App lässt sich nicht rückgängig machen, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht sie oder teilt sie. Alles, was sie speichert, ist mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Angabe der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI versendet niemals Nachrichten und erledigt keine Aufgaben für dich.

## Karten in Claude und ChatGPT

Claude und ChatGPT können deine Aufgaben im Chat als eigene Karten von The Machine anzeigen. Jede Karte enthält **Ausführen**, **Als erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine Anfrage an die KI: Es gelten dieselben Grenzen, und jede Änderung wird unter **Aktivität** angezeigt und lässt sich mit **Rückgängig** zurücknehmen.

In der Kurzliste wird zuerst **Für dich** angezeigt. Wenn Platz ist, erscheinen dort auch Aufgaben aus **Wartet auf andere**. Drücke auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zahlen geben an, wie viele es gibt, auch wenn die KI nach weniger Aufgaben gefragt hat.

Drücke auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ in deiner Chat-App kehrst du zur Kurzliste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie im Ergebnis fehlen.

**Ausführen** startet die Aufgabe wie die Schaltfläche in The Machine. Die vorbereiteten Inhalte warten in The Machine auf dich. Es wird nichts versendet. Mit „Rückgängig“ kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem bereiten E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst auch im Chat sagen, was geändert werden soll. The Machine überarbeitet nur den Text des Entwurfs und zeigt dir die neue Version. Empfänger und Anhänge bleiben unverändert. Du musst weiterhin selbst auf „Senden“ drücken. Mit „Rückgängig“ wird der alte Entwurf wiederhergestellt.

Nach dem Drücken einer Schaltfläche zeigt die Karte direkt an, was passiert ist. Dort findest du auch **Rückgängig**. Eigene Aktionen auf der Karte werden nicht auf das Tageslimit der KI angerechnet.

In ChatGPT wird ein bereiter E-Mail-Entwurf mit **Senden** auf der Karte angezeigt. Die E-Mail wird nur versendet, wenn du selbst darauf drückst. Danach hast du ein paar Sekunden Zeit, um den Versand **Rückgängig** zu machen. Die KI selbst kann nichts versenden. In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

Das wird gerade getestet: Mit `ai_apps` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du es aktivieren.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Sie kann auch unter **Lernen** passende Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie außerdem nachsehen, was du der Person kürzlich geschrieben hast, damit ein Entwurf an sie nach dir klingt.

Die KI kann Regeln und Fakten nach Bedeutung oder nach genauem Wortlaut suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann die KI speichern, worauf ihr euch im Chat einigt. Eine Information wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** zurücknehmen. Eine Regel beeinflusst die Arbeit deiner Machine. Sie bleibt unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Die Regel verändert niemals deine Schreibweise.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, in dem noch etwas ergänzt werden muss, der eine nicht vorhandene Datei erwähnt oder nur deine eigene Adresse enthält, wird zur Korrektur an die KI zurückgeschickt. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen davon.

## Eine Verbindung herstellen

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du über **Kopieren** kopieren.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt. Ein Neustart ist nicht nötig. Beides ist erforderlich. Im Terminal erledigt `assistant pair` dasselbe.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, erhält deine Machine die Zugangsdaten für die Kopplung über einen hybriden postquantenkryptografischen Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert weiterhin mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine ihre sichere Adresse selbst ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team- und Enterprise-Konten fügt ein Inhaber die App unter „Organization settings“ hinzu.

Hast du gerade erst deine Machine gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten beim ersten Durchsehen bisher gelesen wurden und wann deine ersten Aufgaben ungefähr verfügbar sind. Eine leere Liste bedeutet also nicht unbedingt, dass nichts deine Aufmerksamkeit braucht.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und auch, wo du die Verbindung unter **Verbindungen** herstellst. Sie erwähnt es höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du den Schritt auf dem Dashboard auf später verschiebst, hört sie damit auf.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst die Zusammenfassung, dann deine Regeln und deinen Schreibstil, bevor ein Entwurf erstellt wird. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“, wähle „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Nenne die Verbindung The Machine, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Öffne am Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn im Terminal aus und meldest dich im Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und anschließend dort auf „Install“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Add custom MCP server“. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf „Create as a plugin“. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Mit der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wählst du diese Machine aus und bestätigst sie dann auf der eigenen Seite deiner Machine. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wird nicht erneut gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI bestätigst, wird eine Seite in deinem Dashboard geöffnet. Der Browser muss dafür mit deinem Tailscale-Netzwerk verbunden sein. Um die Bestätigung stattdessen in einem beliebigen Browser vorzunehmen, führe `assistant passkey` auf dem Computer aus, auf dem deine Machine läuft, und füge einen Passkey hinzu. **Verbinden** fragt dann nach diesem Passkey. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows wurde das noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Wenn sie das nicht feststellen kann, zeigt sie, woher die Anfrage kommt. Bestätige die Verbindung nur, wenn du sie gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du aus, was die KI sehen darf. Andernfalls sieht sie beides. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Drücke auf **Verbinden** oder auf **Abbrechen**, damit die Anfrage ohne Änderungen abgebrochen wird.

## Zu einer anderen KI wechseln oder eine weitere hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie kann dann mit derselben Machine arbeiten.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Information, die du mit einer KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle KIs, sobald du sie freigegeben hast.

Für jede KI legst du Zugriff, Sichtbarkeit, **Nachrichten** und Gültigkeitsdauer neu fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Zusammenfassung umfasst die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen mit dem Modell unter **Einstellungen** und **Modell**. Deshalb laufen sie weiter, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif für dieses Modell kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Siehe [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was darin steht.

Bei deiner privaten Adresse werden alle Daten durchgehend bis zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite bestätigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sieht

Eine Verbindung sieht nur ihren jeweiligen Bereich. Work umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, geschäftliche Kontakte, Unternehmen und Projekte sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze im Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- beziehungsweise Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, zusammen mit der zugehörigen Seite, Überschrift, Zelle oder Folie. Sie findet auch frühere KI-Ergebnisse und kennzeichnet sie als solche.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** ausgeschaltet ist. **Nachrichten** ist zunächst ausgeschaltet. Du kannst die Option auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivieren. Die KI kann nur lesen. Sie versendet, löscht oder markiert niemals etwas.

Die KI kann eine Nachricht anhand ihrer Bedeutung finden, auch wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Zu den Besprechungsnotizen gehören Notizen, die du zu einer Besprechung hinzugefügt hast, die The Machine geschrieben hat und die aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion stammen. Inhalte, die du unter **Notizen** einfügst, gelten ebenfalls als Notizen. Ein Transkript wird niemals weitergegeben. Dasselbe gilt für Notizen zu einer Besprechung, die die KI nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads mit einem **Nur du**-Board oder -Projekt, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Finanzen), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Auch ein gelöschtes Dokument oder ein Dokument, das nicht mehr für dich freigegeben ist, ist nicht mehr verfügbar.

Jeder Lesevorgang wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text ausdrücklich als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Bestätigung: Dabei wird nichts in deinem Graph geändert, und mit **Rückgängig** lässt sich die Aktion zurücknehmen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT von selbst aktiv werden, wenn etwas passiert: eine neue Aufgabe, ein Besprechungsbriefing für morgen oder ein morgen fälliges Versprechen. Jeder Termin ist zunächst ausgeschaltet. Unter **Ändern** kannst du ihn aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht ohnehin schon lesen dürfte, und niemals Informationen von früher.

Die KI kann weiterhin nichts versenden. Ihre Änderungen werden unter **Aktivität** angezeigt und lassen sich mit **Rückgängig** zurücknehmen. Wenn du einen Termin oder die KI ausschaltest, wird der Vorgang sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Jede wird einmal mit Zugriff, Bereich, Ablaufdatum und letzter Nutzung angezeigt. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Gültigkeitsdauer anzupassen. Die nächste Anfrage verwendet dann die neuen Einstellungen. Wird der Zugriff auf **Aus** gesetzt, enden auch alle Anmeldungen. Wenn du den Zugriff wieder aktivierst, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald du den Zugriff wieder aktivierst.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden die Antworten nicht mit deinen Daten erstellt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen überprüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Anfragen aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** pausierst du die KI: Alle Anmeldungen werden beendet, ihr Verlauf bleibt erhalten. Mit **Entfernen** entfernst du sie mitsamt ihrem Verlauf.

Unter **Aktivität** bleiben die Details jeder Anfrage 90 Tage lang erhalten. Eine Kurzzeile pro Anfrage bleibt dauerhaft bestehen, auch nach **Entfernen**. Sie enthält Zeitpunkt, Verbindung, Art der Anfrage, Ergebnis und den gewährten Zugriff. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, es sei denn, die vorherige Freigabe war ausgeschaltet, abgelaufen oder hatte weniger Zugriff. In diesem Fall wird die Anmeldung beendet. Eine verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle den Zugriff und die Gültigkeitsdauer (standardmäßig 1 Jahr, du kannst auch eine kürzere Dauer wählen) und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort. Er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jede Anfrage wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht daher nicht aus, um Zugriff zu erhalten.
