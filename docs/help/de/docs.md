---
title: Microsoft OneDrive
area: connections
summary: Kommentare, Erwähnungen und nachverfolgte Änderungen in deinen Word-Dateien auf OneDrive. Neue Dokumente und Änderungen warten auf dein OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 0ecdab9852476639
---
## Was gelesen wird

**Microsoft OneDrive** liest deine Word-Dateien auf OneDrive, auf einer gehosteten Machine und auf deinem eigenen Rechner. Outlook muss nicht verbunden sein. Informationen zu Google Docs findest du weiter unten. Es liefert:

- Kommentare und Antworten auf deine Word-Dateien sowie Kommentare, in denen du erwähnt wirst.
- Nachverfolgte Änderungen in deinen Word-Dateien.

Beim ersten Abgleich werden die letzten 7 Tage berücksichtigt. Jeder Eintrag ist mit Personen und Projekten in deinem [Graph](graph.md) verknüpft. Aus einem Kommentar, bei dem du handeln musst, wird eine Aufgabe.

## Dateien, die andere mit dir teilen

Microsoft zeigt diese Dateien ab November 2026 nicht mehr an. Freigaben und Erwähnungen in Dateien anderer erreichen deine Machine dann nur noch über Microsoft-eigene E-Mails. Verbinde auch [Outlook](microsoft.md) und lass diese E-Mails aktiviert. Eine Aufgabe daraus öffnet die E-Mail. Über die Schaltfläche in der E-Mail öffnest du die Datei. Freigaben und Erwähnungen ohne E-Mail werden nicht erkannt.

## Was die Machine tun kann

Wenn eine Aufgabe den Text eines Dokuments benötigt, liest deine Machine dieses Dokument, aber nur, während sie die Aufgabe bearbeitet. Sie kann Word-, PDF- und Textdateien lesen.

Außerdem sucht sie in deinem eigenen OneDrive nach Dateien aller Art und gibt dir den Link dazu. SharePoint-Websites und Dateien, die andere mit dir geteilt haben, durchsucht sie nicht. Den Text eines gescannten PDFs kann sie nicht lesen.

Sie kann einen Antwortentwurf auf einen Kommentar erstellen. Da Word keine Möglichkeit bietet, Antworten von außerhalb zu posten, kopierst du den Entwurf in Word.

Sie nimmt niemals einen Vorschlag an, löst einen Kommentar auf, teilt eine Datei oder ändert ein Dokument ohne dein OK.

Wenn du sie nur zum Erledigen von Aufgaben verwenden möchtest, deaktiviere **Liefert Signale** unter **Details**. Dann findet und liest sie nur die Dateien, die für deine Aufgaben benötigt werden, und erstellt neue Dateien.

## Dokumente erstellen und bearbeiten

Deine Machine kann ein neues Dokument erstellen oder ein Dokument ändern, um das es in einer Aufgabe geht:

- Ein neues Dokument erstellt sie sofort, wenn die Aufgabe oder ein Skill danach fragt. Es ist privat und wird in deinem eigenen OneDrive oder Google Drive gespeichert. In der Aufgabe erscheint **Dokument öffnen**. Das Dokument zu teilen oder seinen Link zu senden, wartet auf dein OK.
- Änderungen an einem vorhandenen Dokument bereitet sie nur vor. Wähle **Änderungen prüfen**, um jeden Absatz vorher und nachher zu sehen, und dann **Speichern**. Eine Änderung, die du im Chat der Aufgabe anfragst, führt sie sofort aus.
- Sie schreibt nur in das Dokument, so wie du es gesehen hast. Wenn jemand es inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin. Bitte um einen neuen Entwurf.
- In Talk liest sie die gesamte Änderung vor und wartet auf ein eindeutiges Ja.
- Wenn Microsoft oder Google ein neues Dokument nicht zulässt, erklärt die Aufgabe warum und zeigt **Prüfen und erstellen** an, um es erneut zu versuchen.

Sie kann Text ersetzen und Text, Absätze und Überschriften hinzufügen. In Google Docs kann sie außerdem formatieren: fett, kursiv, unterstrichen, Links, Überschriften, Aufzählungs- und nummerierte Listen, Seitenumbrüche sowie Abstände nach Absätzen. Bei einem neuen Google Doc wird dieser Abstand automatisch eingefügt. **Änderungen prüfen** zeigt jede einzelne Änderung.

Wenn sie Text für die Seite einer anderen Person schreibt, zum Beispiel einen Eintrag in deren Liste oder Artikel, liest sie zuerst die vorhandenen Einträge und orientiert sich an deren Überschriften, Abschnitten, Länge und Ton. Tabellen kann sie nicht erstellen. Bilder, nachverfolgte Änderungen und Felder bleiben unverändert.

Das Dokument einer Arbeitsaufgabe wird im Konto des Unternehmens gespeichert, niemals in einem privaten Konto. Auf deinem eigenen Rechner kann ein Google-Konto, das für Gmail verbunden ist und Zugriff auf Drive hat, ebenfalls neue Google Docs erstellen. Wenn kein Konto passt, sagt dir die Aufgabe, was du für die Arbeit verbinden musst: Microsoft OneDrive oder Google Docs, sofern deine Machine es verwenden kann.

Wenn das Dokument nicht der letzte Schritt ist, zum Beispiel bei einer Antwort mit einem Link darauf, bleibt die Aufgabe offen und erstellt einen Entwurf für diesen Schritt, der auf dein OK wartet.

Die Bearbeitungsfunktion ist beim Verbinden enthalten. Bei einer älteren Verbindung, die nur lesen kann, erscheint **Bearbeiten erlauben** unter **Verbindungen**. Wähle die Option einmal aus und bestätige.

## Worum du gebeten wirst

Microsoft bittet dich um ein einziges OK: zum Lesen und Ändern deiner Dateien, auch der Dateien, die mit dir geteilt wurden. Jede Änderung wartet weiterhin in der jeweiligen Aufgabe auf dein OK. Dein Zugriff auf E-Mails und Kalender ändert sich nicht.

Wenn du dieses OK später zurückziehst, zeigt Microsoft OneDrive unter **Verbindungen** den Status **Wartet auf dein OK, um Dokumente zu lesen** an.

## Verbindung herstellen

Auf einer gehosteten Machine oder auf deinem eigenen, mit deinem Konto gekoppelten Rechner:

- Öffne **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Microsoft OneDrive**.
- Wähle **Mit Microsoft anmelden** und erlaube das Lesen und Bearbeiten deiner Dateien.

Wenn Microsoft das Lesen nicht zulässt, wird die Verbindung nicht hinzugefügt. Wenn du **Bearbeiten erlauben** auswählst und Microsoft das Bearbeiten nicht zulässt, wird dir das mitgeteilt.

## Google Docs

Öffne auf einer gehosteten Machine **Verbindungen**, dann **Dokumente und Dateien**, und wähle **Google Docs**. Google bittet dich, deiner Machine zu erlauben, die Dokumente anzusehen, auf die du verweist, sie zu bearbeiten und neue zu erstellen. Gmail muss nicht verbunden sein, und dein Gmail-Zugriff ändert sich nicht.

Deine Machine kann dann:

- Ein Google Doc lesen, das in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, aber nur, während sie die Aufgabe bearbeitet.
- Änderungen an diesem Dokument vorbereiten. Jede Änderung wartet wie oben beschrieben auf dein OK.
- Neue private Dokumente in deinem Google Drive erstellen.

Wenn es im Bereich einer Aufgabe mehrere Google-Docs-Verbindungen gibt, liest und ändert sie eine Datei über eine Verbindung, die sie öffnen und möglicherweise ändern kann.

Sie durchsucht dein Drive nicht. Kommentare, Freigaben und Vorschläge sieht sie nur in Dokumenten, die sie selbst erstellt hat. Für mehr Zugriff müsste sie Zugriff auf dein gesamtes Drive erhalten. Darum bittet sie nicht.

## Google Sheets und Slides

Wenn unter **Verbindungen** bei Google Docs **Zugriff auf Sheets und Slides erlauben** angezeigt wird, wähle die Option aus und erlaube beides. Google bittet dich, deiner Machine zu erlauben, deine Sheets- und Slides-Dateien anzusehen. Ändern kann sie sie nicht.

Deine Machine kann dann auch eine Google-Sheets- oder Slides-Datei lesen, die in den Nachrichten einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, aber nur, während sie die Aufgabe bearbeitet:

- Bei einem Sheet liest sie zuerst den verlinkten Tab oder die verlinkten Zellen, danach die anderen Tabs, bis zu 2.000 Zellen. Eine Formel wird als ihr Wert angezeigt. Ausgeblendete Tabs liest sie nur, wenn auf sie verwiesen oder danach gefragt wird.
- Bei Slides liest sie den Text und die Sprechernotizen der Reihe nach. Bilder und Diagramme liest sie nicht.

### Sheets und Slides bearbeiten

Sobald deine Machine sie lesen kann, wird in Google Docs möglicherweise auch **Bearbeiten von Sheets und Slides erlauben** angezeigt. Wähle die Option aus und erlaube beides. Dann kann deine Machine eine Sheet- oder Slides-Datei ändern, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde. Dabei geht sie wie bei einem Dokument vor: Sie bereitet die Änderung nur vor, **Änderungen prüfen** zeigt sie an und nichts wird geschrieben, bevor du **Speichern** auswählst.

- In einem Sheet: neue Zellwerte in einem Tab, Zeilen, die unter der letzten Zeile hinzugefügt werden, oder ein neuer Tab. Für jede Zelle werden der vorherige und der neue Wert angezeigt. Werte werden als Text eingefügt. Eine Formel wird nur dann als Formel eingefügt, wenn die Aufgabe es vorgibt.
- In Slides: Text auf einer Folie ersetzen, mit Vorher- und Nachher-Ansicht, oder eine neue Folie mit Titel und Text erstellen.
- Sie schreibt nur in die Datei, so wie du sie gesehen hast. Wenn jemand die Zellen oder Folien inzwischen geändert hat, wird nichts geschrieben und die Aufgabe weist dich darauf hin.

Formatierungen, Diagramme, Bilder sowie Excel- und PowerPoint-Dateien bleiben unverändert.

Bei einer großen Datei gib im Chat an, welchen Tab, welche Zellen oder welche Folien du meinst. Wenn eine Datei nur für eine andere Person zugänglich ist, gelöscht wurde oder eine Excel- oder PowerPoint-Datei ist, weist dich die Aufgabe darauf hin. Ein Google-Drive-Link funktioniert genauso, wenn er auf eine Google-Docs-, Sheets- oder Slides-Datei verweist.

## Google Docs auf deinem eigenen Rechner

Auf deinem eigenen Rechner kann deine Machine ein neues Google Doc in einem dort angemeldeten Gmail-Konto erstellen, das bereits Zugriff auf Drive hat. Andere Google Docs oder deren Kommentare liest sie nicht. Unter **Dokumente und Dateien** wird die Verbindung als Google Docs für dieses Konto angezeigt. Sie kann dort auch ein Dokument ändern, das sie für eine Aufgabe erstellt hat.

Sie liest auch eine Google-Sheets- oder Slides-Datei, die in einer Aufgabe verlinkt oder in ihren Chat eingefügt wurde, wenn diese Google-Anmeldung bereits Zugriff auf Drive, Sheets oder Slides hat. Google bittet sie niemals um mehr Zugriff, und sie ändert diese Dateien dort nicht. Wenn Google den Zugriff verweigert, aktiviere die Google Sheets API oder die Slides API im eigenen Google-Projekt dieser Anmeldung.

## Arbeit oder privat

Wie bei E-Mails richtet sie sich nach der Kennzeichnung „Arbeit“ oder „Privat“ der Verbindung. Arbeitsdokumente können gemäß deinen [Freigaberegeln](sharing-rules.md) in den Graph deines Teams gelangen. Private Dokumente gelangen niemals dorthin.

## Verbindung entfernen

Öffne **Verbindungen**, dann Microsoft OneDrive oder Google Docs, **Details** und **Trennen**. Die Verbindung liest dann keine Daten mehr. Was sie bereits übernommen hat, bleibt erhalten. Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite, auf der die Anmeldung gespeichert ist.
