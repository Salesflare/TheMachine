---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05fd7d06f821e9b9
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit erfordert, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie an einer Aufgabe arbeitet. Du musst dafür nichts aktivieren.

- Aus Microsoft OneDrive: Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Der Rest deines Drive ist nicht sichtbar. Wenn du Zugriff auf dein ganzes Drive gewährst, werden auch deine Sheets (der erste Tab) und Slides gelesen.

Die gespeicherten Dokumente werden aktuell gehalten: Änderungen werden übernommen, sobald ein Dokument etwa 15 Minuten lang unverändert war. Ältere Dokumente werden nach dem ersten Abgleich ebenfalls übernommen, nach und nach.

Lange Dokumente werden vollständig und in Abschnitten gespeichert. Deine Machine weiß, wo jeder Abschnitt steht: unter welcher Überschrift, auf welcher PDF-Seite oder in welchen Zellen eines Sheets. Bei Fragen, bei der Arbeit an einer Aufgabe und für eine verbundene KI mit aktivierten **Nachrichten** wird der passende Abschnitt abgerufen, nicht nur der Anfang.

Du findest die Dokumente über die Suche. Bei der Arbeit an einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wird ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben, werden sein Text und seine Kommentare von deiner Machine entfernt. Wenn die Google-Anmeldeprüfung fehlschlägt, wird eine gespeicherte Kopie nicht entfernt.

Dateien, die andere mit dir in OneDrive teilen, Dateien in geteilten Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft wird diese Dateien ab November 2026 nicht mehr auflisten. Freigaben und Erwähnungen in einer Datei anderer Personen erreichen deine Machine dann nur noch über die E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail, und über die Schaltfläche darin wird die Datei geöffnet. Freigaben oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was damit möglich ist

Wenn für eine Aufgabe der Text eines Dokuments benötigt wird, liest deine Machine nur dieses Dokument und nur während der Arbeit an der Aufgabe. Sie kann Word-, PDF- und Textdateien lesen.

Sie sucht auch nach Dateien aller Art in deinem eigenen OneDrive und stellt dir den Link dazu bereit. SharePoint-Websites und Dateien, die mit dir geteilt wurden, werden nicht durchsucht. Den Text eines gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf auf einen Kommentar erstellen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Ohne dein OK nimmt sie keine Vorschläge an, löst keine Kommentare auf, teilt keine Dateien und ändert keine Dokumente.

Wenn du die Funktion nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann sucht und liest deine Machine nur die Dateien, die für deine Aufgaben benötigt werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument wird sofort erstellt, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. Die Aufgabe zeigt „**Dokument öffnen**“. Das Dokument zu teilen oder seinen Link zu senden, wartet auf dein OK.
- Änderungen an einem vorhandenen Dokument werden zunächst nur vorbereitet. Drücke „**Änderungen prüfen**“, um jeden Absatz vorher und nachher zu sehen, und dann „**Speichern**“. Eine Änderung, die du im Chat der Aufgabe anforderst, wird sofort vorgenommen.
- Deine Machine schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es zwischenzeitlich geändert wurde, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google das Erstellen eines neuen Dokuments ablehnt, erklärt die Aufgabe den Grund und zeigt „**Prüfen und erstellen**“ an, damit du es noch einmal versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem Text formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. Bei einem neuen Google Doc wird der Abstand automatisch hinzugefügt. „**Änderungen prüfen**“ zeigt jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, etwa einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Ein Dokument für eine Aufgabe im Bereich Arbeit wird im Konto des jeweiligen Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann auch ein für Gmail verbundenes Google-Konto mit Drive-Zugriff neue Google Docs erstellen. Wenn kein passendes Konto verfügbar ist, erklärt die Aufgabe, was du für den Bereich Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, etwa bei einer Antwort mit dem Dokumentlink, bleibt die Aufgabe offen und bereitet diesen Schritt zur Freigabe vor.

Die Bearbeitungsfunktion ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke sie einmal und stimme zu.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um eine Zustimmung: Deine Dateien dürfen gelesen und geändert werden, auch Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Zustimmung später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** die Meldung **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, wenn er mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft den Lesezugriff nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft keine Bearbeitung zulässt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, den Zugriff auf die Dokumente zu erlauben, auf die du deine Machine verweist, sowie das Erstellen neuer Dokumente. Gmail muss nicht verbunden sein. Der Zugriff auf dein Gmail-Konto ändert sich nicht.

Danach kann deine Machine:

- Ein Google Doc lesen, das in den Nachrichten einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde, und zwar nur während der Arbeit an dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn im Bereich einer Aufgabe mehrere Google-Docs-Verbindungen vorhanden sind, liest und ändert deine Machine eine Datei über eine Verbindung, mit der sie geöffnet werden kann und die sie ändern darf.

Der Text der Dokumente, die du für sie ausgewählt hast, und der von ihr erstellten Dokumente wird wie oben beschrieben gespeichert. Der Rest deines Drive wird nicht durchsucht. Kommentare, Freigaben und Vorschläge sieht deine Machine nur in Dokumenten, die sie erstellt hat. Für mehr Zugriff müsste sie Zugriff auf dein ganzes Drive erhalten, danach fragt sie aber nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube den Zugriff auf beides. Google bittet dich, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu gewähren. Ändern kann sie sie nicht.

Danach kann deine Machine auch ein Google Sheet oder eine Slides-Datei lesen, die in den Nachrichten einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde, und zwar nur während der Arbeit an dieser Aufgabe:

- Bei einem Sheet zuerst den verlinkten Tab oder die verlinkten Zellen, dann die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verwiesen oder danach gefragt wird.
- Bei Slides den Text und die Sprechernotizen der Folien, der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, darf sie möglicherweise auch ein Sheet oder eine Slides-Datei ändern, die in einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde. Sie geht dabei wie bei einem Dokument vor: Sie bereitet die Änderung nur vor, „**Änderungen prüfen**“ zeigt sie an, und geschrieben wird erst, wenn du „**Speichern**“ drückst.

Google erlaubt deiner Machine, nur die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal zeigt die Aufgabe „**Zugriff gewähren**“ an. Drücke darauf, wähle die Datei im Google-Fenster aus, gehe dann zurück und drücke „**Speichern**“. Das musst du für jede Datei einmal tun.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen unterhalb der letzten Zeile oder ein neuer Tab. Für jede Zelle werden vorheriger und neuer Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das vorgibt.
- In Slides: Text auf einer Folie wird ersetzt und vorher sowie nachher angezeigt, oder eine neue Folie mit Titel und Text wird erstellt.
- Deine Machine schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand die betreffenden Zellen oder Folien zwischenzeitlich geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für eine andere Person freigegeben, gelöscht oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einem Google Doc, Sheet oder einer Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google Doc in einem Gmail-Konto erstellen, das dort angemeldet ist und bereits Zugriff auf Drive hat. Sie liest weder deine anderen Google Docs noch deren Kommentare. Unter **Dokumente und Dateien** wird es als Google Docs in diesem Konto angezeigt. Außerdem kann sie ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie kann auch ein Google Sheet oder eine Slides-Datei lesen, die in einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde, wenn dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google niemals nach zusätzlichen Berechtigungen und ändert die Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere die Google Sheets API oder die Google Slides API im Google-Projekt dieses Kontos.

## Personen und Projekte

Auf der Seite einer Person, Organisation oder eines Projekts werden die **Dokumente** angezeigt, die neuesten zuerst. Jedes Dokument wird in der zugehörigen App geöffnet. Ein Anhang öffnet die Nachricht, mit der er eingegangen ist. Eine Notiz ohne Link wird direkt hier geöffnet.

Dokumente aus deinen Nachrichten, ohne zusätzliche Berechtigungen:

- Links zu Google Docs, Sheets, Slides und Drive-Dateien, OneDrive- und SharePoint-Dateien sowie Seiten in Notion, Figma und Dropbox, in E-Mails, Chats und Termineinladungen.
- Dateien, die an eine Nachricht angehängt sind: PDFs, Word-, Excel- und PowerPoint-Dateien und Ähnliches. Bilder und Logos werden nicht aufgeführt.
- Dateien, die über die E-Mails von Google oder Microsoft mit dir geteilt wurden, unter der Person, die sie geteilt hat.

Ein Dokument wird der Person zugeordnet, die es dir geschickt hat oder die es an dich und höchstens vier weitere Personen geschickt hat. Cc zählt nicht. Newsletter, automatische E-Mails und E-Mails an mehr als 20 Personen werden ebenfalls nicht berücksichtigt. Die Dateien eines Termins werden der organisierenden Person zugeordnet, und den Teilnehmenden, wenn es höchstens fünf sind.

Jedes Dokument wird einmal aufgeführt, mit der Person, die es zuletzt geteilt hat, und dem Zeitpunkt. Wenn aus deinen Nachrichten nicht hervorgeht, wie das Dokument heißt, siehst du, wo es gesendet wurde, zum Beispiel **In: Q1 renewal**. Wenn es auch keinen Betreff gibt, wird es nicht aufgeführt.

Dokumente, die deine Machine speichert, zum Beispiel deine Word-Dateien, ausgewählte Google Docs, [Notion](notion.md)-Seiten und [Obsidian](obsidian.md)-Notizen:

- Werden auf der Seite der Person angezeigt, der ein Dokument gehört oder die es zuletzt bearbeitet hat, sowie auf der Seite ihrer Organisation.
- Werden auf der Seite der Person angezeigt, um die es in einem Dokument geht: Ihr Name steht im Titel oder in den Ordnernamen, oder sie wird im Text wiederholt erwähnt. Ein Vorname allein reicht nicht. Wenn zwei Personen denselben Namen haben und aus dem Dokument nicht hervorgeht, um welche es geht, wird es auf keiner der beiden Seiten angezeigt.
- Werden auf der Seite eines Projekts angezeigt, wenn Nachrichten zum Projekt auf das Google Doc verweisen oder das Dokument nach dem Projekt benannt ist oder davon handelt.

Dafür wird keine KI verwendet und es entstehen keine zusätzlichen Kosten. Nach einer Aktualisierung werden ältere Nachrichten und Notizen nach und nach gelesen. Daher kann es einige Stunden dauern, bis eine Seite vollständig ist.

Bei der Vorbereitung einer Aufgabe werden die gespeicherten Dokumente verwendet, die den zugehörigen Personen gehören oder von ihnen bearbeitet wurden, sowie die Dokumente des zugehörigen Projekts.

Aufgeführt werden nur Dokumente, die du selbst öffnen kannst. Ein persönliches Dokument oder eine Notiz wird niemals auf einer Seite im Bereich Arbeit angezeigt, und ein Dokument aus dem Bereich Arbeit niemals auf einer persönlichen Seite. Dokumente werden nicht in den Graph deines Teams aufgenommen, und eine verbundene KI erhält diese Liste nicht.

## Arbeit oder privat

Die Dokumente übernehmen die Kennzeichnung Arbeit oder Privat ihrer Verbindung, wie bei E-Mails. Dokumente aus dem Bereich Arbeit können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen niemals dorthin.

## Verbindung trennen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach werden keine Dokumente mehr gelesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Entfernen ↗** den entsprechenden Eintrag auf deiner Einrichtungsseite. Drücke dort **Entfernen**.
