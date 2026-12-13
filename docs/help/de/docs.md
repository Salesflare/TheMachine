---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: f737759347b1c7d6
---
## Was sie liest

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Sie ruft Folgendes ab:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Den Text der Word-Dateien in deinem eigenen OneDrive. Sie behält ihn als Wissen (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Ein Kommentar, der deine Aufmerksamkeit braucht, wird zu einer Aufgabe.

## Was sie speichert

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst dafür nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Den Rest deines Drive sieht sie nicht.

Sie hält die Dokumente aktuell: Eine Änderung wird übernommen, sobald das Dokument etwa 15 Minuten lang nicht bearbeitet wurde. Nach dem ersten Abgleich werden auch ältere Dokumente nach und nach übernommen.

Du findest sie über die Suche. Für eine Aufgabe werden nur Dokumente aus dem zugehörigen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nie von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht oder in den Papierkorb verschoben wird, nicht mehr für dich freigegeben ist oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt.

Word-Dateien, die andere für dich freigeben, Dokumente in geteilten Ablagen, Sheets, Slides und PDFs werden nicht gespeichert. Deine Machine liest sie nur, wenn eine Aufgabe sie braucht.

## Dateien, die andere für dich freigeben

Microsoft listet diese ab November 2026 nicht mehr auf. Freigaben und Erwähnungen in den Dateien anderer erreichen deine Machine dann nur noch über Microsofts eigene E-Mails. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails eingeschaltet. Eine daraus erstellte Aufgabe öffnet die E-Mail. Über die Schaltfläche darin wird die Datei geöffnet. Eine Freigabe oder Erwähnung ohne E-Mail wird nicht erkannt.

## Was sie tun kann

Wenn eine Aufgabe den Text eines Dokuments braucht, liest deine Machine nur dieses Dokument und nur während sie an der Aufgabe arbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Sie sucht außerdem nach Dateien aller Art in deinem eigenen OneDrive und gibt dir den Link dazu. Sie durchsucht keine SharePoint-Websites und keine Dateien, die für dich freigegeben wurden. Den Text eines gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf auf einen Kommentar erstellen. Word bietet keine Möglichkeit, Antworten von außerhalb zu posten. Deshalb kopierst du den Entwurf in Word.

Sie nimmt nie einen Vorschlag an, löst keinen Kommentar auf, gibt keine Datei frei und ändert kein Dokument ohne dein OK.

Wenn sie nur Aufgaben ausführen soll, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest sie nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Dokument freizugeben oder den Link dazu zu senden, wartet auf dein OK.
- Änderungen an einem vorhandenen Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anfragst, führt sie sofort aus.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es inzwischen jemand geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google das Erstellen eines neuen Dokuments ablehnt, erklärt die Aufgabe den Grund und zeigt **Prüfen und erstellen** an, damit du es noch einmal versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungen und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. Bei einem neuen Google Doc wird dieser Abstand automatisch hinzugefügt. Unter **Änderungen prüfen** siehst du jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des Unternehmens gespeichert, nie in einem persönlichen Konto. Auf deinem eigenen Computer kann ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, ebenfalls neue Google Docs erhalten. Wenn kein Konto passt, erklärt die Aufgabe, was du für den Bereich Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit einem Link dazu, bleibt die Aufgabe offen und erstellt dafür einen Entwurf, der auf dein OK wartet.

Die Bearbeitungsfunktion ist Teil der Verbindung. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke sie einmal und bestätige die Freigabe.

## Welche Berechtigungen sie anfragt

Microsoft bittet dich um ein OK, damit deine Machine deine Dateien lesen und ändern darf, auch Dateien, die für dich freigegeben wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Berechtigung später entziehst, zeigt Microsoft OneDrive unter **Verbindungen** den Hinweis **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbindung herstellen

Auf einer gehosteten Machine oder auf deinem eigenen Computer, wenn er mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft keine Bearbeitung zulässt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, deiner Machine zu erlauben, die Dokumente zu sehen, auf die du sie verweist, sie zu bearbeiten und neue Dokumente zu erstellen. Gmail muss nicht verbunden sein und dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google Doc lesen, auf das in den Nachrichten einer Aufgabe verlinkt wird oder das du in den Chat der Aufgabe einfügst. Sie tut das nur, während sie an der Aufgabe arbeitet.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn im Bereich einer Aufgabe mehrere Google-Docs-Verbindungen bestehen, liest und ändert deine Machine eine Datei über eine Verbindung, die sie öffnen und gegebenenfalls ändern kann.

Wie oben beschrieben, speichert sie den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, Freigaben und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Für mehr Zugriff bräuchte sie Zugriff auf dein gesamtes Drive. Danach fragt sie aber nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs die Option **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke sie und erlaube den Zugriff auf beides. Google bittet dich, deiner Machine zu erlauben, deine Sheets- und Slides-Dateien zu sehen. Ändern kann sie diese nicht.

Danach liest deine Machine auch eine Google-Sheets- oder Slides-Datei, auf die in den Nachrichten einer Aufgabe verlinkt wird oder die du in den Chat der Aufgabe einfügst. Sie tut das nur, während sie an der Aufgabe arbeitet:

- Bei einem Sheet zuerst den verlinkten Tab oder die verlinkten Zellen, dann die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verlinkt wird oder darum gebeten wird.
- Bei Slides den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, kann sie auch ein Sheet oder eine Slides-Datei ändern, auf die in einer Aufgabe verlinkt wird oder die du in den Chat einfügst. Dabei geht sie wie bei einem Dokument vor: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an und erst wenn du **Speichern** drückst, wird etwas geschrieben.

Google erlaubt ihr, nur die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Drücke die Schaltfläche, wähle die Datei im Google-Fenster aus, kehre dann zurück und drücke **Speichern**. Das musst du für jede Datei einmal tun.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen unterhalb der letzten Zeile oder ein neuer Tab. Für jede Zelle werden vorher und nachher angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das vorgibt.
- In Slides: Text auf einer Folie ersetzen, mit Vorher-nachher-Ansicht, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn inzwischen jemand diese Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für jemand anderen zugänglich ist, gelöscht wurde oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einem Google Doc, Sheet oder einer Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google Doc in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Deine anderen Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird Google Docs für dieses Konto angezeigt. Sie kann auch ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest außerdem eine Google-Sheets- oder Slides-Datei, auf die in einer Aufgabe verlinkt wird oder die du in den Chat einfügst, wenn dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Google fragt sie nie nach weiteren Berechtigungen und sie ändert die Dateien dort nicht. Wenn Google den Zugriff ablehnt, aktiviere die Google-Sheets- oder Slides-API im eigenen Google-Projekt dieses Kontos.

## Personen und Projekte

Jedes gespeicherte Dokument zeigt auch, zu wem oder was es gehört:

- Auf der Seite der Person, der es gehört oder die es zuletzt bearbeitet hat, und auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei, nie aus den Angaben dazu, mit wem sie geteilt wurde.
- Auf der Seite eines Projekts, wenn in dessen Nachrichten ein Link zum Google Doc steht oder der Titel des Dokuments dem Projektnamen entspricht. Word-Dateien werden nur anhand ihres Titels einem Projekt zugeordnet.
- In der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder dieses Projekt geht.

Auf der Seite eines Datensatzes werden sie unter **Dokumente** aufgelistet, beginnend mit der zuletzt bearbeiteten Datei. Jede Datei wird in Google Docs oder Word geöffnet.

Ein persönliches Dokument wird nie auf einer Arbeitsseite angezeigt und erreicht nie eine Aufgabe aus dem Bereich Arbeit. Ein Dokument aus dem Bereich Arbeit wird nie auf einer persönlichen Seite angezeigt. Dokumente erscheinen nicht im Graph deines Teams.

## Arbeit oder privat

Die Dokumente übernehmen die Kennzeichnung Arbeit oder Privat ihrer Verbindung, wie bei E-Mails. Dokumente aus dem Bereich Arbeit können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Persönliche Dokumente gelangen nie dorthin.

## Verbindung trennen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Deine Machine beendet das Lesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
