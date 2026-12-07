---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: cf10ef848664125c
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien in OneDrive, auf einer gehosteten Machine und auf deinem eigenen Computer. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Gelesen werden:

- Kommentare und Antworten in deinen Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.

Die erste Synchronisierung reicht 7 Tage zurück. Jeder Eintrag verknüpft die betreffenden Personen und Projekte in deinem [Graph](graph.md). Ein Kommentar, der deine Aufmerksamkeit braucht, wird zu einer Aufgabe.

## Dateien, die andere mit dir teilen

Microsoft zeigt diese ab November 2026 nicht mehr an. Freigaben und Erwähnungen in Dateien anderer erreichen deine Machine dann nur noch über E-Mails von Microsoft selbst. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine Aufgabe daraus öffnet die E-Mail, und die Schaltfläche darin öffnet die Datei. Eine Freigabe oder Erwähnung ohne E-Mail wird nicht erkannt.

## Was die Machine kann

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine nur dieses Dokument und nur, während sie die Aufgabe bearbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und gibt dir den Link. Sie durchsucht keine SharePoint-Websites und keine Dateien, die andere mit dir teilen. Den Text in einem eingescannten PDF kann sie nicht lesen.

Sie kann eine Antwort auf einen Kommentar entwerfen. Word bietet keine Möglichkeit, Antworten von außerhalb zu posten. Deshalb kopierst du den Entwurf in Word.

Ohne dein OK nimmt sie niemals einen Vorschlag an, löst einen Kommentar auf, teilt eine Datei oder ändert ein Dokument.

Wenn du sie nur zum Erledigen von Aufgaben verwenden willst, deaktiviere unter **Details** die Option **Kommentare und geteilte Beiträge lesen**. Dann findet und liest sie nur die Dateien, die deine Aufgaben benötigen, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument schreiben oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Sie erstellt ein neues Dokument sofort, wenn die Aufgabe oder ein Skill eines anfordert. Das Dokument ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe erscheint **Dokument öffnen**. Das Teilen des Dokuments oder das Senden des Links wartet auf dein OK.
- Eine Änderung an einem bestehenden Dokument bereitet sie nur vor. Drücke **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, um die du im Chat der Aufgabe bittest, setzt sie sofort um.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn es inzwischen jemand geändert hat, wird nichts geschrieben und die Aufgabe sagt dir Bescheid. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung laut vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument nicht erstellt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, damit du es noch einmal versuchen kannst.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungen und nummerierte Listen, einen Seitenumbruch und Abstand nach Absätzen. Ein neues Google-Dokument erhält diesen Abstand automatisch. **Änderungen prüfen** zeigt jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Arbeitsaufgabe wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Computer kann auch ein für Gmail verbundenes Google-Konto mit Drive-Zugriff neue Google Docs erstellen. Wenn kein Konto dafür infrage kommt, sagt die Aufgabe dir, was du für Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit dem Link dazu, bleibt die Aufgabe offen und entwirft diesen Schritt für dein OK.

Bearbeitungszugriff wird beim Verbinden eingerichtet. Bei einer älteren Verbindung, die nur lesen kann, wird unter **Verbindungen** **Bearbeiten erlauben** angezeigt. Drücke die Schaltfläche einmal und bestätige.

## Welche Berechtigungen angefragt werden

Microsoft bittet dich um ein einziges OK: zum Lesen und Ändern deiner Dateien, einschließlich der Dateien, die andere mit dir teilen. Jede Änderung wartet weiterhin auf dein OK in der jeweiligen Aufgabe. Der Zugriff auf deine E-Mails und deinen Kalender ändert sich nicht.

Wenn du diese Berechtigung später widerrufst, zeigt Microsoft OneDrive unter **Verbindungen** den Hinweis **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbindung herstellen

Auf einer gehosteten Machine oder auf deinem eigenen Computer, der mit deinem Konto gekoppelt ist:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive** aus.
- Drücke **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht erlaubt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** drückst und Microsoft das Bearbeiten nicht zulässt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs** aus. Google bittet dich darum, deiner Machine das Anzeigen und Bearbeiten der Dokumente zu erlauben, auf die du sie verweist, sowie das Erstellen neuer Dokumente. Gmail muss nicht verbunden sein, und dein Gmail-Zugriff ändert sich nicht.

Deine Machine kann dann:

- Ein Google-Dokument lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, und zwar nur, während sie die Aufgabe bearbeitet.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn für den Bereich einer Aufgabe mehr als eine Google-Docs-Verbindung besteht, liest und ändert deine Machine eine Datei über eine Verbindung, die sie öffnen und möglicherweise ändern kann.

Sie durchsucht dein Drive nicht. Kommentare, Freigaben und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Für mehr Zugriff müsste sie dein gesamtes Drive einsehen können. Danach fragt sie nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, drücke die Schaltfläche und erlaube beides. Google bittet dich darum, deiner Machine den Zugriff auf deine Sheets- und Slides-Dateien zu erlauben. Ändern kann sie diese nicht.

Deine Machine liest dann auch eine Google-Sheets- oder Slides-Datei, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, und zwar nur, während sie die Aufgabe bearbeitet:

- In einer Tabelle liest sie zuerst den verlinkten Tab oder die verknüpften Zellen, dann die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs liest sie nur, wenn auf sie verwiesen oder danach gefragt wird.
- In Präsentationen liest sie den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme werden nicht gelesen.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, kann sie auch eine in einer Aufgabe verlinkte oder in den Chat eingefügte Sheets- oder Slides-Datei ändern. Das funktioniert wie bei einem Dokument: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an, und erst wenn du **Speichern** drückst, wird etwas geschrieben.

Google erlaubt ihr, nur die Dateien zu ändern, die du für sie auswählst. Beim ersten Mal zeigt die Aufgabe **Zugriff gewähren** an. Drücke darauf, wähle die Datei im Google-Fenster aus, gehe dann zurück und drücke **Speichern**. Das musst du für jede Datei einmal tun.

- In einer Tabelle kann sie neue Zellwerte in einem Tab eintragen, Zeilen unter der letzten Zeile hinzufügen oder einen neuen Tab erstellen. Für jede Zelle wird der vorherige und der neue Wert angezeigt. Werte werden als Text eingetragen. Eine Formel wird nur dann als Formel eingetragen, wenn die Aufgabe das angibt.
- In Präsentationen kann sie Text auf einer einzelnen Folie ersetzen und den vorherigen und neuen Text anzeigen oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn inzwischen jemand die betreffenden Zellen oder Folien geändert hat, wird nichts geschrieben und die Aufgabe sagt dir Bescheid.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei nenne im Chat den Tab, die Zellen oder die Folien, die du meinst. Wenn eine Datei nur für eine andere Person zugänglich, gelöscht oder eine Excel- oder PowerPoint-Datei ist, sagt die Aufgabe dir Bescheid. Ein Google-Drive-Link funktioniert genauso, wenn er zu einer Google-Docs-, Sheets- oder Slides-Datei führt.

## Google Docs auf deinem eigenen Computer

Auf deinem eigenen Computer kann deine Machine ein neues Google-Dokument in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Deine anderen Google Docs und deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird das Konto als Google Docs angezeigt. Deine Machine kann dort auch ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Sie liest außerdem eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt ist, wenn dieses Google-Konto bereits Zugriff auf Drive, Sheets oder Slides hat. Sie fragt Google niemals nach weiteren Berechtigungen und ändert diese Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere in deinem eigenen Google-Projekt für dieses Konto die Google Sheets API oder die Google Slides API.

## Arbeit oder privat

Wie bei E-Mails richtet sie sich nach der Kennzeichnung Arbeit oder Privat der Verbindung. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen niemals dorthin.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Danach liest die Verbindung keine Dateien mehr. Was sie bereits eingelesen hat, bleibt erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
