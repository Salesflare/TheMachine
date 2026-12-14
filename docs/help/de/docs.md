---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 5f45b6d995af478e
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss dafür nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit braucht, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Auf den Rest deines Drive greift sie nicht zu. Wenn sie Zugriff auf dein ganzes Drive hat, speichert sie auch deine Sheets (den ersten Tab) und Slides.

Die Inhalte bleiben aktuell: Eine Änderung wird übernommen, sobald das Dokument etwa 15 Minuten lang unverändert geblieben ist. Ältere Dokumente werden nach dem ersten Abgleich ebenfalls übernommen, nach und nach.

Lange Dokumente speichert sie vollständig und in Abschnitten. Dabei weiß sie, wo sich jeder Abschnitt befindet: unter welcher Überschrift, auf welcher PDF-Seite oder in welchen Tabellenzellen. Bei einer Frage, der Bearbeitung einer Aufgabe und bei einer verbundenen KI mit aktivierten **Nachrichten** wird der passende Abschnitt abgerufen, nicht nur der Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nie von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht oder in den Papierkorb verschoben wird, nicht mehr für dich freigegeben ist oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt. Eine fehlgeschlagene Google-Anmeldeprüfung entfernt keine gespeicherte Kopie.

Dateien, die andere über OneDrive für dich freigeben, Dateien in freigegebenen Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere für dich freigeben

Microsoft führt diese Dateien ab November 2026 nicht mehr auf. Freigaben und Erwähnungen in Dateien anderer erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail. Über die Schaltfläche darin lässt sich die Datei öffnen. Freigaben und Erwähnungen ohne E-Mail werden nicht erkannt.

## Was sie tun kann

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine nur dieses Dokument und nur während sie die Aufgabe bearbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Sie sucht außerdem in deinem eigenen OneDrive nach Dateien aller Art und zeigt dir den Link dazu. SharePoint-Websites und Dateien, die andere für dich freigeben, durchsucht sie nicht. Den Text gescannter PDFs kann sie nicht lesen.

Sie kann eine Antwort auf einen Kommentar entwerfen. Da Word keine Möglichkeit bietet, Antworten von außen zu veröffentlichen, musst du den Entwurf in Word kopieren.

Sie nimmt nie einen Vorschlag an, löst nie einen Kommentar auf, gibt nie eine Datei frei und ändert nie ein Dokument ohne dein OK.

Wenn du sie nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann sucht und liest sie nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument schreiben oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn eine Aufgabe oder ein Skill darum bittet. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Dokument freizugeben oder seinen Link zu senden, wartet auf dein OK.
- Eine Änderung an einem bestehenden Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, um die du im Chat der Aufgabe bittest, führt sie sofort aus.
- Sie schreibt nur in das Dokument, so wie es dir angezeigt wurde. Wenn jemand es inzwischen geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber. Bitte um einen neuen Entwurf.
- In Talk liest sie die ganze Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument ablehnt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es erneut versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. In einem neuen Google Doc wird dieser Abstand automatisch hinzugefügt. **Änderungen prüfen** zeigt jede Änderung an.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des jeweiligen Unternehmens gespeichert, nie in einem privaten Konto. Auf deinem eigenen Computer kann auch ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, neue Google Docs erstellen. Wenn kein Konto geeignet ist, erklärt die Aufgabe, was du für Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit einem Link dazu, bleibt die Aufgabe offen und die Machine entwirft diesen Schritt. Er wartet auf dein OK.

Die Bearbeitung ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke sie einmal und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um eine einmalige Freigabe zum Lesen und Ändern deiner Dateien, einschließlich der Dateien, die andere für dich freigegeben haben. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Freigabe später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** die Meldung **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft das Bearbeiten nicht erlaubt, wirst du darüber informiert.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich darum, deiner Machine Zugriff auf die Dokumente zu erlauben, die du ihr zeigst, und neue Dokumente zu erstellen. Gmail muss dafür nicht verbunden sein. Dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google Doc lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, aber nur während sie die Aufgabe bearbeitet.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn es in einem Aufgabenbereich mehr als eine Google-Docs-Verbindung gibt, liest und ändert sie eine Datei über eine Verbindung, die sie öffnen und möglicherweise ändern kann.

Sie speichert den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat, wie oben beschrieben. Den Rest deines Drive durchsucht sie nicht. Kommentare, Freigaben und Vorschläge sieht sie nur in Dokumenten, die sie erstellt hat. Für mehr Zugriff müsste sie auf dein ganzes Drive zugreifen können. Danach fragt sie nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube den Zugriff auf beides. Google bittet dich darum, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu geben. Ändern kann sie diese nicht.

Danach liest deine Machine auch eine Google-Sheets- oder Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, aber nur während sie die Aufgabe bearbeitet:

- Bei einem Sheet zuerst den verlinkten Tab oder die verlinkten Zellen, danach die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verlinkt oder danach gefragt wird.
- Bei Slides den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine die Dateien lesen kann, kann sie möglicherweise auch ein Sheet oder eine Slides-Datei ändern, das in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist. Das funktioniert wie bei Dokumenten: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an und geschrieben wird erst, wenn du **Speichern** drückst.

Google erlaubt ihr nur, die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Drücke darauf, wähle die Datei im Google-Fenster aus, kehre dann zurück und drücke **Speichern**. Das musst du für jede Datei einmal machen.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle werden vorher und nachher angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das ausdrücklich vorgibt.
- In Slides: Text auf einer Folie ersetzen, mit Vorher und Nachher, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie sie dir angezeigt wurde. Wenn jemand die Zellen oder Folien inzwischen geändert hat, wird nichts geschrieben und die Aufgabe informiert dich darüber.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für jemand anderen freigegeben, gelöscht oder eine Excel- oder PowerPoint-Datei ist, informiert dich die Aufgabe darüber. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google Doc in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Sie liest deine anderen Google Docs oder deren Kommentare nicht. Unter **Dokumente und Dateien** wird das Konto als Google Docs angezeigt. Außerdem kann sie ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest auch eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, wenn dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Weitere Berechtigungen fragt sie bei Google nie an und die Dateien dort ändert sie nicht. Wenn Google den Zugriff verweigert, aktiviere die Google Sheets API oder Slides API im eigenen Google-Projekt dieses Kontos.

## Personen und Projekte

Zu jedem gespeicherten Dokument wird auch angezeigt, wohin es gehört:

- Auf der Seite der Person, der es gehört oder die es zuletzt bearbeitet hat, und auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei und nicht aus der Liste, mit wem sie geteilt wurde.
- Auf der Seite eines Projekts, wenn in den Nachrichten des Projekts auf das Google Doc verlinkt wird oder der Dokumenttitel dem Projektnamen entspricht. Word-Dateien werden nur anhand des Titels einem Projekt zugeordnet.
- Bei der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder dieses Projekt geht.

Auf der Seite eines Eintrags werden die Dokumente unter **Dokumente** aufgeführt, beginnend mit der zuletzt bearbeiteten Datei. Jedes Dokument lässt sich in Google Docs oder Word öffnen.

Ein privates Dokument wird nie auf einer Arbeitsseite angezeigt oder für eine Aufgabe aus dem Bereich Arbeit verwendet. Ein Dokument aus dem Bereich Arbeit wird nie auf einer privaten Seite angezeigt. Dokumente erscheinen nicht im Graph deines Teams.

## Arbeit oder privat

Die Dokumente übernehmen die Kennzeichnung Arbeit oder Privat ihrer Verbindung, wie bei E-Mails. Dokumente aus dem Bereich Arbeit können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente werden nie dort angezeigt.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach werden keine Dokumente mehr gelesen. Was bereits übernommen wurde, bleibt erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
