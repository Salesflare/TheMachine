---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: a6b672b8138cbc52
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss dafür nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, für den du gebraucht wirst, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die sie erstellt hat. Auf den Rest deines Drive greift sie nicht zu. Wenn sie Zugriff auf dein gesamtes Drive hat, speichert sie auch deine Sheets (den ersten Tab) und Slides.

Die gespeicherten Dokumente bleiben aktuell: Eine Änderung wird übernommen, sobald ein Dokument etwa 15 Minuten lang unverändert war. Ältere Dokumente werden nach dem ersten Abgleich ebenfalls übernommen, nach und nach.

Lange Dokumente speichert sie vollständig und in Abschnitten. Sie weiß, wo sich jeder Abschnitt befindet: anhand seiner Überschrift, der PDF-Seite oder der Zellen in einem Tabellenblatt. Bei Fragen, der Bearbeitung einer Aufgabe und mit **Nachrichten** aktivierten verbundenen KI-Assistentinnen erhältst du den passenden Abschnitt, nicht nur den Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wird ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben, werden sein Text und seine Kommentare von deiner Machine entfernt. Eine fehlgeschlagene Google-Anmeldeprüfung entfernt keine gespeicherte Kopie.

Dateien, die andere mit dir in OneDrive teilen, Dateien in geteilten Laufwerken, eingescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe gebraucht werden.

## Dateien, die andere mit dir teilen

Microsoft wird diese Dateien ab November 2026 nicht mehr auflisten. Geteilte Dateien und Erwähnungen in Dateien anderer Personen erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail; über die Schaltfläche darin öffnest du die Datei. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn für eine Aufgabe der Text eines Dokuments gebraucht wird, liest deine Machine dieses Dokument, und zwar nur während der Bearbeitung der Aufgabe. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie nach Dateien aller Art in deinem eigenen OneDrive und zeigt dir den Link dazu. SharePoint-Websites und Dateien, die mit dir geteilt wurden, durchsucht sie nicht. Den Text eines eingescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf für einen Kommentar erstellen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Sie nimmt niemals einen Vorschlag an, löst keinen Kommentar auf, teilt keine Datei und ändert kein Dokument ohne dein OK.

Wenn du sie nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest sie nur die Dateien, die für deine Aufgaben gebraucht werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe erscheint **Dokument öffnen**. Das Dokument zu teilen oder seinen Link zu versenden, wartet auf dein OK.
- Änderungen an einem vorhandenen Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und anschließend **Speichern**. Eine Änderung, die du im Chat der Aufgabe anforderst, setzt sie sofort um.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn jemand es in der Zwischenzeit geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber. Bitte um einen neuen Entwurf.
- Im Sprachmodus liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google das Erstellen eines neuen Dokuments ablehnt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es erneut versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. Bei einem neuen Google-Dokument fügt sie den Abstand automatisch ein. **Änderungen prüfen** zeigt jede Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und richtet sich nach deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des jeweiligen Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, auch neue Google Docs erstellen. Wenn kein passendes Konto vorhanden ist, sagt die Aufgabe, was du für den Bereich Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit einem Link dazu, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitung ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke sie einmal und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um ein einziges OK: Dateien zu lesen und zu ändern, auch solche, die mit dir geteilt wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Berechtigung später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** den Hinweis **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft die Bearbeitung nicht erlaubt, wirst du darüber informiert.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, den Zugriff auf die Dokumente zu erlauben, auf die du verweist, und deren Bearbeitung sowie das Erstellen neuer Dokumente. Gmail muss nicht verbunden sein, und dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, und zwar nur während der Bearbeitung dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn im Bereich einer Aufgabe mehrere Google-Docs-Verbindungen vorhanden sind, liest und ändert sie eine Datei über eine Verbindung, mit der sie geöffnet werden kann und die Änderungen vornehmen darf.

Wie oben beschrieben, speichert sie den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, geteilte Dateien und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Für mehr Zugriff müsste sie auf dein gesamtes Drive zugreifen können, worum sie dich nicht bittet.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube beides. Google bittet dich, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu geben. Sie kann diese nicht ändern.

Danach liest deine Machine auch ein Google-Sheet oder eine Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, und zwar nur während der Bearbeitung dieser Aufgabe:

- Bei einem Sheet liest sie zuerst den verlinkten Tab oder die verlinkten Zellen und dann die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Ergebnis angezeigt. Ausgeblendete Tabs liest sie nur, wenn auf sie verwiesen oder danach gefragt wird.
- Bei Slides liest sie den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Nachdem deine Machine sie gelesen hat, kann sie auch ein Sheet oder eine Slides-Datei ändern, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist. Dabei geht sie wie bei einem Dokument vor: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an, und nichts wird geschrieben, bis du **Speichern** drückst.

Google erlaubt ihr, nur die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal zeigt die Aufgabe **Zugriff gewähren** an. Drücke darauf, wähle die Datei im Google-Fenster aus, kehre dann zurück und drücke **Speichern**. Das musst du für jede Datei einmal tun.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle werden der vorherige und der neue Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das vorgibt.
- In Slides: Text auf einer Folie wird ersetzt und vorher sowie nachher angezeigt, oder eine neue Folie mit Titel und Text wird erstellt.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand in der Zwischenzeit die betreffenden Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei privat für eine andere Person, gelöscht oder eine Excel- oder PowerPoint-Datei ist, informiert dich die Aufgabe darüber. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Deine anderen Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird Google Docs für dieses Konto angezeigt. Außerdem kann sie ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest auch ein Google-Sheet oder eine Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, sofern diese Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Google fragt sie niemals nach weiteren Berechtigungen, und sie ändert diese Dateien dort nicht. Wenn Google den Zugriff ablehnt, aktiviere die Google-Sheets- oder Slides-API im eigenen Google-Projekt dieser Anmeldung.

## Personen und Projekte

Zu jedem gespeicherten Dokument wird auch angezeigt, wohin es gehört:

- Auf der Seite der Person, der es gehört oder die es zuletzt bearbeitet hat, sowie auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei, niemals aus der Liste der Personen, mit denen sie geteilt wurde.
- Auf der Seite eines Projekts, wenn in dessen Nachrichten auf das Google-Dokument verlinkt wird oder der Dokumenttitel dem Projektnamen entspricht. Word-Dateien werden nur anhand ihres Titels einem Projekt zugeordnet.
- Bei der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder dieses Projekt geht.

Auf der Seite eines Eintrags werden die Dokumente unter **Dokumente** aufgeführt, beginnend mit dem zuletzt bearbeiteten. Über den jeweiligen Eintrag öffnest du das Dokument in Google Docs oder Word.

Ein privates Dokument wird niemals auf einer Arbeitsseite angezeigt oder für eine Aufgabe aus dem Bereich Arbeit verwendet. Ein Arbeitsdokument wird niemals auf einer privaten Seite angezeigt. Dokumente werden nicht im Graph deines Teams angezeigt.

## Arbeit oder Privat

Die Dokumente übernehmen die Kennzeichnung Arbeit oder Privat ihrer Verbindung, genau wie E-Mails. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) im Graph deines Teams erscheinen. Private Dokumente werden dort niemals angezeigt.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach werden keine weiteren Dokumente gelesen. Was bereits übernommen wurde, bleibt erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
