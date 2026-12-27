---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 1ea856aa8e3cc6af
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit braucht, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie an einer Aufgabe arbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Der Rest deines Drive ist nicht sichtbar. Mit Zugriff auf dein gesamtes Drive sind alle deine Google Docs verfügbar, außerdem deine Sheets (der erste Tab) und Slides. Auf deinem eigenen Computer findest du weitere Informationen unter [Google Docs auf deinem eigenen Computer](docs.md#google-docs-on-your-own-computer).

Die Dokumente bleiben aktuell: Änderungen werden übernommen, sobald ein Dokument etwa 15 Minuten lang nicht mehr bearbeitet wurde. Nach dem ersten Abgleich werden auch ältere Dokumente nach und nach übernommen.

Lange Dokumente werden vollständig und in Abschnitten gespeichert. Dabei bleibt bekannt, woher jeder Abschnitt stammt: aus einer Überschrift, einer PDF-Seite oder den Zellen eines Sheets. Bei Fragen, bei der Arbeit an einer Aufgabe und für eine verbundene KI mit aktivierten **Nachrichten** wird der passende Abschnitt abgerufen, nicht nur der Anfang.

Du findest sie über die Suche. Bei der Arbeit an einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, also Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wird ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben, werden sein Text und seine Kommentare aus deiner Machine entfernt. Eine fehlgeschlagene Google-Anmeldeprüfung entfernt keine gespeicherte Kopie.

Dateien, die andere mit dir in OneDrive teilen, Dateien in geteilten Laufwerken, eingescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft führt diese Dateien ab November 2026 nicht mehr auf. Geteilte Dateien und Erwähnungen in Dateien anderer erreichen deine Machine dann nur noch über die E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail, und über die Schaltfläche darin wird die Datei geöffnet. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn für eine Aufgabe der Text eines Dokuments benötigt wird, liest deine Machine dieses Dokument nur während der Arbeit an der Aufgabe. Word-, PDF- und Textdateien können gelesen werden.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und stellt dir den Link dazu bereit. SharePoint-Websites und Dateien, die mit dir geteilt wurden, werden nicht durchsucht. Den Text eines eingescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf zu einem Kommentar erstellen. Word bietet keine Möglichkeit, Antworten von außerhalb zu posten. Du musst den Entwurf deshalb in Word kopieren.

Ohne dein OK nimmt sie niemals einen Vorschlag an, löst einen Kommentar auf, teilt eine Datei oder ändert ein Dokument.

Wenn du sie nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest sie nur die Dateien, die für deine Aufgaben benötigt werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument wird sofort erstellt, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe erscheint **Dokument öffnen**. Das Teilen des Dokuments oder das Senden des Links wartet auf dein OK.
- Änderungen an einem bestehenden Dokument werden nur vorbereitet. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und anschließend **Speichern**. Eine Änderung, die du im Chat der Aufgabe anforderst, wird sofort vorgenommen.
- Es wird nur in das Dokument geschrieben, so wie du es gesehen hast. Hat es zwischenzeitlich jemand geändert, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk wird die gesamte Änderung vorgelesen und auf ein eindeutiges Ja gewartet.
- Wenn Microsoft oder Google das Erstellen eines neuen Dokuments ablehnt, erklärt die Aufgabe den Grund und zeigt **Prüfen und erstellen** an, damit du es noch einmal versuchen kannst.

Text kann ersetzt und hinzugefügt werden, ebenso Absätze und Überschriften. In Google Docs kann außerdem formatiert werden: fett, kursiv und unterstrichen, Links, Überschriften, Listen mit Aufzählungszeichen oder Nummerierung, Seitenumbrüche und Abstand nach Absätzen. Bei einem neuen Google Doc wird dieser Abstand automatisch hinzugefügt. Unter **Änderungen prüfen** siehst du jede Änderung.

Wenn Text für die Seite einer anderen Person geschrieben wird, zum Beispiel für einen Eintrag in ihrer Liste oder einen Artikel, werden zuerst die vorhandenen Einträge gelesen. Überschriften, Abschnitte, Länge und Ton werden daran angepasst. Tabellen können nicht erstellt werden. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Arbeitsaufgabe wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann ein für Gmail verbundenes Google-Konto mit Drive-Zugriff auch neue Google Docs erstellen. Passt kein Konto, sagt die Aufgabe, was du für die Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Link dazu, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitung wird beim Verbinden eingerichtet. Bei einer älteren Verbindung, die nur Lesen erlaubt, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke einmal darauf und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich einmal um Erlaubnis, deine Dateien zu lesen und zu ändern, auch Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin in der jeweiligen Aufgabe auf dein OK. Der Zugriff auf E-Mails und Kalender ändert sich nicht.

Wenn du diese Erlaubnis später zurückziehst, zeigt Microsoft OneDrive unter **Verbindungen** den Status **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen, mit deinem Konto gekoppelten Computer:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du auf **Bearbeiten erlauben** drückst und Microsoft die Bearbeitung nicht erlaubt, wirst du darüber informiert.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, den Zugriff auf die Dokumente zu erlauben, die du dafür auswählst, sie bearbeiten zu dürfen und neue Dokumente erstellen zu dürfen. Gmail muss nicht verbunden sein. Der Zugriff auf Gmail ändert sich nicht.

Anschließend kann deine Machine:

- Ein Google Doc lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, aber nur während der Arbeit an dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Gibt es in einem Aufgabenbereich mehrere Google-Docs-Verbindungen, liest und ändert deine Machine eine Datei über eine Verbindung, mit der sie die Datei öffnen und möglicherweise ändern kann.

Der Text der dafür ausgewählten Dokumente und der von ihr erstellten Dokumente wird wie oben beschrieben gespeichert. Der Rest deines Drive wird nicht durchsucht. Kommentare, geteilte Beiträge und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Dafür wäre Zugriff auf dein gesamtes Drive nötig, den sie nicht anfragt.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube den Zugriff auf beides. Google bittet dich darum, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu gewähren. Änderungen daran kann sie nicht vornehmen.

Danach liest deine Machine auch ein Google Sheet oder eine Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, aber nur während der Arbeit an dieser Aufgabe:

- Bei einem Sheet zuerst den verlinkten Tab oder die verlinkten Zellen, dann die übrigen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Versteckte Tabs werden nur gelesen, wenn sie verlinkt oder angefordert wurden.
- Bei Slides der Reihe nach den Text und die Sprechernotizen. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, kann sie auch ein Sheet oder eine Slides-Datei ändern, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde. Das funktioniert wie bei einem Dokument: Die Änderung wird nur vorbereitet, unter **Änderungen prüfen** angezeigt und erst nach einem Druck auf **Speichern** übernommen.

Google erlaubt Änderungen nur an Dateien, die du dafür auswählst. Beim ersten Mal zeigt die Aufgabe **Zugriff gewähren** an. Drücke darauf, wähle die Datei im Google-Fenster aus, gehe zurück und drücke **Speichern**. Das musst du für jede Datei einmal machen.

- In einem Sheet: neue Zellwerte in einem Tab, neue Zeilen unter der letzten Zeile oder ein neuer Tab. Jede Zelle wird vorher und nachher angezeigt. Werte werden als Text eingetragen. Eine Formel wird nur dann als Formel eingetragen, wenn die Aufgabe das ausdrücklich angibt.
- In Slides: Text auf einer Folie wird ersetzt und vorher und nachher angezeigt, oder es wird eine neue Folie mit Titel und Text erstellt.
- Es wird nur in die Datei geschrieben, so wie du sie gesehen hast. Hat jemand zwischenzeitlich die Zellen oder Folien geändert, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei kannst du im Chat nach dem Tab, den Zellen oder den Folien fragen, die du meinst. Ist eine Datei privat für jemand anderen, gelöscht oder eine Excel- oder PowerPoint-Datei, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einem Google Doc, Sheet oder einer Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine in einem dort angemeldeten Gmail-Konto mit vorhandenem Drive-Zugriff ein neues Google Doc erstellen. Unter **Dokumente und Dateien** wird dieses Konto als Google Docs angezeigt. Sie kann dort auch ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Wenn diese Anmeldung bereits Zugriff auf dein Drive hat, kann deine Machine auch deine Google Docs lesen:

1. Öffne **Verbindungen**, dann **Dokumente und Dateien**.
2. Drücke unter Google Docs beim gewünschten Konto auf **Lies meine Google Docs**.

Du musst dich nicht erneut anmelden, und Google wird um nichts Weiteres gebeten. Wenn die Schaltfläche nicht angezeigt wird, kann diese Anmeldung dein Drive nicht lesen.

- Der Text deiner Docs, Sheets (der erste Tab) und Slides wird gespeichert, auch bei Dateien, die mit dir geteilt wurden, und zwar beginnend mit den neuesten. Dateien in geteilten Laufwerken sind ausgenommen.
- Dort wird nur gelesen. Kommentare, Erwähnungen und geteilte Beiträge werden nicht übernommen und führen daher zu keiner Aufgabe.
- Die Dateien sind dem Bereich Arbeit oder Privat zugeordnet, je nachdem, von welchem Gmail-Konto sie stammen. Wenn du einen Bereich änderst, ändert sich auch der andere.
- Zum Beenden öffne dort Google Docs, dann **Details** und **Trennen**. Gmail bleibt verbunden, und bereits übernommene Inhalte bleiben erhalten.
- Wenn du das Gmail-Konto trennst, wird auch Google Docs dafür getrennt. Das wird dir vor der Bestätigung mitgeteilt.
- Dateien, die Google nicht exportieren kann, weil sie zu groß sind, werden erst übernommen, wenn sie geändert wurden.

Deine Machine liest auch eine Google-Sheet- oder Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, sofern diese Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Google wird niemals um weitere Berechtigungen gebeten, und die Dateien werden dort nicht geändert. Wenn Google den Zugriff verweigert, aktiviere in deinem eigenen Google-Projekt für diese Anmeldung die Google-Sheets- oder Slides-API.

## Personen und Projekte

Auf der Seite einer Person, Organisation oder eines Projekts werden die **Dokumente** angezeigt, beginnend mit den neuesten. Jedes Dokument wird in der zugehörigen App geöffnet. Ein Anhang öffnet die Nachricht, mit der er gesendet wurde, und eine Notiz ohne Link wird hier geöffnet.

Dokumente aus deinen Nachrichten, ohne zusätzlichen Zugriff:

- Links zu Google Docs, Sheets, Slides und Drive-Dateien, OneDrive- und SharePoint-Dateien sowie Seiten in Notion, Figma und Dropbox aus E-Mails, Chats und Besprechungseinladungen.
- Dateien im Anhang einer Nachricht: PDFs, Word-, Excel- und PowerPoint-Dateien und ähnliche Dateien. Bilder und Logos werden nicht aufgeführt.
- Dateien, die über E-Mails von Google oder Microsoft mit dir geteilt wurden, unter der Person, die sie geteilt hat.

Ein Dokument wird der Person zugeordnet, wenn sie es dir geschickt hat oder du es ihr und höchstens vier weiteren Personen geschickt hast. Personen in Cc zählen nicht. Newsletter, automatische E-Mails und E-Mails an mehr als 20 Personen zählen ebenfalls nicht. Dateien einer Besprechung werden der organisierenden Person und bei höchstens fünf Teilnehmenden auch den Teilnehmenden zugeordnet.

Jedes Dokument wird nur einmal angezeigt, zusammen mit der Person, die es zuletzt geteilt hat, und dem Zeitpunkt. Wenn aus deinen Nachrichten der Name des Dokuments nicht hervorgeht, siehst du, wohin es gesendet wurde, zum Beispiel **In: Q1 renewal**. Gibt es auch keinen Betreff, wird es nicht aufgeführt.

Dokumente, die deine Machine speichert, etwa deine Word-Dateien, ausgewählte Google Docs, Seiten in [Notion](notion.md) und Notizen in [Obsidian](obsidian.md):

- Werden auf der Seite der Person angezeigt, der das Dokument gehört oder die es zuletzt bearbeitet hat, sowie auf der Seite ihrer Organisation.
- Werden auf der Seite der Person angezeigt, um die es im Dokument geht: Ihr Name steht im Titel oder in den Ordnernamen, oder im Text wird wiederholt auf sie Bezug genommen. Ein Vorname allein reicht nicht. Haben zwei Personen denselben Namen und geht aus dem Dokument nicht hervor, um wen es sich handelt, erscheint es auf keiner der beiden Seiten.
- Werden auf der Projektseite angezeigt, wenn Nachrichten zu diesem Projekt auf das Google Doc verlinken oder das Dokument nach dem Projekt benannt ist oder davon handelt.

Dafür wird keine KI benötigt und es entstehen keine zusätzlichen Kosten. Nach einer Aktualisierung werden deine älteren Nachrichten und Notizen nach und nach gelesen. Eine Seite kann sich deshalb erst im Laufe einiger Stunden füllen.

Bei der Vorbereitung einer Aufgabe werden gespeicherte Dokumente verwendet, die den zugehörigen Personen gehören oder von ihnen bearbeitet wurden, sowie Dokumente des jeweiligen Projekts.

Aufgeführt werden nur Dokumente, die du selbst öffnen kannst. Ein privates Dokument oder eine private Notiz erscheint nie auf einer Arbeitsseite, und ein Arbeitsdokument nie auf einer privaten Seite. Dokumente werden nicht zum Graph deines Teams hinzugefügt, und eine verbundene KI erhält diese Liste nicht.

## Arbeit oder privat

Wie bei E-Mails richtet sich der Bereich nach der Kennzeichnung der Verbindung als Arbeit oder Privat. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen niemals dorthin.

## Verbindung trennen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach wird nichts mehr gelesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Entfernen ↗** den Eintrag auf deiner Einrichtungsseite. Drücke dort auf **Entfernen**.
