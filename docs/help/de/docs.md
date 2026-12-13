---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 295f031ff9bbe8dd
---
## Was die Machine liest

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Die Machine erfasst:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Den Text der Word-Dateien in deinem eigenen OneDrive, den die Machine als Wissen speichert (siehe unten).

Beim ersten Sync werden die letzten 7 Tage erfasst. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Ein Kommentar, bei dem du gefragt bist, wird zu einer Aufgabe.

## Was die Machine speichert

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst dafür nichts einschalten.

- Aus Microsoft OneDrive: Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Auf den Rest deines Drive kann sie nicht zugreifen. Wenn du Zugriff auf dein gesamtes Drive gewährst, erfasst sie auch deine Sheets (das erste Tabellenblatt) und Slides.

Die Machine hält die Dokumente aktuell: Änderungen werden übernommen, sobald ein Dokument etwa 15 Minuten lang nicht mehr bearbeitet wurde. Ältere Dokumente werden nach dem ersten Sync ebenfalls nach und nach übernommen.

Du findest sie über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem passenden Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nie von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben wird, entfernt deine Machine den Text und die Kommentare.

Dateien, die andere mit dir in OneDrive teilen, Dateien in geteilten Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft stellt diese Dateien ab November 2026 nicht mehr in der Liste bereit. Geteilte Dateien und Erwähnungen in den Dateien anderer erreichen deine Machine dann nur noch über die E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine Aufgabe, die aus so einer E-Mail entsteht, öffnet die E-Mail. Über die Schaltfläche darin kannst du die Datei öffnen. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erfasst.

## Was die Machine tun kann

Wenn für eine Aufgabe der Text eines Dokuments benötigt wird, liest deine Machine dieses Dokument nur während der Bearbeitung der Aufgabe. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und stellt dir den Link dazu bereit. Sie durchsucht keine SharePoint-Websites und keine Dateien, die mit dir geteilt wurden. Den Text aus gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf auf einen Kommentar erstellen. Word bietet keine Möglichkeit, Antworten von außen zu posten. Deshalb musst du den Entwurf in Word einfügen.

Sie nimmt nie einen Vorschlag an, löst nie einen Kommentar auf, teilt nie eine Datei und ändert nie ein Dokument ohne dein OK.

Wenn du die Machine nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest sie nur die Dateien, die für deine Aufgaben benötigt werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Dokument zu teilen oder den Link zu senden, wartet auf dein OK.
- Eine Änderung an einem bestehenden Dokument bereitet sie nur vor. Wähle **„Änderungen prüfen“**, um jeden Absatz vorher und nachher zu sehen, und dann **„Speichern“**. Eine Änderung, die du im Chat der Aufgabe anforderst, nimmt sie sofort vor.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es inzwischen jemand geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein klares Ja.
- Wenn Microsoft oder Google ein neues Dokument ablehnt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es erneut versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv und unterstrichen, Links, Überschriften, Aufzählungen und nummerierte Listen, Seitenumbrüche sowie den Abstand nach Absätzen. Bei einem neuen Google Doc wird dieser Abstand automatisch eingefügt. **Änderungen prüfen** zeigt jede Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, etwa einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des Unternehmens gespeichert, nie in einem persönlichen Konto. Auf deinem eigenen Computer kann auch ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, neue Google Docs erstellen. Wenn kein passendes Konto verbunden ist, erklärt die Aufgabe, was du für den Bereich Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Dokumentlink, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitungsfunktion ist enthalten, wenn du die Verbindung herstellst. Bei einer älteren Verbindung, die nur lesen kann, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Wähle sie einmal aus und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich einmal um Erlaubnis, deine Dateien zu lesen und zu ändern, auch solche, die mit dir geteilt wurden. Jede Änderung wartet weiterhin in der jeweiligen Aufgabe auf dein OK. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Erlaubnis später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** die Meldung **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbindung herstellen

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto verbunden ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive**.
- Wähle **Mit Microsoft anmelden** und erlaube den Zugriff zum Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** auswählst und Microsoft keine Bearbeitung erlaubt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs**. Google bittet dich um Erlaubnis, die Dokumente anzusehen und zu bearbeiten, auf die du die Machine hinweist, und neue Dokumente zu erstellen. Gmail muss nicht verbunden sein und dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google Doc lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, aber nur während der Bearbeitung dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn in einem Aufgabenbereich mehr als eine Google-Docs-Verbindung eingerichtet ist, liest und ändert die Machine eine Datei über eine Verbindung, mit der sie die Datei öffnen und möglicherweise ändern kann.

Wie oben beschrieben, speichert die Machine den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, geteilte Dateien und Vorschläge sieht sie nur bei Dokumenten, die sie erstellt hat. Dafür müsste sie Zugriff auf dein gesamtes Drive haben, den sie nicht anfragt.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs die Option **Zugriff auf Sheets und Slides erlauben** angezeigt wird, wähle sie aus und erlaube beides. Google bittet dich um Erlaubnis, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu geben. Sie kann diese nicht ändern.

Danach liest deine Machine auch Google-Sheets- oder Slides-Dateien, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurden, aber nur während der Bearbeitung dieser Aufgabe:

- Bei einem Sheet liest sie zuerst das verlinkte Tabellenblatt oder die verlinkten Zellen, danach die übrigen Tabellenblätter, bis zu 2.000 Zellen. Formeln werden als Werte angezeigt. Ausgeblendete Tabellenblätter werden nur gelesen, wenn auf sie verlinkt oder ausdrücklich danach gefragt wird.
- Bei Slides liest sie den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie gelesen hat, kann sie auch eine Sheet- oder Slides-Datei ändern, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde. Dabei geht sie wie bei einem Dokument vor: Sie bereitet die Änderung nur vor, **„Änderungen prüfen“** zeigt sie an, und geschrieben wird erst, wenn du **„Speichern“** auswählst.

Google erlaubt ihr nur, die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Wähle die Option aus, wähle die Datei im Google-Fenster aus, kehre dann zurück und wähle **Speichern**. Das musst du für jede Datei einmal tun.

- In einem Sheet kann sie neue Zellwerte eintragen, Zeilen unter der letzten Zeile hinzufügen oder ein Tabellenblatt erstellen. Für jede Zelle wird der vorherige und der neue Wert angezeigt. Werte werden als Text eingetragen. Eine Formel wird nur dann als Formel eingetragen, wenn es in der Aufgabe so angegeben ist.
- In Slides kann sie Text auf einer Folie ersetzen und vorher und nachher anzeigen oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand in der Zwischenzeit die Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welches Tabellenblatt, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für eine andere Person freigegeben, gelöscht oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einem Google Doc, Sheet oder Slides führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine in einem dort angemeldeten Gmail-Konto, das bereits Zugriff auf Drive hat, ein neues Google Doc erstellen. Deine anderen Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird Google Docs für dieses Konto angezeigt. Sie kann auch ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest außerdem Google-Sheets- oder Slides-Dateien, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurden, wenn dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google nie nach weiteren Berechtigungen und ändert die Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere die Google-Sheets- oder Slides-API im Google-Projekt dieses Kontos.

## Personen und Projekte

Bei jedem gespeicherten Dokument zeigt die Machine auch, wo es hingehört:

- Auf der Seite der Person, der das Dokument gehört oder die es zuletzt bearbeitet hat, und auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei, nie aus der Liste der Personen, mit denen sie geteilt wurde.
- Auf der Projektseite, wenn in den Nachrichten des Projekts auf das Google Doc verlinkt wird oder der Titel des Dokuments dem Projektnamen entspricht. Word-Dateien werden nur anhand ihres Titels einem Projekt zugeordnet.
- Bei der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder dieses Projekt geht.

Auf der Seite eines Eintrags werden die Dokumente unter **Dokumente** aufgeführt, mit der neuesten Bearbeitung zuerst. Jedes Dokument lässt sich in Google Docs oder Word öffnen.

Ein privates Dokument wird nie auf einer Seite aus dem Bereich Arbeit angezeigt und gelangt nie in eine Aufgabe aus diesem Bereich. Ein Dokument aus dem Bereich Arbeit wird nie auf einer privaten Seite angezeigt. Dokumente werden nicht in den Graph deines Teams aufgenommen.

## Arbeit oder Privat

Die Machine ordnet ein Dokument wie E-Mails der Kennzeichnung Arbeit oder Privat seiner Verbindung zu. Dokumente aus dem Bereich Arbeit können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente werden nie dort aufgenommen.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Die Machine liest dann keine neuen Inhalte mehr. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
