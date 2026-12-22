---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 3294287640404a79
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien auf OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Dabei werden folgende Inhalte übernommen:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Ein Kommentar, für den du etwas tun musst, wird zu einer Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst dafür nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Den Rest deines Drive sieht sie nicht. Wenn du Zugriff auf dein ganzes Drive gewährst, auch deine Sheets (den ersten Tab) und Slides.

Die Dokumente bleiben aktuell: Eine Änderung wird übernommen, sobald das Dokument etwa 15 Minuten lang nicht geändert wurde. Nach dem ersten Abgleich werden auch ältere Dokumente nach und nach übernommen.

Lange Dokumente werden vollständig und in Abschnitten gespeichert. Deine Machine weiß, wo jeder Abschnitt steht: unter welcher Überschrift, auf welcher PDF-Seite oder in welchen Zellen eines Sheets. Bei Fragen, der Bearbeitung einer Aufgabe und einer verbundenen KI mit aktiviertem **Nachrichten** erhält sie den passenden Abschnitt, nicht nur den Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt. Eine fehlgeschlagene Prüfung der Google-Anmeldung entfernt keine gespeicherte Kopie.

Dateien, die andere Personen in OneDrive mit dir teilen, Dateien in freigegebenen Laufwerken, eingescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft zeigt diese ab November 2026 nicht mehr in der Liste an. Freigaben und Erwähnungen in Dateien anderer Personen erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine Aufgabe aus einer solchen E-Mail öffnet die E-Mail. Über die Schaltfläche darin wird die Datei geöffnet. Eine Freigabe oder Erwähnung ohne E-Mail wird nicht erkannt.

## Was möglich ist

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine nur dieses Dokument und nur während sie die Aufgabe bearbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und gibt dir den Link dazu. SharePoint-Websites und Dateien, die mit dir geteilt wurden, durchsucht sie nicht. Den Text eingescannter PDFs kann sie nicht lesen.

Sie kann eine Antwort auf einen Kommentar entwerfen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Sie nimmt niemals einen Vorschlag an, löst keinen Kommentar, teilt keine Datei und ändert kein Dokument ohne dein OK.

Wenn du sie nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere **Kommentare und geteilte Beiträge lesen** unter **Details**. Dann findet und liest sie nur die Dateien, die für deine Aufgaben benötigt werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Sie erstellt sofort ein neues Dokument, wenn eine Aufgabe oder ein Skill danach fragt. Das Dokument ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Teilen des Dokuments oder das Senden des Links wartet auf dein OK.
- Änderungen an einem bestehenden Dokument bereitet sie nur vor. Wähle **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, um die du im Chat der Aufgabe bittest, führt sie sofort aus.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es zwischenzeitlich jemand geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument ablehnt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, um es erneut zu versuchen.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, einen Seitenumbruch sowie Abstände nach Absätzen. Ein neues Google-Dokument erhält diesen Abstand automatisch. **Änderungen prüfen** zeigt jede Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, ebenfalls neue Google-Dokumente erstellen. Wenn kein passendes Konto verfügbar ist, erklärt die Aufgabe, was du für den Bereich Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Link darauf, bleibt die Aufgabe offen und bereitet diesen Schritt zur Freigabe durch dich vor.

Die Bearbeitungsfunktion ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Wähle sie einmal aus und bestätige.

## Worum du gebeten wirst

Microsoft bittet dich einmalig um dein OK, deine Dateien zu lesen und zu ändern, auch Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du dieses OK später zurückziehst, zeigt Microsoft OneDrive unter **Verbindungen** den Hinweis **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Wähle **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft den Lesezugriff nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** auswählst und Microsoft den Bearbeitungszugriff nicht erlaubt, wirst du darüber informiert.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, den Zugriff auf die Dokumente zu erlauben, auf die du deine Machine hinweist, sowie das Erstellen neuer Dokumente. Gmail muss nicht verbunden sein. Der Zugriff auf dein Gmail-Konto ändert sich nicht.

Danach kann deine Machine:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde, aber nur während sie die Aufgabe bearbeitet.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn in einem Aufgabenbereich mehrere Google-Docs-Verbindungen bestehen, liest und ändert deine Machine eine Datei über eine Verbindung, mit der sie die Datei öffnen und gegebenenfalls ändern kann.

Wie oben beschrieben, speichert sie den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, Freigaben und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Für mehr Zugriff müsste sie Zugriff auf dein ganzes Drive haben. Danach fragt sie nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, wähle die Option aus und erlaube den Zugriff auf beide. Google bittet dich, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu gewähren. Ändern kann sie sie nicht.

Danach liest deine Machine auch Google-Sheets- oder Slides-Dateien, die in den Nachrichten einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurden, aber nur während sie die Aufgabe bearbeitet:

- Bei einem Sheet zuerst den verlinkten Tab oder die verlinkten Zellen, dann die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn darauf verwiesen oder danach gefragt wird.
- Bei Slides den Text und die Sprechernotizen, der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, kann sie auch ein in einer Aufgabe verlinktes oder in deren Chat eingefügtes Sheet oder Slides-Dokument ändern. Dabei geht sie genauso vor wie bei einem Dokument: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an, und erst wenn du **Speichern** auswählst, wird etwas geschrieben.

Google erlaubt ihr nur, die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Wähle die Option aus, wähle die Datei im Google-Fenster und gehe dann zurück und wähle **Speichern**. Das musst du für jede Datei einmal tun.

- In einem Sheet: neue Zellwerte in einem Tab, neue Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle werden der vorherige und der neue Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das verlangt.
- In Slides: Text auf einer Folie ersetzen, mit vorherigem und neuem Text, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand zwischenzeitlich die betreffenden Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei großen Dateien kannst du im Chat den gewünschten Tab, die gewünschten Zellen oder Folien angeben. Wenn eine Datei privat für eine andere Person, gelöscht oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einem Google-Dokument, Sheet oder Slides-Dokument führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Sie liest keine deiner anderen Google-Dokumente und deren Kommentare. Unter **Dokumente und Dateien** wird es als Google Docs in diesem Konto angezeigt. Außerdem kann sie ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest auch ein Google-Sheet oder Slides-Dokument, das in einer Aufgabe verlinkt oder in deren Chat eingefügt wurde, wenn diese Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google niemals nach weiteren Berechtigungen und ändert diese Dateien dort nicht. Wenn Google den Zugriff ablehnt, aktiviere die Google-Sheets- oder Slides-API im eigenen Google-Projekt dieser Anmeldung.

## Personen und Projekte

Bei jedem gespeicherten Dokument wird auch angezeigt, zu wem oder was es gehört:

- Auf der Seite der Person, der es gehört oder die es zuletzt bearbeitet hat, sowie auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei, niemals aus der Liste der Personen, mit denen sie geteilt wurde.
- Auf der Seite eines Projekts, wenn in den Nachrichten des Projekts ein Google-Dokument verlinkt ist oder der Dokumenttitel dem Projektnamen entspricht. Word-Dateien werden nur anhand ihres Titels einem Projekt zugeordnet.
- In der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder dieses Projekt geht.

Auf der Seite eines Eintrags werden die Dokumente unter **Dokumente** aufgeführt, beginnend mit der neuesten Änderung. Jedes Dokument wird in Google Docs oder Word geöffnet.

Ein privates Dokument erscheint niemals auf einer Arbeitsseite und wird keiner Aufgabe aus dem Bereich Arbeit zugeordnet. Ein Dokument aus dem Bereich Arbeit erscheint niemals auf einer privaten Seite. Dokumente werden nicht im Graph deines Teams angezeigt.

## Arbeit oder privat

Die Zuordnung folgt der Kennzeichnung der Verbindung, Arbeit oder Privat, wie bei E-Mails. Dokumente aus dem Bereich Arbeit können gemäß deinen [Freigaberegeln](sharing-rules.md) im Graph deines Teams angezeigt werden. Private Dokumente werden dort niemals angezeigt.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach werden keine Dokumente mehr gelesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
