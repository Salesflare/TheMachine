---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 2b9015c35aff0818
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss dafür nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit erfordert, wird eine Aufgabe.

## Dateien, die andere mit dir teilen

Microsoft führt diese ab November 2026 nicht mehr auf. Geteilte Dateien und Erwähnungen in Dateien anderer Personen erreichen deine Machine dann nur noch als E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine Aufgabe daraus öffnet die E-Mail. Über die Schaltfläche darin öffnest du die Datei. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine dieses Dokument, aber nur, während sie an der Aufgabe arbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Sie sucht auch nach Dateien aller Art in deinem OneDrive und gibt dir den Link dazu. SharePoint-Websites und Dateien, die mit dir geteilt wurden, durchsucht sie nicht. Den Text eines gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf zu einem Kommentar erstellen. Word bietet keine Möglichkeit, Antworten von außerhalb zu posten. Kopiere den Entwurf deshalb in Word.

Sie nimmt niemals einen Vorschlag an, löst keinen Kommentar auf, teilt keine Datei und ändert kein Dokument ohne dein OK.

Wenn du die Funktion nur zum Ausführen von Aufgaben nutzen möchtest, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest deine Machine nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument schreiben oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Sie erstellt ein neues Dokument sofort, wenn die Aufgabe oder ein Skill danach fragt. Das Dokument ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Teilen des Dokuments oder das Versenden des Links dazu wartet auf dein OK.
- Änderungen an bestehenden Dokumenten bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anforderst, führt sie sofort aus.
- Sie schreibt nur in das Dokument in dem Zustand, in dem du es gesehen hast. Wenn jemand es inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google das Erstellen eines neuen Dokuments ablehnt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es noch einmal versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv und unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. In einem neuen Google-Dokument wird dieser Abstand automatisch eingefügt. **Änderungen prüfen** zeigt jede Änderung an.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Work-Aufgabe wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann ein für Gmail verbundenes Google-Konto mit Drive-Zugriff ebenfalls neue Google Docs erstellen. Wenn kein passendes Konto verbunden ist, sagt dir die Aufgabe, was du für Work verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Link darauf, bleibt die Aufgabe offen und bereitet diesen Schritt zur Bestätigung durch dich vor.

Die Bearbeitungsfunktion ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** **Bearbeiten erlauben** angezeigt. Drücke die Schaltfläche einmal und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um ein OK, um deine Dateien zu lesen und zu ändern, auch Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du dieses OK später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube den Lese- und Bearbeitungszugriff auf deine Dateien.

Wenn Microsoft den Lesezugriff nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft den Bearbeitungszugriff nicht erlaubt, wird dir das angezeigt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich um die Erlaubnis, die Dokumente anzusehen und zu bearbeiten, auf die du verweist, und neue zu erstellen. Gmail muss nicht verbunden sein. Dein Gmail-Zugriff ändert sich nicht.

Deine Machine:

- Liest ein Google-Dokument, das in den Nachrichten einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde, aber nur, während sie an dieser Aufgabe arbeitet.
- Bereitet Änderungen an diesem Dokument vor. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Erstellt neue private Dokumente in deinem Google Drive.

Wenn im Bereich einer Aufgabe mehrere Google-Docs-Verbindungen vorhanden sind, liest und ändert sie eine Datei über eine Verbindung, mit der sie geöffnet und möglicherweise geändert werden kann.

Sie durchsucht dein Drive nicht. Kommentare, geteilte Dateien und Vorschläge sieht sie nur in Dokumenten, die sie erstellt hat. Für mehr Zugriff müsste sie dein gesamtes Drive verwenden. Darum bittet sie dich nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube beides. Google bittet dich darum, deiner Machine Zugriff auf deine Sheets- und Slides-Dateien zu geben. Sie kann diese nicht ändern.

Danach liest deine Machine auch eine Google-Sheets- oder Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in den Chat der Aufgabe eingefügt wurde, aber nur, während sie an dieser Aufgabe arbeitet:

- In einer Tabelle zuerst den verlinkten Tab oder die verlinkten Zellen, dann die übrigen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verwiesen oder danach gefragt wird.
- In Präsentationen den Text und die Sprechernotizen, der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Nachdem deine Machine sie gelesen hat, wird in Google Docs möglicherweise auch **Bearbeiten von Sheets und Slides erlauben** angezeigt. Drücke darauf und erlaube beides. Deine Machine kann dann eine in einer Aufgabe verlinkte oder in den Chat eingefügte Sheets- oder Slides-Datei genauso ändern wie ein Dokument: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an und erst wenn du **Speichern** drückst, wird etwas geschrieben.

- In einer Tabelle: neue Zellwerte in einem Tab, Zeilen unterhalb der letzten Zeile oder ein neuer Tab. Für jede Zelle werden vorher und nachher angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das vorgibt.
- In Präsentationen: Text auf einer Folie ersetzen, mit Vorher-Nachher-Ansicht, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei in dem Zustand, in dem du sie gesehen hast. Wenn jemand die betreffenden Zellen oder Folien inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei privat für eine andere Person ist, gelöscht wurde oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem dort angemeldeten Gmail-Konto erstellen, das bereits Drive-Zugriff hat. Deine anderen Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird das Konto als Google Docs angezeigt. Außerdem kann sie dort ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Sie liest auch eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in den Chat eingefügt wurde, wenn die dortige Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Sie bittet Google niemals um weitere Berechtigungen und ändert diese Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere in deinem eigenen Google-Projekt für diese Anmeldung die Google-Sheets- oder Slides-API.

## Work oder privat

Wie bei E-Mails richtet sie sich nach der Kennzeichnung Work oder Personal der jeweiligen Verbindung. Work-Dokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen niemals dorthin.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Die Verbindung liest dann keine Dateien mehr. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite mit der Anmeldung.
