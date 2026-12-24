---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 77eac7638ae7410b
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien auf OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss dafür nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Dabei werden folgende Inhalte übernommen:

- Kommentare und Antworten in deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit braucht, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst dafür nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Auf den Rest deines Drive greift sie nicht zu. Wenn du Zugriff auf dein gesamtes Drive gewährst, auch auf deine Sheets (den ersten Tab) und Slides.

Die Dokumente bleiben aktuell: Eine Änderung wird übernommen, sobald das Dokument etwa 15 Minuten lang nicht mehr bearbeitet wurde. Ältere Dokumente werden nach dem ersten Abgleich ebenfalls übernommen, jeweils einige auf einmal.

Lange Dokumente werden vollständig und in Abschnitten gespeichert. Deine Machine weiß, woher jeder Abschnitt stammt: aus welcher Überschrift, welcher PDF-Seite oder welchen Tabellenzellen. Bei Fragen, bei der Bearbeitung einer Aufgabe und für eine verbundene KI mit aktivierten **Nachrichten** wird der passende Abschnitt abgerufen, nicht nur der Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt. Eine fehlgeschlagene Google-Anmeldeprüfung entfernt keine gespeicherte Kopie.

Dateien, die andere mit dir in OneDrive teilen, Dateien in geteilten Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn eine Aufgabe sie benötigt.

## Dateien, die andere mit dir teilen

Microsoft stellt die Auflistung dieser Dateien im November 2026 ein. Geteilte Dateien und Erwähnungen in Dateien anderer Personen erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus entstandene Aufgabe öffnet die E-Mail, und über die Schaltfläche darin lässt sich die Datei öffnen. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine dieses Dokument, und zwar nur während der Bearbeitung der Aufgabe. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und zeigt dir den Link dazu. Sie durchsucht keine SharePoint-Websites und keine Dateien, die mit dir geteilt wurden. Den Text eines gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf für einen Kommentar schreiben. Word bietet keine Möglichkeit, Antworten von außerhalb zu posten. Deshalb kopierst du den Entwurf in Word.

Ohne dein OK nimmt sie niemals einen Vorschlag an, löst keinen Kommentar auf, teilt keine Datei und ändert kein Dokument.

Wenn du die Funktion nur zum Erledigen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest deine Machine nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument schreiben oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Dokument zu teilen oder den Link dazu zu senden, wartet auf dein OK.
- Eine Änderung an einem vorhandenen Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anfragst, führt sie sofort aus.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn jemand es inzwischen geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument ablehnt, erklärt die Aufgabe den Grund und zeigt **Prüfen und erstellen** an, damit du es erneut versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem Formatierungen vornehmen: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungen und nummerierte Listen, Seitenumbrüche sowie Abstände nach Absätzen. Bei einem neuen Google-Dokument wird dieser Abstand automatisch eingefügt. **Änderungen prüfen** zeigt jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann auch ein Google-Konto neue Google Docs erstellen, das für Gmail verbunden ist und Zugriff auf Drive hat. Wenn kein passendes Konto vorhanden ist, erklärt die Aufgabe, was du für Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel wenn eine Antwort mit dem Link dazugehört, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitungsfunktion ist beim Verbinden bereits enthalten. Bei einer älteren Verbindung, die nur Lesen erlaubt, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke sie einmal und bestätige die Freigabe.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um eine einmalige Freigabe, deine Dateien zu lesen und zu ändern, einschließlich der Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin in der jeweiligen Aufgabe auf dein OK. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Freigabe später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** den Status **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft das Bearbeiten nicht erlaubt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, den Zugriff auf die Dokumente zu erlauben, auf die du verweist, sowie das Erstellen neuer Dokumente. Gmail muss nicht verbunden sein. Der Zugriff auf dein Gmail-Konto ändert sich nicht.

Danach kann deine Machine:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, und zwar nur während der Bearbeitung dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn im Bereich einer Aufgabe mehrere Google-Docs-Verbindungen eingerichtet sind, liest und bearbeitet deine Machine eine Datei über eine Verbindung, mit der sie die Datei öffnen und gegebenenfalls ändern kann.

Wie oben beschrieben, speichert sie den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, geteilte Inhalte und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Dafür wäre Zugriff auf dein gesamtes Drive nötig, den sie nicht anfordert.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs die Option **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube den Zugriff auf beide. Google bittet dich, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu gewähren. Ändern kann sie diese nicht.

Danach liest deine Machine auch eine Google-Sheets- oder Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, und zwar nur während der Bearbeitung dieser Aufgabe:

- Aus einem Sheet liest sie zuerst den verlinkten Tab oder die verlinkten Zellen und dann die anderen Tabs, bis zu 2.000 Zellen. Formeln werden als ihre Werte angezeigt. Ausgeblendete Tabs liest sie nur, wenn auf sie verwiesen oder danach gefragt wird.
- Aus Slides liest sie den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine die Dateien lesen kann, kann sie auch eine in einer Aufgabe verlinkte oder in ihren Chat eingefügte Sheet- oder Slides-Datei ändern. Das funktioniert wie bei einem Dokument: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an und erst nach einem Klick auf **Speichern** wird etwas geschrieben.

Google erlaubt ihr, nur die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal zeigt die Aufgabe **Zugriff gewähren** an. Drücke darauf, wähle die Datei im Google-Fenster aus, kehre dann zurück und drücke **Speichern**. Das musst du für jede Datei einmal machen.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle wird vorher und nachher angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das ausdrücklich verlangt.
- In Slides: Text auf einer Folie wird ersetzt und vorher und nachher angezeigt, oder eine neue Folie mit Titel und Text wird erstellt.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand inzwischen die Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei großen Dateien gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für eine andere Person zugänglich ist, gelöscht wurde oder eine Excel- oder PowerPoint-Datei ist, informiert dich die Aufgabe darüber. Ein Google-Drive-Link funktioniert genauso, wenn er auf ein Google-Docs-, Sheets- oder Slides-Dokument verweist.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem Gmail-Konto erstellen, das dort angemeldet ist und bereits Zugriff auf Drive hat. Andere Google Docs oder deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird es als Google Docs in diesem Konto angezeigt. Außerdem kann sie ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest auch eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, sofern dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Google wird nie um weitere Berechtigungen gebeten, und die Dateien werden dort nicht geändert. Wenn Google den Zugriff ablehnt, aktiviere in deinem eigenen Google-Projekt, das mit diesem Konto verknüpft ist, die Google Sheets API oder Slides API.

## Personen und Projekte

Zu jedem gespeicherten Dokument wird auch angezeigt, wo es hingehört:

- Auf der Seite der Person, der es gehört oder die es zuletzt bearbeitet hat, und auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei und nicht daraus, mit wem sie geteilt wurde.
- Auf der Seite eines Projekts, wenn in dessen Nachrichten auf das Google-Dokument verwiesen wird oder der Titel des Dokuments dem Projektnamen entspricht. Word-Dateien werden nur anhand des Titels einem Projekt zugeordnet.
- In der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder das Projekt geht.

Auf der Seite eines Datensatzes werden die Dokumente unter **Dokumente** aufgeführt, beginnend mit der neuesten Änderung. Jedes Dokument lässt sich in Google Docs oder Word öffnen.

Ein privates Dokument wird nie auf einer Arbeitsseite angezeigt und erreicht keine Aufgabe aus dem Bereich Arbeit. Ein Dokument aus dem Bereich Arbeit wird nie auf einer privaten Seite angezeigt. Dokumente erscheinen nicht im Graph deines Teams.

## Arbeit oder privat

Die Dokumente übernehmen die Kennzeichnung Arbeit oder Privat ihrer Verbindung, so wie E-Mails. Dokumente aus dem Bereich Arbeit können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen nie dorthin.

## Verbindung trennen

Öffne **Verbindungen**, wähle Microsoft OneDrive oder Google Docs, dann **Details** und **Trennen**. Danach werden keine Dokumente mehr gelesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldedaten gespeichert sind.
