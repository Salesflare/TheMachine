---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 040927963beb9a14
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Synchronisieren werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit erfordert, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente. So weiß sie, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Den Rest deines Drive sieht sie nicht. Wenn sie Zugriff auf dein gesamtes Drive hat, auch deine Sheets (den ersten Tab) und Slides.

Die Dokumente bleiben aktuell: Eine Änderung wird übernommen, sobald ein Dokument etwa 15 Minuten lang nicht bearbeitet wurde. Ältere Dokumente werden nach dem ersten Synchronisieren ebenfalls übernommen, nach und nach.

Lange Dokumente werden vollständig und in Teilen gespeichert. Deine Machine weiß, wo sich die einzelnen Teile befinden: in welcher Überschrift, auf welcher PDF-Seite oder in welchen Zellen einer Tabelle. Bei Fragen, der Bearbeitung einer Aufgabe und einer verbundenen KI mit aktiviertem **Nachrichten** ruft sie den passenden Teil ab, nicht nur den Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet: Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht oder in den Papierkorb verschoben wird, nicht mehr mit dir geteilt wird oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt. Wenn die Google-Anmeldeprüfung fehlschlägt, wird eine gespeicherte Kopie nicht entfernt.

Dateien, die andere über OneDrive mit dir teilen, Dateien in freigegebenen Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn eine Aufgabe sie benötigt.

## Dateien, die andere mit dir teilen

Microsoft wird diese Dateien ab November 2026 nicht mehr auflisten. Geteilte Dateien und Erwähnungen in Dateien anderer erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail. Über die Schaltfläche darin wird die Datei geöffnet. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine dieses Dokument nur während der Bearbeitung der Aufgabe. Sie kann Word-, PDF- und Textdateien lesen.

Sie sucht außerdem nach Dateien aller Art in deinem eigenen OneDrive und stellt dir den Link dazu bereit. SharePoint-Websites und Dateien, die andere mit dir teilen, durchsucht sie nicht. Den Text gescannter PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf auf einen Kommentar erstellen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Sie nimmt nie einen Vorschlag an, löst nie einen Kommentar auf, teilt nie eine Datei und ändert nie ein Dokument ohne dein OK.

Damit sie nur Dinge erledigt, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann sucht und liest sie nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn eine Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Teilen des Dokuments oder das Senden seines Links wartet auf dein OK.
- Änderungen an einem bestehenden Dokument bereitet sie zunächst nur vor. Tippe auf „**Änderungen prüfen**“, um jeden Absatz vorher und nachher zu sehen, und dann auf „**Speichern**“. Änderungen, die du im Chat der Aufgabe anforderst, führt sie sofort aus.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es zwischenzeitlich jemand geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google das Erstellen eines Dokuments ablehnt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es noch einmal versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv und unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. Bei einem neuen Google-Dokument wird dieser Abstand automatisch hinzugefügt. Unter **Änderungen prüfen** wird jede Änderung angezeigt.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Arbeitsaufgabe wird im Konto des jeweiligen Unternehmens gespeichert, nie in einem privaten Konto. Auf deinem eigenen Computer kann auch ein für Gmail verbundenes Google-Konto mit Drive-Zugriff neue Google Docs erstellen. Wenn kein passendes Konto vorhanden ist, sagt dir die Aufgabe, was du für die Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Dokumentlink, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitung ist beim Verbinden enthalten. Bei einer älteren Verbindung, über die nur gelesen werden kann, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Tippe darauf und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich einmalig um Erlaubnis, deine Dateien zu lesen und zu ändern, auch Dateien, die andere mit dir geteilt haben. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Erlaubnis später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** den Hinweis **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen, mit deinem Konto gekoppelten Computer:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Tippe auf **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du auf **Bearbeiten erlauben** tippst und Microsoft die Bearbeitung nicht erlaubt, wird das angezeigt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich um Erlaubnis, die Dokumente anzusehen und zu bearbeiten, auf die du verweist, sowie neue Dokumente zu erstellen. Gmail muss nicht verbunden sein und dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verknüpft oder in deren Chat eingefügt ist, aber nur während der Bearbeitung dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn in einem Aufgabenbereich mehr als eine Google-Docs-Verbindung vorhanden ist, liest und ändert deine Machine eine Datei über eine Verbindung, die sie öffnen darf und über die sie die Datei ändern kann.

Sie speichert den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat, wie oben beschrieben. Den Rest deines Drive durchsucht sie nicht. Kommentare, geteilte Dateien und Vorschläge sieht sie nur bei Dokumenten, die sie selbst erstellt hat. Dafür müsste sie auf dein gesamtes Drive zugreifen können, worum sie nicht bittet.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs die Option **Zugriff auf Sheets und Slides erlauben** angezeigt wird, tippe darauf und erlaube beides. Google bittet dich darum, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu erlauben. Sie kann diese nicht ändern.

Danach liest deine Machine auch Google-Sheets- oder Slides-Dateien, die in den Nachrichten einer Aufgabe verknüpft oder in deren Chat eingefügt sind, aber nur während der Bearbeitung dieser Aufgabe:

- Bei einer Tabelle zuerst den verknüpften Tab oder die verknüpften Zellen, dann die anderen Tabs, bis zu 2.000 Zellen. Formeln werden als ihre Werte angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verwiesen oder nach ihnen gefragt wird.
- Bei Präsentationen den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Nachdem deine Machine die Dateien gelesen hat, kann sie auch eine in einer Aufgabe verknüpfte oder in deren Chat eingefügte Sheet- oder Slides-Datei ändern, genauso wie ein Dokument: Sie bereitet die Änderung nur vor, zeigt sie unter **Änderungen prüfen** an und schreibt nichts, bis du auf **Speichern** tippst.

Google erlaubt ihr nur, die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Tippe darauf und wähle die Datei im Google-Fenster aus. Kehre dann zurück und tippe auf **Speichern**. Das musst du für jede Datei einmal tun.

- In einer Tabelle: neue Zellwerte in einem Tab, neue Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle werden der vorherige und der neue Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das ausdrücklich angibt.
- In Präsentationen: Text auf einer Folie ersetzen, jeweils vorher und nachher angezeigt, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand zwischenzeitlich die betreffenden Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für eine andere Person zugänglich, gelöscht oder eine Excel- oder PowerPoint-Datei ist, informiert dich die Aufgabe darüber. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine in einem dort angemeldeten Gmail-Konto ein neues Google-Dokument erstellen, wenn dieses Konto bereits Zugriff auf Drive hat. Deine anderen Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird Google Docs für dieses Konto angezeigt. Sie kann dort auch ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Sie liest außerdem eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verknüpft oder in deren Chat eingefügt ist, wenn die dortige Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google nie nach weiteren Berechtigungen und ändert diese Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere in diesem Google-Konto die Google-Sheets- oder Slides-API im zugehörigen Google-Projekt.

## Personen und Projekte

Auf der Seite einer Person, Organisation oder eines Projekts werden unter **Dokumente** die neuesten Dokumente zuerst angezeigt. Jedes Dokument wird in der zugehörigen App geöffnet. Ein Anhang öffnet die Nachricht, in der er angekommen ist. Eine Notiz ohne Link wird direkt hier geöffnet.

Dokumente aus deinen Nachrichten, für die keine zusätzlichen Berechtigungen nötig sind:

- Links zu Google Docs, Sheets, Slides und Drive-Dateien, OneDrive- und SharePoint-Dateien sowie Seiten in Notion, Figma und Dropbox, die in E-Mails, Chats und Meeting-Einladungen vorkommen.
- An eine Nachricht angehängte Dateien: PDF, Word, Excel, PowerPoint und ähnliche Dateien. Bilder und Logos werden nicht aufgeführt.
- Dateien, die über E-Mails von Google oder Microsoft mit dir geteilt wurden, unter der Person, die sie geteilt hat.

Ein Dokument wird einer Person zugeordnet, wenn sie es dir geschickt hat oder wenn du es ihr und höchstens vier weiteren Personen geschickt hast. Personen in Cc werden nicht mitgezählt. Newsletter, automatische E-Mails und E-Mails an mehr als 20 Personen werden ebenfalls nicht berücksichtigt. Dateien eines Meetings gehören der organisierenden Person und den Teilnehmenden, wenn es höchstens fünf sind.

Jedes Dokument wird nur einmal aufgeführt, mit der Person, die es zuletzt geteilt hat, und dem Zeitpunkt. Wenn aus deinen Nachrichten nicht hervorgeht, wie das Dokument heißt, wird angezeigt, wohin es geschickt wurde, zum Beispiel **In: Q1 renewal**. Gibt es auch keinen Betreff, wird es nicht aufgeführt.

Dokumente, die deine Machine speichert, zum Beispiel deine Word-Dateien, ausgewählte Google Docs, [Notion](notion.md)-Seiten und [Obsidian](obsidian.md)-Notizen:

- Auf der Seite der Person, der ein Dokument gehört oder die es zuletzt bearbeitet hat, und auf der Seite ihrer Organisation.
- Auf der Seite der Person, um die es in einem Dokument geht: Ihr Name steht im Titel oder in den Ordnernamen oder taucht wiederholt im Text auf. Ein Vorname allein reicht nicht aus. Haben zwei Personen denselben Namen und geht aus dem Dokument nicht hervor, um wen es sich handelt, wird es auf keiner der beiden Seiten angezeigt.
- Auf der Seite eines Projekts, wenn in den Nachrichten des Projekts auf das Google-Dokument verwiesen wird oder das Dokument nach dem Projekt benannt ist beziehungsweise davon handelt.

Dafür wird keine KI verwendet und es entstehen keine zusätzlichen Kosten. Nach einer Aktualisierung werden ältere Nachrichten und Notizen nach und nach gelesen. Deshalb kann es einige Stunden dauern, bis eine Seite vollständig ist.

Bei der Vorbereitung einer Aufgabe werden gespeicherte Dokumente verwendet, deren Inhaberinnen oder letzte Bearbeiterinnen zu den Personen der Aufgabe gehören, sowie Dokumente des zugehörigen Projekts.

Aufgeführt werden nur Dokumente, die du selbst öffnen kannst. Ein privates Dokument oder eine private Notiz wird nie auf einer Arbeitsseite angezeigt, und ein Arbeitsdokument nie auf einer privaten Seite. Dokumente werden nicht in den Graph deines Teams aufgenommen und eine verbundene KI erhält diese Liste nicht.

## Arbeit oder privat

Die Dokumente übernehmen die Kennzeichnung Arbeit oder Privat ihrer Verbindung, genau wie E-Mails. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen nie dorthin.

## Verbindung trennen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach wird nichts mehr gelesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
