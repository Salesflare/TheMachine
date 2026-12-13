---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 4d804b8bc6d22791
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Bei der ersten Synchronisierung werden die letzten 7 Tage berücksichtigt. Jeder Eintrag wird mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit braucht, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Sie sieht nicht den Rest deines Drive. Wenn du Zugriff auf dein gesamtes Drive gewährst, auch deine Sheets (den ersten Tab) und Slides.

Die Inhalte bleiben aktuell: Eine Änderung wird übernommen, sobald das Dokument etwa 15 Minuten lang unverändert geblieben ist. Nach der ersten Synchronisierung werden auch ältere Dokumente nach und nach übernommen.

Lange Dokumente werden vollständig und in Abschnitten gespeichert. Deine Machine weiß, wo jeder Abschnitt steht: unter welcher Überschrift, auf welcher PDF-Seite oder in welchen Tabellenzellen. Bei einer Frage, bei der Bearbeitung einer Aufgabe und für eine verbundene KI mit aktiviertem **Nachrichten**-Zugriff wird der passende Abschnitt abgerufen, nicht nur der Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht oder in den Papierkorb verschoben wird, nicht mehr mit dir geteilt ist oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt.

Dateien, die andere mit dir in OneDrive teilen, Dateien in freigegebenen Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft stellt diese Dateien ab November 2026 nicht mehr in der Liste dar. Freigaben und Erwähnungen in Dateien anderer Personen erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine Aufgabe, die aus einer solchen E-Mail entsteht, öffnet die E-Mail, und über die Schaltfläche darin gelangst du zur Datei. Freigaben und Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn für eine Aufgabe der Text eines Dokuments benötigt wird, liest deine Machine genau dieses Dokument und nur während sie die Aufgabe bearbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und zeigt dir den Link dazu. Sie durchsucht keine SharePoint-Websites oder Dateien, die mit dir geteilt wurden. Den Text gescannter PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf zu einem Kommentar erstellen. Word bietet keine Möglichkeit, Antworten von außerhalb zu posten. Deshalb kopierst du den Entwurf in Word.

Sie nimmt Vorschläge nie an, löst keine Kommentare auf, teilt keine Dateien und ändert keine Dokumente ohne dein OK.

Damit sie nur Aufgaben erledigt, deaktiviere **Kommentare und geteilte Beiträge lesen** unter **Details**. Sie sucht dann nur nach den Dateien, die für deine Aufgaben benötigt werden, liest sie und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument schreiben oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn eine Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Teilen oder Versenden des Links wartet auf dein OK.
- Änderungen an einem vorhandenen Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anforderst, setzt sie sofort um.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn jemand es inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument nicht zulässt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es erneut versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche und Abstand nach Absätzen. Bei einem neuen Google-Dokument wird dieser Abstand automatisch eingefügt. **Änderungen prüfen** zeigt jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Arbeitsaufgabe wird im Konto des jeweiligen Unternehmens gespeichert, nie in einem privaten Konto. Auf deinem eigenen Computer kann auch ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, neue Google Docs erstellen. Wenn kein Konto passt, erklärt die Aufgabe, was du für die Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es nutzen kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Link zum Dokument, bleibt die Aufgabe offen und bereitet diesen Schritt zur Bestätigung durch dich vor.

Die Bearbeitungsfunktion ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur lesen kann, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Drücke sie einmal und bestätige die Freigabe.

## Welche Berechtigungen angefragt werden

Microsoft fragt dich einmal um Erlaubnis, deine Dateien zu lesen und zu ändern, auch Dateien, die mit dir geteilt wurden. Jede Änderung wartet trotzdem auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Erlaubnis später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** die Meldung **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbindung herstellen

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht zulässt, wird der Dienst nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft das Bearbeiten nicht zulässt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google fragt dich, ob deine Machine die Dokumente, auf die du sie verweist, ansehen und bearbeiten sowie neue Dokumente erstellen darf. Gmail muss nicht verbunden sein und dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, aber nur während sie die Aufgabe bearbeitet.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn es im Bereich einer Aufgabe mehr als eine Google-Docs-Verbindung gibt, liest und ändert deine Machine eine Datei über eine Verbindung, mit der sie die Datei öffnen und möglicherweise ändern kann.

Wie oben beschrieben speichert sie den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, Freigaben und Vorschläge sieht sie nur in Dokumenten, die sie erstellt hat. Für mehr Zugriff müsste sie dein gesamtes Drive nutzen können. Danach fragt sie nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke die Schaltfläche und erlaube den Zugriff auf beides. Google fragt, ob deine Machine deine Sheets- und Slides-Dateien ansehen darf. Ändern kann sie sie nicht.

Danach liest deine Machine auch Google-Sheets- oder Slides-Dateien, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt sind, aber nur während sie die Aufgabe bearbeitet:

- Bei einer Tabelle zuerst den verlinkten Tab oder die verlinkten Zellen, danach die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verwiesen oder danach gefragt wird.
- Bei Slides den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, kann sie möglicherweise auch eine in einer Aufgabe verlinkte oder in deren Chat eingefügte Sheets- oder Slides-Datei ändern. Dabei geht sie genauso vor wie bei einem Dokument: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an, und erst wenn du **Speichern** drückst, wird etwas geschrieben.

Google erlaubt deiner Machine nur, die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Drücke die Schaltfläche, wähle die Datei im Google-Fenster aus, wechsle zurück und drücke **Speichern**. Das musst du für jede Datei einmal machen.

- In einer Tabelle: neue Zellwerte in einem Tab, neue Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle werden vorher und nachher angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das verlangt.
- In Slides: Text auf einer Folie ersetzen, mit Vorher- und Nachher-Ansicht, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand die betreffenden Zellen oder Folien inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei nenne im Chat den Tab, die Zellen oder die Folien, die du meinst. Wenn eine Datei privat für jemand anderen ist, gelöscht wurde oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Sie liest weder deine anderen Google Docs noch deren Kommentare. Unter **Dokumente und Dateien** wird es als Google Docs für dieses Konto angezeigt. Außerdem kann sie ein Dokument ändern, das sie dort für eine Aufgabe erstellt hat.

Sie liest auch eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in deren Chat eingefügt ist, sofern die dortige Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google nie nach weiteren Berechtigungen und ändert diese Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere die Google-Sheets- oder Slides-API im eigenen Google-Projekt dieser Anmeldung.

## Personen und Projekte

Bei jedem gespeicherten Dokument wird außerdem angezeigt, wo es hingehört:

- Auf der Seite der Person, der es gehört oder die es zuletzt bearbeitet hat, und auf der Seite ihrer Organisation. Deine Machine liest diese Namen direkt aus der Datei, nicht aus der Liste der Personen, mit denen sie geteilt wurde.
- Auf der Seite eines Projekts, wenn in den Nachrichten des Projekts auf das Google-Dokument verlinkt wird oder der Titel des Dokuments dem Projektnamen entspricht. Word-Dateien werden nur anhand ihres Titels einem Projekt zugeordnet.
- In der Vorbereitung einer Aufgabe, wenn es in der Aufgabe um diese Personen oder dieses Projekt geht.

Auf der Seite eines Eintrags werden die Dokumente unter **Dokumente** aufgeführt, mit der zuletzt bearbeiteten Datei zuerst. Jedes Dokument wird in Google Docs oder Word geöffnet.

Ein privates Dokument wird nie auf einer Arbeitsseite angezeigt und gelangt nie zu einer Arbeitsaufgabe. Ein Arbeitsdokument wird nie auf einer privaten Seite angezeigt. Dokumente erscheinen nicht im Graph deines Teams.

## Arbeit oder privat

Wie bei E-Mails richtet sich die Zuordnung nach der Kennzeichnung Arbeit oder Privat der jeweiligen Verbindung. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente nicht.

## Verbindung trennen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Die Verbindung liest dann keine Dateien mehr. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
