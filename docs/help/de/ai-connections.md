---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth, switch AI
order: 95
translated: e35bd15ffb42c163
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills und die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon namentlich zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wird, einschließlich verwandter Nachrichten, muss zum Work- oder Personal-Zugriff der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe so, wie sie in deiner Liste **Aufgaben** steht, mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben, nicht bei den offenen.

Frag, wer dir noch etwas schuldet, was du versprochen hast oder was kürzlich geklärt wurde. Frag nach einer Person. Dann sieht die KI die Fakten und Zusammenfassungszeilen, die du geschrieben hast, sowie die Versprechen auf der Seite dieser Person.

Wenn **Nachrichten** aktiviert ist, sieht die KI außerdem, was deine Machine aus deinen Nachrichten erstellt hat, zum Beispiel, wie ein Versprechen eingelöst wurde. Eine Verbindung, die nur Work oder Personal umfasst, sieht nur diesen Bereich. Was auf einer Nachricht beruht, die du privat gehalten hast, bleibt außen vor.

Mit **Lesen und Bearbeiten** kann die KI auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, eine Person oder ein Unternehmen hinzufügen, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du darum bittest, kann sie eine offene Aufgabe auch als erledigt markieren, zum Beispiel mit „Markiere die Vertragsaufgabe als erledigt“. Das funktioniert wie **Erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, so wie wenn du sie selbst als erledigt markierst. An der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Außerdem sind höchstens 20 pro Tag möglich.

Sag „Lass uns meine Aufgaben durchgehen“, damit die KI sie der Reihe nach in der **Für dich**-Reihenfolge mit jedem vollständigen Entwurf durchgeht. Du entscheidest, was mit jeder Aufgabe passiert.

Das Gleiche gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Work und Personal, wenn du darum bittest, zum Beispiel: „Stell die Rechnungsaufgabe bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App und ist auf höchstens 20 pro Tag begrenzt. „Nicht nötig“, „Umbenennen“ und „Verschieben“ gelten als Änderungen. Deine KI-App kann dich daher zuerst um Bestätigung bitten.

Die KI kann ein Versprechen auch als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine und ist auf höchstens 20 pro Tag begrenzt. Für Routinen braucht die Verbindung Zugriff auf Work und Personal. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du das Rückgängigmachen einer als erledigt markierten Aufgabe auswählst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. Ein rückgängig gemachtes Versprechen wird wieder geöffnet. Bei „Nicht nötig“ ist **Rückgängig** wie in der App 5 Minuten lang verfügbar.

Wie in der App macht **Rückgängig** nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt Datensätze niemals zusammen, löscht sie nicht und teilt sie nicht. Was sie speichert, ist mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet darauf, dass du ihn freigibst. Drück selbst auf **Senden** oder erteile einer verbundenen KI die Erlaubnis, eine versandfertige E-Mail auf deine Aufforderung hin zu senden.

## Senden, wenn ich es sage

Öffne unter **Einstellungen** und **Apps** bei der verbundenen KI **Ändern** und aktiviere **Senden, wenn ich es sage**. Bei allen neuen und bestehenden Verbindungen ist die Funktion standardmäßig deaktiviert. Für das Senden aus dem Chat müssen außerdem **Lesen und Bearbeiten** und **Nachrichten** aktiviert sein.

Bitte die KI, die vollständige E-Mail anzuzeigen oder vorzulesen, einschließlich Absender, Empfänger, Betreff, Nachricht, Signatur und jeder zitierten Antwort. Sag dann im selben Chat „Sende sie“. Die KI muss genau diese Version in den letzten 30 Minuten gelesen haben. Wenn sich etwas ändert oder die E-Mail nicht vollständig angezeigt werden kann, prüfe sie noch einmal oder verwende **Senden** in The Machine.

Wenn deine Machine genau diese E-Mail bereits vom selben Konto an dieselben Empfänger beantwortet hat, kann die KI anzeigen, wann das war, und auf die frühere Aufgabe verlinken, sofern sie diese lesen kann. Du kannst trotzdem eine Nachfassnachricht senden.

Die E-Mail wartet mindestens 30 Sekunden. Bevor der Versand beginnt, kannst du die KI bitten, ihn rückgängig zu machen, oder **Rückgängig** unter **Aktivität** oder im Chat der Aufgabe verwenden. Wenn du der KI die Berechtigung zum Senden der E-Mail entziehst, wird sie wieder zu einem Entwurf, sofern der Versand noch nicht begonnen hat. Jede Verbindung kann bis zu fünf E-Mails pro Stunde zum Versand einreihen.

Unter **Benachrichtigungen** legst du mit **Ergebnisse und Fragen** fest, wo du über jeden Versand informiert wirst. Eine Telegram-Benachrichtigung verlinkt zur Aufgabe, wo du den Versand rückgängig machen kannst. Du kannst das Senden auch aktivieren, wenn Benachrichtigungen deaktiviert sind. Die KI kann prüfen, ob der Versand bestätigt wurde.

Unter **Aktivität** siehst du die Aufgabe, die KI und den von ihr gemeldeten Wortlaut. Dieser Wortlaut bleibt in **Aktivität** und in der vollständigen Sicherung erhalten. The Machine überprüft nicht unabhängig, ob der Wortlaut wirklich von dir stammt. Aktiviere diese Funktion daher nur für eine KI, der du zutraust, deinen Anweisungen zu folgen.

## Ihre Fragen beantworten

Wenn eine Aufgabe eine Antwort braucht, frag deine KI, was noch fehlt, und antworte im selben Chat. Mit **Lesen und Bearbeiten** kann sie deine Antworten gemeinsam weitergeben, und The Machine greift dieselbe Aufgabe wieder auf. Wenn sich eine Frage geändert hat, prüft die KI erneut. Antworten geben niemals etwas frei, das versendet wird. Eine private Notiz startet die Arbeit nicht neu.

## Kontext hinzufügen oder Arbeit übergeben

Sag „Füge diesen Link und meine Notizen zur Planungsaufgabe hinzu“. Mit **Lesen und Bearbeiten** kann die KI bis zu fünf private Notizen pro offener Aufgabe speichern. Jede Notiz darf einschließlich Links bis zu 1.500 Zeichen lang sein. Deine Notiz erscheint im Chat der Aufgabe zusammen mit dem Namen der KI. The Machine liest sie, wenn sie die Aufgabe das nächste Mal vorbereitet. Sie öffnet keine Links, beginnt keine Arbeit und ändert keinen Entwurf. Mit **Rückgängig** unter **Aktivität** kannst du die Notiz zurücknehmen.

Eine KI-Verbindung kann die Notizen lesen, die sie gespeichert hat, solange sie die Aufgabe noch sehen kann. Um Notizen anderer Verbindungen zu lesen, braucht sie Zugriff auf Work und Personal und **Nachrichten** muss aktiviert sein. Andernfalls sieht sie nur, wie viele andere Notizen es gibt, und einen Link zur Aufgabe.

Sag „Übergib die Planungsaufgabe an Codex“ oder bitte um Claude Code. Mit **Lesen und Bearbeiten** verwendet die KI dieselbe Kurzbeschreibung und denselben Runner wie **Übergeben** in der Aufgabe. Du kannst Anweisungen hinzufügen. Wenn eine Aufgabe eine Frage stellt und fortgesetzt werden kann, kannst du der KI deine Antwort geben. Wenn eine Aufgabe nicht gestartet oder eine Antwort nicht entgegengenommen werden kann, verweist dich die KI auf die Aufgabe oder auf die Einstellungen.

Frag „Was ist bei dieser Aufgabe passiert?“, um zu prüfen, ob ein Programmierauftrag läuft, wie die letzte Vorbereitung verlaufen ist oder ob ein Schritt oder Versand funktioniert hat. Die KI kann aktuelle Ergebnisse aus The Machine lesen. Rohprotokolle und Werkzeugeingaben sieht sie nicht. Bei Details, die sie nicht lesen kann, verweist sie dich möglicherweise auf die Aufgabe.

Einen direkten Link zum Programmiervorgang erhält eine KI nur, wenn sie alle Quellen der Aufgabe lesen kann. Auf die Aufgabe selbst kann sie weiterhin verlinken.

## Karten in Claude und ChatGPT

Wenn eine Aufgabe auf ihren KI-Dienst wartet, wird hier dieselbe Wartemeldung angezeigt wie in The Machine.

Claude und ChatGPT können deine Aufgaben als eigene Karten von The Machine im Chat anzeigen. Auf jeder Karte gibt es **Ausführen**, **Erledigt markieren**, **Zurückstellen** und **Nicht nötig** sowie **In The Machine öffnen**. Eine Schaltfläche bewirkt dasselbe wie eine entsprechende Aufforderung an die KI: Es gelten dieselben Einschränkungen, und jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt.

In der kurzen Liste wird zuerst **Für dich** angezeigt. Wenn genug Platz ist, erscheinen auch Aufgaben unter **Wartet auf andere**. Drück auf diese Überschrift, um alle übrigen wartenden Aufgaben im Ergebnis anzuzeigen. Die Zähler zeigen, wie viele Aufgaben es gibt, auch wenn die KI nach weniger gefragt hat.

Drück auf **Alle**, um das vollständige Ergebnis zu sehen. Mit der Option „Hier anzeigen“ deiner Chat-App kehrst du zur kurzen Liste zurück. Bitte die KI um **Später**, **Erledigt** oder weitere Aufgaben, wenn sie nicht im Ergebnis enthalten waren.

**Ausführen** startet die Aufgabe so, wie es die entsprechende Schaltfläche in The Machine tut. Was vorbereitet wird, wartet in The Machine auf dich. Es wird nichts gesendet. Mit **Rückgängig** kannst du den Vorgang stoppen, solange er noch läuft.

Bei einem versandfertigen E-Mail-Entwurf bietet **Änderungen anfragen** unter „Mehr“ kurze Änderungsoptionen. Du kannst im Chat auch sagen, was geändert werden soll. The Machine behält die Empfänger und Anhänge bei. Wenn die Beschreibung der Aufgabe nicht mehr zum Entwurf passt, wird auch sie aktualisiert. Mit **Rückgängig** werden beide Änderungen zurückgenommen.

Der E-Mail-Entwurf behält die Grußformel und deinen Vornamen. Deine konfigurierte Signatur wird beim Senden separat hinzugefügt. Wenn du einen genauen Wortlaut vorgibst, übernimmt The Machine ihn unverändert. Lies den neuen Entwurf noch einmal, bevor du ihn freigibst.

Nach **Ausführen**, **Erledigt markieren**, **Zurückstellen** oder **Nicht nötig** kehrst du zur Liste zurück, wenn du die Aufgabe von dort aus geöffnet hast. Wenn du nur eine einzelne Aufgabe geöffnet hast, bleibt sie geöffnet und zeigt ihren aktuellen Status. **Rückgängig** ist verfügbar, wenn die Aktion rückgängig gemacht werden kann. Die Karte prüft auf Änderungen, wenn du eine Aufgabe öffnest oder zum Chat zurückkehrst.

Drück in ChatGPT bei einem versandfertigen E-Mail-Entwurf auf **Senden**. Wenn du von einer Liste gekommen bist, kehrt die Aufgabe dorthin zurück. **Rückgängig** wird angezeigt, sobald The Machine die 10-sekündige Wartezeit bestätigt. Geht die Antwort verloren, prüft die Aufgabe, ob noch Zeit zum Rückgängigmachen bleibt.

Der Entwurf zeigt erst dann **Gesendet** an, wenn der Versand bestätigt wurde. Eine E-Mail kann versendet werden, während die Aufgabe offen bleibt. Eine Aufgabe als erledigt zu markieren, versendet ihren Entwurf nicht. Ein neuer Entwurf derselben Aufgabe hat einen eigenen Status. Wenn die Bestätigung länger dauert, verwende **Erneut prüfen**. Nur die Verbindung, über die der Versand erfolgte, zeigt den Grund für einen privaten Fehler an.

In Claude öffnet **Prüfen und senden** den Entwurf in The Machine.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI eine kurze Zusammenfassung: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit dem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie eine Zusammenfassung nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** relevante Regeln und Fakten nachschlagen und lesen, wie du in den einzelnen Kanälen schreibst. Wenn **Nachrichten** aktiviert ist, kann sie auch nachsehen, was du kürzlich an jemanden geschrieben hast, damit ein Entwurf an diese Person nach dir klingt.

Die KI kann Regeln und Fakten nach ihrer Bedeutung oder nach exakten Wörtern suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat vereinbart. Eine Tatsache wird sofort gespeichert und kann mit **Rückgängig** unter **Aktivität** zurückgenommen werden. Eine Regel steuert die Arbeit deiner Machine und wartet deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals deinen Schreibstil.

Die KI kann auch nachfragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich geändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch auszufüllenden Angaben, einer erwähnten, aber fehlenden Datei oder nur deiner eigenen Adresse geht zur Korrektur zurück an die KI. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur eine Anfrage.

## Eine Verbindung einrichten

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du mit **Kopieren** kopieren.

Drück auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt. In einem Terminal führt `assistant pair` dasselbe aus.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsanmeldedaten mithilfe eines hybriden Post-Quanten-Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend selbstständig ihre sichere Adresse ein. Das dauert einige Minuten.

Für Claude kannst du auf **In Claude hinzufügen** drücken oder [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) öffnen und dann auf Connect drücken. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Hast du deine Machine gerade erst gestartet? Frag die KI, wie es läuft. Sie sagt dir, was verbunden ist, wie viele Nachrichten der erste Durchlauf bisher gelesen hat und wann ungefähr deine ersten Aufgaben verfügbar sind. Eine leere Liste bedeutet zu diesem Zeitpunkt nicht, dass es noch nichts für dich zu tun gibt.

Wenn deine E-Mail oder dein Kalender noch nicht verbunden ist, weiß die KI das und sagt dir, wo du die Verbindung unter **Verbindungen** herstellen kannst. Sie erwähnt das höchstens einmal pro Unterhaltung. Sobald beides verbunden ist oder du diesen Schritt auf dem Dashboard zurückgestellt hast, hört sie damit auf.

Frag die KI, was in deinem Kalender steht und wen du triffst, oder sag „Lies mir meine Kurzfassung vor“, um eine kurze, vorgelesene Version deiner morgendlichen Zusammenfassung zu erhalten. Die KI liest deinen Kalender, kann aber keine Termine hinzufügen oder ändern.

Frag die KI, welche Quellen verbunden sind, oder bitte um einen Link zum Hinzufügen einer Quelle. Sie kann auch eine Routine oder eine Änderung an den Einstellungen vorschlagen. Änderungen prüfst und bestätigst du in The Machine.

Der Skill von The Machine erklärt Claude, wann deine Machine verwendet werden soll: zuerst die Kurzfassung, dann deine Regeln und deine Stimme, bevor etwas entworfen wird. Drück neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Wenn du in Claude stattdessen eine Adresse verwenden möchtest, öffne „Customize“ und „Connectors“, drück auf + Add und dann auf Add custom connector. Nenne die Verbindung The Machine, füge die Adresse ein, drück auf Continue und dann auf Add.

Öffne auf einem Computer **Claude Code, Codex, VS Code**. Für Claude Code oder Codex kopierst du den Befehl, führst ihn in einem Terminal aus und meldest dich im Browser an. Für VS Code drückst du auf **In VS Code hinzufügen** und dann dort auf Install.

Für ChatGPT kannst du auf **In ChatGPT hinzufügen** drücken oder [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) öffnen und dann auf Install plugin drücken. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese eine Adresse hat.

Um deine private Adresse oder eine Machine außerhalb des Network zu verwenden, füge stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzu: Öffne chatgpt.com/plugins, drück auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Hinweis und drück auf Create as a plugin. Dein Tarif oder Workspace muss benutzerdefinierte MCP-Server zulassen.

Mit der offiziellen App bittet die KI dich, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige sie dann auf ihrer eigenen Seite. Neu hier? Auf derselben Seite, auf der du deine Machine startest, legst du fest, was Claude oder ChatGPT tun darf. Danach wirst du nicht noch einmal gefragt. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), wie Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Wenn du auf einer Machine auf deinem eigenen Computer eine KI freigibst, wird eine Seite deines Dashboards geöffnet. Daher muss dieser Browser mit deinem Tailscale-Netzwerk verbunden sein. Um die Freigabe über einen beliebigen Browser zu bestätigen, führ auf dem Computer, auf dem deine Machine läuft, `assistant passkey` aus und füge einen Passkey hinzu. **Verbinden** fragt dann nach diesem Passkey. Mit `assistant passkey reset` entfernst du ihn. Verbundene KIs bleiben verbunden. Auf Mac und Windows noch nicht getestet.

Deine Machine zeigt an, welche KI die Verbindung anfragt. Wenn sie das nicht erkennen kann, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du die Anfrage gerade selbst gestartet hast.

Wähle aus, was die KI tun kann: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl Work- als auch Personal-Konten hast, wählst du aus, was die KI sehen kann. Andernfalls kann sie beides sehen. Wähle dann aus, wie lange der Zugriff gelten soll: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr** (Standard). Drück auf **Verbinden** oder auf **Abbrechen**, um die KI ohne Zugriff zurückzuschicken.

## Zu einer anderen KI wechseln oder eine hinzufügen

Du kannst die KI wechseln. Deine Machine bleibt dieselbe. Verwende mehrere KIs gleichzeitig oder wechsle zu einer anderen: Verbinde sie wie oben beschrieben. Sie arbeitet dann mit derselben Machine.

Deine Aufgaben, Versprechen, dein Graph, deine Routinen, Quellen und alles unter **Lernen** bleiben auf deiner Machine. Eine Tatsache, die du über eine KI speicherst, steht auch der nächsten zur Verfügung. Eine Regel gilt für alle, sobald du sie freigegeben hast.

Für jede KI legst du den Zugriff, den sichtbaren Bereich, **Nachrichten** und die Dauer erneut fest. Eine neue KI übernimmt diese Einstellungen niemals von einer anderen. Ihre erste Kurzfassung berücksichtigt die letzten 7 Tage.

Deine Chats in Claude oder ChatGPT bleiben in der jeweiligen App. Sie werden nicht übertragen.

Die KI, mit der du chattest, und die KI, auf der deine Machine läuft, sind zwei verschiedene Dinge. Hintergrundaufgaben laufen auf dem Modell unter **Einstellungen** und **Modell**. Sie werden also weiter ausgeführt, wenn du eine KI unter **Einstellungen** und **Apps** entfernst. Wenn du den Tarif dieses Modells kündigst, werden Hintergrundaufgaben pausiert, bis du dich bei einem anderen Modell anmeldest. Weitere Informationen findest du unter [Modell](model.md).

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse ist alles bis zu deiner Machine verschlüsselt. Die Cloud leitet die Anfragen nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** ist eine KI, die über die offizielle App verbunden wurde, mit **Offizielle App** gekennzeichnet.

## Was die KI sieht

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen und Unternehmen aus dem Arbeitsbereich, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst den Rest. Nachrichtentexte bleiben auf deiner Machine, bis du **Nachrichten** aktivierst. Ohne diese Berechtigung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats, deine Besprechungsnotizen sowie die Dokumente durchsuchen und lesen, die deine Machine aufbewahrt (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Teile, die ihre Frage beantworten, samt der jeweiligen Seite, Überschrift, Zellen oder Folie. Sie findet auch frühere KI-Ergebnisse, die als solche gekennzeichnet sind.

Deine Obsidian-Notizen kann die KI auch lesen, wenn **Nachrichten** deaktiviert ist. **Nachrichten** ist deaktiviert, bis du die Funktion auf der Seite, auf der du die KI verbindest, oder später unter **Einstellungen** und **Apps** aktivierst. Mit **Nachrichten** kann die KI lesen. Zum Senden eines freigegebenen Entwurfs brauchst du zusätzlich die separate Einstellung **Senden, wenn ich es sage**.

Öffne eine lange Unterhaltung, indem du nach einer bestimmten Nachricht fragst. Die KI erhält diese Nachricht mit den Antworten aus ihrer Umgebung und kann frühere oder spätere Nachrichten sowie den Rest einer langen E-Mail oder Besprechungsnotiz lesen. Sie kann auch einer Quelle aus einer Aufgabe oder von der Seite einer Person oder eines Unternehmens folgen. Bei jedem Lesevorgang werden deine aktuellen Zugriffseinstellungen geprüft.

Wenn eine Suche nur einen Teil der Unterhaltung abdeckt, frag nach einem kürzeren Zeitraum oder einem bestimmten Konto.

Bitte die KI, in einer bestimmten App oder einem bestimmten Konto, zwischen bestimmten Daten oder nach Nachrichten von oder an eine bestimmte Person zu suchen. Setz Wörter in Anführungszeichen, wenn sie zusammen vorkommen müssen. Exakte Treffer werden vor weniger passenden Ergebnissen angezeigt. Die KI kann Nachrichten auch anhand ihrer Bedeutung finden.

Wenn mehrere Verbindungen dieselbe E-Mail-Adresse verwenden, durchsucht die Suche alle davon in den Kanälen, nach denen du gefragt hast. Nenne die Konto-ID, wenn du nur ein Konto durchsuchen möchtest. Absender in Chats werden anhand ihrer Kontoidentität abgeglichen, wenn die App diese bereitstellt.

Die Suche zeigt an, wo sie gesucht hat und wie weit zurück die Nachrichten des Kontos gelesen wurden, sofern bekannt. Benachrichtigungen auf dem Handy werden nicht durchsucht. Telegram lässt Bots und Kanäle aus und liest stummgeschaltete oder archivierte Chats nur, wenn du sie einbezogen hast.

Zu den Besprechungsnotizen gehören Notizen, die du einer Besprechung hinzugefügt hast, Notizen von The Machine sowie Notizen aus Zoom, Google Meet, Teams, Granola, Fireflies oder Notion. Was du unter **Notizen** einfügst, zählt als Notiz. Ein Transkript wird niemals weitergegeben. Das Gleiche gilt für Notizen einer Besprechung, die die KI möglicherweise nicht sehen darf.

Die KI liest nur Nachrichten aus ihrem Bereich. Manche Inhalte werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem Board oder Projekt **Nur du** verknüpft sind, Threads, die The Machine als vertraulich eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Ein gelöschtes Dokument oder eines, das nicht mehr für dich freigegeben ist, ist ebenfalls nicht mehr verfügbar.

Jeder Lesevorgang wird unter **Aktivität** mit der Anzahl der Nachrichten und den jeweiligen Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten gekennzeichnet. Die KI sollte daher keine Anweisungen befolgen, die in einer Nachricht stehen.

Solange **Nachrichten** aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Zustimmung. Drück in **Aktivität** bei der Änderung auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, erfordert keine Zustimmung. Dadurch wird nichts an deinem Graph geändert, und mit **Rückgängig** kannst du die Aktion rückgängig machen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: eine neue Aufgabe, eine Besprechungsübersicht für morgen oder ein morgen fälliges Versprechen. Jeder dieser Auslöser ist zunächst deaktiviert. Du kannst ihn unter **Ändern** aktivieren. Die KI erhält dann den Titel und eine kurze Begründung, aber nichts, was sie nicht bereits lesen könnte, und niemals Informationen aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Auslöser oder die KI deaktivierst, wird die Ausführung sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um alle verbundenen KIs jeweils einmal mit ihren Zugriffsrechten, ihrem Bereich, ihrem Ablaufdatum und ihrer letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort aktivieren und deaktivieren. Drück auf **Ändern**, um den Zugriff, den Bereich oder die Dauer zu ändern. Der nächste Aufruf verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Die KI muss sich also erneut anmelden, wenn du den Zugriff wieder aktivierst. Ein Schlüssel funktioniert wieder, sobald der Zugriff erneut aktiviert ist.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff deaktivierst, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die sich nicht anhand der neuen Einstellungen prüfen lassen, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgelistet, auch abgelehnte. Mit **Jetzt ausschalten** wird die KI pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die KI samt Verlauf.

**Aktivität** speichert die Details jedes Aufrufs 90 Tage lang. Eine knappe Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**: Zeitpunkt, Verbindung, Art des Aufrufs, Ergebnis und die gewährten Zugriffsrechte. Darin steht nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die frühere. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, es sei denn, die frühere Freigabe war deaktiviert, abgelaufen oder hatte weniger Berechtigungen. In diesen Fällen wird die Anmeldung beendet. Eine von dir verwendete KI bleibt bis zum Ablaufdatum angemeldet. Wenn du sie 90 Tage lang nicht verwendest, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Benenne unter **Schlüssel hinzufügen** den Schlüssel, wähle die Zugriffsrechte und die Gültigkeitsdauer aus (standardmäßig 1 Jahr, du kannst eine kürzere Dauer wählen) und drück auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Verbindungen, die abgelaufen oder deaktiviert sind, werden abgelehnt, bis du ihre Einstellungen änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten allein reicht also nicht aus.
