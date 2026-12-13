---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien in OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 21ac52a617660d7b
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten in deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.
- Der Text der Word-Dateien in deinem eigenen OneDrive, der als Wissen gespeichert wird (siehe unten).

Die erste Synchronisierung reicht 7 Tage zurück. Jeder Eintrag ist mit den Personen und Projekten in deinem [Graph](graph.md) verknüpft. Ein Kommentar, um den du dich kümmern musst, wird zu einer Aufgabe.

## Was gespeichert wird

Deine Machine speichert den Text deiner Dokumente. So weiß sie, was darin steht, wenn sie eine Aufgabe bearbeitet. Du musst nichts aktivieren.

- Aus Microsoft OneDrive: die Word-Dateien in deinem eigenen OneDrive.
- Aus Google Docs: die Dokumente, die du für deine Machine ausgewählt hast, und die Dokumente, die sie erstellt hat. Auf den Rest deines Drive greift sie nicht zu.

Die Dokumente bleiben aktuell: Änderungen werden übernommen, sobald ein Dokument etwa 15 Minuten lang nicht bearbeitet wurde. Nach der ersten Synchronisierung werden auch ältere Dokumente übernommen, nach und nach.

Du findest sie über die Suche. Bei einer Aufgabe werden nur Dokumente aus dem jeweiligen Bereich verwendet, Arbeit oder Privat. Ein Dokument wird nicht von selbst zu einer Aufgabe.

Wird ein Dokument gelöscht, in den Papierkorb verschoben, nicht mehr mit dir geteilt oder aus deinem OneDrive verschoben, werden sein Text und seine Kommentare von deiner Machine entfernt.

Word-Dateien, die andere mit dir teilen, Dokumente in geteilten Laufwerken, Sheets, Slides und PDFs werden nicht gespeichert. Deine Machine liest sie nur, wenn sie für eine Aufgabe benötigt werden.

## Dateien, die andere mit dir teilen

Microsoft führt diese Dateien ab November 2026 nicht mehr auf. Geteilte Dateien und Erwähnungen in Dateien anderer erreichen deine Machine dann nur noch über E-Mails von Microsoft. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine daraus erstellte Aufgabe öffnet die E-Mail, über die Schaltfläche darin wird die Datei geöffnet. Geteilte Dateien und Erwähnungen ohne E-Mail werden nicht erkannt.

## Was sie tun kann

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine dieses Dokument, und zwar nur während der Bearbeitung der Aufgabe. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und stellt dir den Link bereit. Sie durchsucht keine SharePoint-Websites und keine Dateien, die mit dir geteilt wurden. Den Text eines gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf zu einem Kommentar erstellen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Sie nimmt niemals einen Vorschlag an, löst keinen Kommentar auf, teilt keine Datei und ändert kein Dokument ohne dein OK.

Wenn du sie nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere **Kommentare und geteilte Beiträge lesen** unter **Details**. Dann findet und liest sie nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn die Aufgabe oder ein Skill eines anfordert. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe wird **Dokument öffnen** angezeigt. Das Dokument zu teilen oder den Link zu senden, wartet auf dein OK.
- Eine Änderung an einem bestehenden Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anforderst, setzt sie sofort um.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es inzwischen jemand geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument nicht zulässt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, um es erneut zu versuchen.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem Formatierungen anwenden: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, einen Seitenumbruch und Abstand nach Absätzen. Bei einem neuen Google-Dokument wird dieser Abstand automatisch eingefügt. Unter **Änderungen prüfen** siehst du jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, etwa einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und passt Überschriften, Abschnitte, Länge und Ton daran an. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Aufgabe aus dem Bereich Arbeit wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann ein für Gmail verbundenes Google-Konto mit Drive-Zugriff auch neue Google Docs erstellen. Wenn kein passendes Konto vorhanden ist, teilt dir die Aufgabe mit, was du für den Bereich Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Dokumentlink, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitungsfunktion wird beim Verbinden freigeschaltet. Bei einer älteren Verbindung, die nur Lesezugriff hat, wird unter **Verbindungen** **Bearbeiten erlauben** angezeigt. Drücke darauf und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um eine einmalige Zustimmung, deine Dateien zu lesen und zu ändern, auch solche, die mit dir geteilt wurden. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Zustimmung später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbinden

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht zulässt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft das Bearbeiten nicht zulässt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich, den Zugriff auf die Dokumente zu erlauben, auf die du verweist, sowie deren Bearbeitung und das Erstellen neuer Dokumente. Gmail muss nicht verbunden sein und dein Gmail-Zugriff ändert sich nicht.

Danach kann deine Machine:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, aber nur während der Bearbeitung dieser Aufgabe.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn im Bereich einer Aufgabe mehr als eine Google-Docs-Verbindung besteht, liest und ändert sie eine Datei über eine Verbindung, mit der sie die Datei öffnen und möglicherweise ändern kann.

Sie speichert wie oben beschrieben den Text der Dokumente, die du für sie ausgewählt hast, und der Dokumente, die sie erstellt hat. Den Rest deines Drive durchsucht sie nicht. Kommentare, geteilte Dateien und Vorschläge sieht sie nur in Dokumenten, die sie erstellt hat. Für mehr Zugriff müsste sie auf dein ganzes Drive zugreifen können. Danach fragt sie dich nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke darauf und erlaube beides. Google bittet dich, deiner Machine den Zugriff auf deine Sheets- und Slides-Dateien zu erlauben. Ändern kann sie diese nicht.

Danach liest deine Machine auch eine Google-Sheets- oder Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, aber nur während der Bearbeitung dieser Aufgabe:

- In einem Sheet liest sie zuerst den verlinkten Tab oder die verlinkten Zellen und danach die anderen Tabs, bis zu 2.000 Zellen. Formeln werden mit ihrem Wert angezeigt. Ausgeblendete Tabs werden nur gelesen, wenn auf sie verwiesen oder danach gefragt wird.
- In Slides liest sie den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie gelesen hat, kann sie auch eine Sheet- oder Slides-Datei ändern, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist. Dabei geht sie wie bei einem Dokument vor: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an, und geschrieben wird erst, wenn du **Speichern** drückst.

Google erlaubt ihr nur, die von dir ausgewählten Dateien zu ändern. Beim ersten Mal zeigt die Aufgabe **Zugriff gewähren** an. Drücke darauf, wähle die Datei im Google-Fenster aus, kehre dann zurück und drücke **Speichern**. Das musst du für jede Datei einmal machen.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen unter der letzten Zeile oder ein neuer Tab. Für jede Zelle wird der vorherige und der neue Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe das so angibt.
- In Slides: Text auf einer Folie ersetzen, jeweils vorher und nachher angezeigt, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand inzwischen die Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für jemand anderen zugänglich ist, gelöscht wurde oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Andere Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird das Konto als Google Docs angezeigt. Sie kann dort auch ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Sie liest auch eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, sofern dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google niemals nach weiteren Berechtigungen und ändert diese Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere die Google Sheets API oder Slides API im eigenen Google-Projekt dieses Kontos.

## Arbeit oder privat

Wie bei E-Mails richtet sie sich nach der Kennzeichnung Arbeit oder Privat ihrer Verbindung. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen niemals dorthin.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach liest sie keine Dokumente mehr. Bereits übernommene Inhalte bleiben erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
