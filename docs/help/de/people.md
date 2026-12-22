---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf. Außerdem erfährst du, wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 39bca55947d5458d
---
Alle, mit denen du Kontakt hast, zuerst die engsten. Sie stammen aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ fügst du jemanden hinzu. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter. Siehe [Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*. Siehe [Suche](graph.md#search).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Ladens) zählt für die Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

Jemand wird aufgeführt, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und wird zu „Personen“ hinzugefügt, sobald der Name bekannt ist. Der Name eines Dienstes (LinkedIn, Slack) wird nie als Personenname verwendet.

## Die Seite einer Person

Der Link oben führt zurück zu der Stelle, von der aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder **Personen**, wenn du die Seite über die Personenliste geöffnet hast. Das funktioniert auf Computer und Handy gleich.

Oben stehen das Foto, der Name, die Position, die Organisation und der Ort der Person sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Ältere Kontakte werden mit Datum angezeigt. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du). Siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Familie oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Entwurf für eine Einladung erstellen. Auf dem Handy steht die Schaltfläche zum Einladen unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen die Person gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats werden automatisch derselben Person zugeordnet, wenn klar ist, dass es sich um eine Person handelt, zum Beispiel bei einer geschäftlichen E-Mail-Adresse mit der privaten Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und Firmenname oder Nachname übereinstimmen.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert sie neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Jede Zeile wird vorher überprüft. Normalerweise passiert das einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Anfrage zurückgezogen wird.

Vage Aussagen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle. Nachrichten von einem Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung nach deinen Vorstellungen formulieren. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** überlässt du die Formulierung wieder The Machine.

Vorbereitungen für Meetings verwenden die Zusammenfassung, aber nur die Zeilen, die zu diesem To-do gehören (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt auch die übrigen. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Meetings mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph des Teams ist nur sichtbar, was deine Freigabeeinstellungen erlauben. Auf einer Seite blendet **Team** über dem Verlauf ein, was deine Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst. Du kannst ihn im Verlauf, in der Suche, im Posteingang oder über ein To-do öffnen. Unten befindet sich das Eingabefeld. Eine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread, wobei die neueste Nachricht geöffnet ist. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, und **An** und **Betreff** sind bereits ausgefüllt.

Oben wird der Betreff des E-Mail-Threads groß angezeigt. Jede Nachricht erscheint als Karte, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um die übrigen zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe in der Kopfzeile eines Chats oder einer E-Mail auf den Namen, das Foto oder einen freien Bereich, um **Infos zur Unterhaltung** zu öffnen. Du findest die Option auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnen sie sich als eigener Bildschirm. Scrolle nach unten, um die späteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal, außerdem **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den Infos zurück, die du geöffnet hattest.

Bei Gruppen, Kanälen oder E-Mails an mehrere Personen wird oben der Name der Gruppe angezeigt (ein Slack-Kanal als #name). WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung werden zuerst die Personen aufgeführt, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst auflistet, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie genauso zu öffnen. Auf großen Bildschirmen bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht der Grund in einer Zeile unten.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) ins Eingabefeld, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Deine Nachricht erscheint unten, sobald du **Senden** drückst.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang befinden sich der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie dann nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet wurde, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, auf einen Namen in einer E-Mail-Kopfzeile oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn es ein Profil gibt, öffnet es sich im Graph. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Wenn es kein Profil gibt, öffnet der Name ein Menü, das, falls vorhanden, die Adresse oder Telefonnummer der Person anzeigt. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du bei markiertem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn die Unterhaltung nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person neben dem App-Symbol, darunter der Name der Person und die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Unten kannst du Text eingeben. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest, während etwas Neues eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy öffnet sich eine Nachricht als eigener Bildschirm. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dabei in deinem Text. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehr als eine Adresse hast. Der Pfeil neben **An** zeigt Bcc und den Betreff an. Tippe auf einen Namen, um die Adresse zu sehen, oder auf ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter deinem Text hinter **•••**.

Auf einem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar und dein Foto erscheint daneben. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**, wodurch die Antwort im ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. Ein paar Sekunden lang kannst du ihn mit **Rückgängig** wiederherstellen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke die Büroklammer. Sie befindet sich im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat rückt sie beim Tippen zur Seite. Dateien können über WhatsApp, Intercom und E-Mail gesendet werden. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Mit × kannst du sie entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text erscheint darunter. Eine E-Mail oder eine Intercom-Antwort kann bis zu fünf Dateien enthalten und benötigt Text.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um ihn an jemand anderen zu senden. Die Nachricht wird als neue E-Mail und nicht im Thread versendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Entferne einen Anhang mit ×.

Drücke auf den Zauberstab (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf „Senden“ drückst. Das Menü **⋮** oben rechts enthält **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang ist. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der die Unterhaltung stammt.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung zurück und deine Leseposition bleibt erhalten.

Sobald du auf die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [zu stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Sendevorgang steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App selbst sie synchronisiert hat.

Wenn du die Unterhaltung über ein [To-do](cards.md) öffnest, zählt die gesendete Antwort für dieses To-do. Eine Erinnerungsnachricht verschiebt es zurück zu **Wartet auf andere**. Wenn deine Machine prüfen muss, was die Antwort bewirkt hat, zeigt das To-do an, dass die Antwort gesendet wurde und geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange gestellt werden konnte, wartet sie in einem To-do. Von dort kannst du sie senden.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Meetings, Benachrichtigungen und von Teammitgliedern geteilte Nachrichten bieten diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich zur Familie oder zu Freunden gehören (zum Beispiel deine Frau oder dein Vater), als Privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, zeigt das Formular sie zuerst an, damit du stattdessen deren Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt auch ohne Nachrichten erhalten. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, die Position, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir und die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** lässt alles unverändert.

Auf einem Computer endet ein langer Name in der Kopfzeile der Bearbeitung mit Auslassungspunkten, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei den Zeilen für Telefonnummern und E-Mail-Adressen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link, falls vorhanden, den öffentlichen Handle der Person an. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Angaben der Person erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Vor dem Speichern kannst du das Foto zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn es sich bei zwei Personen möglicherweise um dieselbe Person handelt, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Personen“ steht, wie viele mögliche doppelte Einträge es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst der Person eine Rolle zuweisen.

Ein Name allein reicht über zwei Domains nie aus, weil jeder einen Namen eingeben kann. Zwei Adressen auf verschiedenen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn etwas anderes sie verbindet, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem bloßen Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht deine ist, deinen Namen verwendet, wird nie zum Zusammenführen vorgeschlagen. Füge deine anderen Adressen stattdessen unter Einstellungen, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn nur der Vorname auf verschiedenen Domains übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting aus einem Chat übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als mögliche Übereinstimmung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alles, was deine Machine über sie weiß, entfernt: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, weder durch einen Import noch durch eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist sie die einzige Adresse, warnt dich das Sendefenster. Du kannst trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach 3 vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die Adresse weiterhin als unzustellbar markiert. Der Bericht erscheint nicht im Posteingang und erstellt weder ein To-do noch eine Benachrichtigung.

Wenn du derselben Person über dasselbe Postfach an zwei Adressen geschrieben hast und eine davon unzustellbar ist, verwendet eine Nachfassnachricht die funktionierende Adresse und ihren E-Mail-Thread. Auch wenn „Personen“ die Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse du verwenden solltest](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, ähnlich wie [Organisationsdetails](organization-data.md). Auf einer gehosteten Machine werden dafür nur der Name und die Firmendomain abgefragt. Für Fotos erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen**, im Bereich „Sicherheit“, mit **Arbeitskontakte nachschlagen** deaktivieren.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Damit werden auch das Lesen von Websites vor einem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Angaben zu einer Person findet, werden auf ihrer Seite außerdem der Infotext, die Dauer in der aktuellen Position und die beiden vorherigen Positionen angezeigt. Auch die Vorbereitungen lesen diese Angaben. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden durch Angaben ergänzt, die bereits gelesen wurden: Position, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto von LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kollegen in deiner Organisation und deinen Outlook-Kontakten hinzu, ebenso wie die Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: pro Dienst bis zu 50 Nachschlagevorgänge pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilbild einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos mit einem geteilten Personeneintrag geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Du kannst sie unter **Einstellungen**, im Bereich „Konto“, ändern. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Deine Rolle für die Person

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die die Rolle beschreiben, zum Beispiel eine Berufsbezeichnung. Wenn jemand sagt, er sei dein Steuerberater oder Kunde, reicht das nicht. Es braucht auch Belege von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Falsch? Mit **Bearbeiten** auf der Seite der Person oder **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Bearbeitungen helfen der Machine dazuzulernen.

## Was die Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ stehen allgemeine Fakten. Mit **Hinzufügen** kannst du in deinen eigenen Worten einen weiteren Fakt hinzufügen. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** wird er wieder zu einem allgemeinen Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Angaben, die deine Machine geändert oder neu gelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie mit **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu. Bei einem Projekt übergibt **Kümmere dich darum** das ganze Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
