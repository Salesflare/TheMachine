---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05cce4ed8faa4c7f
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien auf OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten zu deinen Word-Dateien sowie Kommentare darin, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jedes Element ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, der deine Aufmerksamkeit braucht, wird eine Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente, damit sie weiß, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien, PDFs sowie Text-, Markdown- und CSV-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Der Rest deines Drive wird nicht durchsucht. Wenn du Zugriff auf dein gesamtes Drive gewährst, werden alle deine Google Docs sowie auch deine Sheets (der erste Tab) und Slides gelesen. Informationen zu deinem eigenen Computer findest du unter [Google Docs auf deinem eigenen Computer](docs.md#google-docs-on-your-own-computer).

Die Dokumente bleiben aktuell: Änderungen werden übernommen, sobald ein Dokument etwa 15 Minuten lang unverändert war. Nach dem ersten Abgleich werden auch ältere Dokumente nach und nach übernommen.

Lange Dokumente werden vollständig und in Teilen gespeichert. Deine Machine weiß, woher jeder Teil stammt: aus welcher Überschrift, von welcher PDF-Seite oder aus welchen Zellen eines Sheets. Bei Fragen, der Bearbeitung einer Aufgabe und einer verbundenen KI mit aktiviertem **Nachrichten** wird der passende Teil abgerufen, nicht nur der Anfang.

Du findest die Dokumente über die Suche. Bei der Bearbeitung einer Aufgabe werden nur Dokumente aus demselben Bereich verwendet, also Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wenn ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben wird, werden sein Text und seine Kommentare von deiner Machine entfernt. Eine fehlgeschlagene Google-Anmeldeprüfung entfernt keine gespeicherte Kopie.

Dateien, die andere mit dir in OneDrive teilen, Dateien in geteilten Laufwerken, gescannte PDFs und andere Dateitypen werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft führt diese Dateien ab November 2026 nicht mehr auf. Geteilte Dateien und Erwähnungen in Dateien anderer Personen erreichen deine Machine dann nur noch über Microsoft-E-Mails. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail, und über die Schaltfläche darin wird die Datei geöffnet. Geteilte Dateien oder Erwähnungen ohne E-Mail werden nicht erkannt.

## Was möglich ist

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine genau dieses Dokument und nur während der Bearbeitung dieser Aufgabe. Word-, PDF- und Textdateien können gelesen werden.

Deine Machine sucht außerdem nach Dateien aller Art in deinem eigenen OneDrive und stellt dir den Link bereit. SharePoint-Websites und Dateien, die mit dir geteilt wurden, werden nicht durchsucht. Den Text gescannter PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf zu einem Kommentar erstellen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Sie nimmt niemals einen Vorschlag an, löst keinen Kommentar auf, teilt keine Datei und ändert kein Dokument ohne dein OK.

Wenn du die Funktion nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere **Kommentare und Freigaben lesen** unter **Details**. Deine Machine findet und liest dann nur die Dateien, die für deine Aufgaben benötigt werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn eine Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Dokument zu teilen oder seinen Link zu senden, wartet auf dein OK. Wenn danach noch etwas zu erledigen ist, etwa die Antwort mit dem Link, bleibt die Aufgabe offen, bis auch das erledigt ist.
- Eine Änderung an einem vorhandenen Dokument bereitet sie nur vor. Wähle **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anforderst, nimmt sie sofort vor.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn jemand es inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein klares Ja.
- Wenn Microsoft oder Google ein neues Dokument ablehnt, erklärt die Aufgabe den Grund und zeigt **Prüfen und erstellen** an, damit du es noch einmal versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungen und nummerierte Listen, Seitenumbrüche und Abstände nach Absätzen. Bei einem neuen Google Doc wird der Abstand automatisch hinzugefügt. **Änderungen prüfen** zeigt jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, etwa einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Arbeitsaufgabe wird im Konto des jeweiligen Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann ein für Gmail verbundenes Google-Konto mit Drive-Zugriff auch neue Google Docs verwenden. Wenn kein Konto passt, erklärt die Aufgabe, was du für die Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, etwa bei einer Antwort mit dem Dokumentlink, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Bearbeitungszugriff wird beim Verbinden eingerichtet. Bei einer älteren Verbindung, die nur Leserechte hat, wird unter **Verbindungen** die Option **Bearbeiten erlauben** angezeigt. Wähle sie einmal aus und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um ein OK, um deine Dateien zu lesen und zu ändern, auch Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender bleibt unverändert.

Wenn du dieses OK später zurückziehst, zeigt Microsoft OneDrive unter **Verbindungen** die Meldung **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen, mit deinem Konto gekoppelten Computer:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive**.
- Wähle **Mit Microsoft anmelden** und erlaube den Lese- und Bearbeitungszugriff auf deine Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** auswählst und Microsoft keine Bearbeitung erlaubt, wirst du darüber informiert.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs**. Google fragt dich, ob deine Machine die Dokumente ansehen darf, auf die du sie verweist, und neue Dokumente erstellen darf. Gmail muss nicht verbunden sein. Der Zugriff auf dein Gmail bleibt unverändert.

Danach kann deine Machine:

- Ein Google Doc lesen, das in den Nachrichten einer Aufgabe verknüpft oder in deren Chat eingefügt wurde, und zwar nur während der Bearbeitung dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn für den Bereich einer Aufgabe mehrere Google Docs-Verbindungen bestehen, liest und ändert deine Machine eine Datei über eine Verbindung, die sie öffnen und gegebenenfalls ändern kann.

Wie oben beschrieben, speichert deine Machine den Text der Dokumente, die du für sie ausgewählt hast, sowie der Dokumente, die sie erstellt hat. Der Rest deines Drive wird nicht durchsucht. Kommentare, geteilte Dateien und Vorschläge sieht sie nur in Dokumenten, die sie erstellt hat. Dafür wäre Zugriff auf dein gesamtes Drive nötig. Danach fragt sie nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, wähle die Option aus und erlaube beides. Google fragt, ob deine Machine deine Sheets- und Slides-Dateien ansehen darf. Ändern kann sie sie nicht.

Danach liest deine Machine außerdem ein Google Sheet oder eine Slides-Datei, die in den Nachrichten einer Aufgabe verknüpft oder in deren Chat eingefügt wurde, und zwar nur während der Bearbeitung dieser Aufgabe:

- Bei einem Sheet zuerst den verknüpften Tab oder die verknüpften Zellen, dann die anderen Tabs, bis zu 2.000 Zellen. Formeln werden mit ihrem Ergebnis angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verwiesen oder danach gefragt wird.
- Bei Slides den Text und die Sprechernotizen in ihrer Reihenfolge. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie gelesen hat, kann sie auch eine in einer Aufgabe verknüpfte oder in deren Chat eingefügte Sheet- oder Slides-Datei ändern, so wie sie ein Dokument ändert: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an und erst wenn du **Speichern** auswählst, wird sie übernommen.

Google erlaubt deiner Machine nur, Dateien zu ändern, die du für sie ausgewählt hast. Beim ersten Mal wird in der Aufgabe **Zugriff gewähren** angezeigt. Wähle die Option aus, wähle die Datei im Google-Fenster aus, kehre dann zurück und wähle **Speichern**. Das musst du für jede Datei einmal tun.

- In einem Sheet: neue Zellwerte in einem Tab, neue Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle wird der vorherige und der neue Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn es in der Aufgabe steht.
- In Slides: Text auf einer Folie ersetzen, mit vorherigem und neuem Text, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand diese Zellen oder Folien inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für jemand anderen zugänglich, gelöscht oder eine Excel- oder PowerPoint-Datei ist, wirst du in der Aufgabe darüber informiert. Ein Google-Drive-Link funktioniert genauso, wenn er auf eine Google-Docs-, Sheet- oder Slides-Datei verweist.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google Doc in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Unter **Dokumente und Dateien** wird es für dieses Konto als Google Docs angezeigt. Deine Machine kann dort auch ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Wenn diese Anmeldung bereits dein Drive lesen kann, kann deine Machine auch deine Google Docs lesen:

1. Öffne **Verbindungen**, dann **Dokumente und Dateien**.
2. Wähle bei Google Docs im gewünschten Konto **Meine Google Docs lesen**.

Du musst dich nicht ein zweites Mal anmelden, und Google wird um keine neuen Berechtigungen gebeten. Wenn die Schaltfläche nicht angezeigt wird, kann diese Anmeldung dein Drive nicht lesen.

- Deine Machine speichert den Text deiner Docs, Sheets (der erste Tab) und Slides, einschließlich der Dateien, die mit dir geteilt wurden, beginnend mit den neuesten. Dateien in geteilten Laufwerken werden nicht gespeichert.
- Sie liest sie nur. Kommentare, Erwähnungen und geteilte Dateien werden nicht übernommen, daher wird daraus keine Aufgabe.
- Die Dateien gehören wie das jeweilige Gmail-Konto zum Bereich Arbeit oder Privat. Ändert sich einer davon, ändert sich auch der andere.
- Um die Verbindung zu beenden, öffne dort Google Docs und wähle dann **Details** und **Trennen**. Gmail bleibt verbunden, und bereits übernommene Inhalte bleiben erhalten.
- Wenn du das Gmail-Konto trennst, wird auch die zugehörige Google-Docs-Verbindung getrennt. Das wird dir vor der Bestätigung mitgeteilt.
- Eine Datei, die für den Export durch Google zu groß ist, wird nicht übernommen, bis sie geändert wird.

Deine Machine liest außerdem eine in einer Aufgabe verknüpfte oder in deren Chat eingefügte Google-Sheet- oder Slides-Datei, wenn diese Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Sie bittet Google niemals um mehr Zugriff und ändert die Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere in diesem Google-Konto in deinem eigenen Google-Projekt die Google-Sheets- oder Slides-API.

## Personen und Projekte

Auf der Seite einer Person, einer Organisation oder eines Projekts werden die zugehörigen **Dokumente** angezeigt, beginnend mit den neuesten. Jedes Dokument wird in der jeweiligen App geöffnet. Ein Anhang öffnet die Nachricht, mit der er angekommen ist. Eine Notiz ohne Link wird hier geöffnet.

Dokumente aus deinen Nachrichten, ohne zusätzlichen Zugriff:

- Links zu Google Docs, Sheets, Slides und Drive-Dateien, OneDrive- und SharePoint-Dateien sowie Seiten in Notion, Figma und Dropbox, die in E-Mails, Chats und Besprechungseinladungen enthalten sind.
- An eine Nachricht angehängte Dateien: PDF, Word, Excel, PowerPoint und Ähnliches. Bilder und Logos werden nicht aufgeführt.
- Dateien, die über die eigenen E-Mails von Google oder Microsoft mit dir geteilt wurden, unter der Person, die sie geteilt hat.

Ein Dokument wird einer Person zugeordnet, wenn sie es dir geschickt hat oder wenn du es ihr und höchstens vier weiteren Personen geschickt hast. Personen in Cc zählen nicht. Newsletter, automatische E-Mails und E-Mails an mehr als 20 Personen zählen ebenfalls nicht. Dateien einer Besprechung gehören der organisierenden Person sowie den Teilnehmenden, wenn es höchstens fünf sind.

Jedes Dokument wird einmal aufgeführt, mit der Person, die es zuletzt geteilt hat, und dem Zeitpunkt. Wenn aus deinen Nachrichten nicht hervorgeht, wie das Dokument heißt, wird der Ort angezeigt, an den es geschickt wurde, zum Beispiel **In: Q1 renewal**. Gibt es auch keinen Betreff, wird es nicht aufgeführt.

Dokumente, die deine Machine speichert, etwa deine Word-Dateien, ausgewählte Google Docs, [Notion](notion.md)-Seiten und [Obsidian](obsidian.md)-Notizen:

- Auf der Seite der Person, der das Dokument gehört oder die es zuletzt bearbeitet hat, sowie auf der Seite ihrer Organisation.
- Auf der Seite der Person, um die es in einem Dokument geht: Ihr Name steht im Titel oder in den Ordnernamen, oder der Text bezieht sich wiederholt auf sie. Nur ein Vorname reicht nicht. Haben zwei Personen denselben Namen und geht aus dem Dokument nicht hervor, um wen es geht, wird es auf keiner der beiden Seiten angezeigt.
- Auf der Seite eines Projekts, wenn die Nachrichten dazu auf das Google Doc verweisen oder das Dokument nach dem Projekt benannt ist oder davon handelt.
- Auf der Seite eines Projekts, ohne dass es namentlich genannt wird, sobald diese Funktion für deine Machine aktiviert ist: Ein Dokument passt zu den Nachrichten des Projekts und nennt eine Person darin oder gehört zu einem bereits dort aufgeführten Dokument, zum Beispiel weil es im selben Ordner liegt. Es wird angegeben, warum das Dokument dort erscheint. Mit **Entfernen** kannst du es dauerhaft entfernen. Es werden nicht alle passenden Dokumente gefunden. Viele bleiben unberücksichtigt, vor allem solche, in denen niemand aus dem Projekt genannt wird.

Dafür wird keine KI verwendet und es entstehen keine zusätzlichen Kosten. Nach einer Aktualisierung werden ältere Nachrichten und Notizen nach und nach gelesen. Deshalb kann es einige Stunden dauern, bis eine Seite vollständig ist.

Bei der Vorbereitung einer Aufgabe werden gespeicherte Dokumente berücksichtigt, die den zugehörigen Personen gehören oder von ihnen bearbeitet wurden, sowie Dokumente des zugehörigen Projekts.

Aufgeführt werden nur Dokumente, die du selbst öffnen kannst. Ein privates Dokument oder eine private Notiz erscheint nie auf einer Arbeitsseite. Ein Arbeitsdokument erscheint nie auf einer privaten Seite. Dokumente werden nicht in den Graph deines Teams übernommen und eine verbundene KI erhält diese Liste nicht.

## Arbeit oder privat

Die Dokumente übernehmen wie E-Mails die Kennzeichnung Arbeit oder Privat ihrer Verbindung. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente werden niemals dort angezeigt.

## Verbindung trennen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Deine Machine hört dann auf zu lesen. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Entfernen ↗** den entsprechenden Eintrag auf deiner Einrichtungsseite. Wähle dort **Entfernen**.
