---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie das Hinzufügen, Bearbeiten, Zusammenführen und Löschen von Personen.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 3908f68c3b8eb6cb
---
Alle, mit denen du in Kontakt bist, zuerst die, die dir am nächsten stehen, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsam genutzter Posteingang (info@, Kundenservice, der Name eines Geschäfts) zählt zu seiner Organisation, nicht als Person, auch wenn du dorthin schreibst.

Jemand wird aufgeführt, sobald sein Name auftaucht. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und wird zu Personen hinzugefügt, sobald der Name bekannt ist. Der Name eines Dienstes wie LinkedIn oder Slack wird nie als dessen Name verwendet.

## Die Seite einer Person

Der Link oben führt zurück zu der Stelle, von der aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender** oder **Personen** aus der Personenliste. Am Computer und auf dem Handy ist das gleich.

Oben stehen das Foto, der Name, die Berufsbezeichnung, die Organisation und der Ort der Person sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Ältere Kontakte werden als Datum angezeigt. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine davon, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** steht hier, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy steht die Einladungsschaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, die der Kontakt besitzt oder zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: weitere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen die Person gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine Arbeitsadresse mit ihrer persönlichen Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung wieder erscheint, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: Was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung bei Neuigkeiten um. Das geschieht nur für Personen, mit denen du wirklich in Kontakt bist, und jede Zeile wird vorher geprüft. Normalerweise einmal am Tag, bei Änderungen an einer Sache mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Bitte zurückgenommen wird.

Eine ungenaue Zeile wird weggelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zur Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Bei Neuigkeiten zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung an The Machine zurück.

Bei der Vorbereitung auf Besprechungen werden nur die Zeilen von der entsprechenden Aufgaben-Seite verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Besprechungen stehen ganz oben unter **Demnächst**, die nächste zuerst. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einer Besprechung siehst du, wer dabei war, jede Person nur einmal. Besprechungen mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Team-Graph werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Auf einer Seite kannst du über **Team** oberhalb des Verlaufs Inhalte sehen, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt aus dem Verlauf, der Suche, dem Posteingang oder einer Aufgabe als Chat geöffnet. Unten befindet sich das Eingabefeld. Eine Chatantwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht offen. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, und **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff oben groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **Weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopf auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy erscheinen sie auf einem eigenen Bildschirm. Scrolle nach unten, um die folgenden Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse, den Kanal, **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Unterhaltung, bei einem Slack-Kanal etwa #name. WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung stehen zuerst die Personen, von denen Nachrichten eingegangen sind, neueste zuerst, danach die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links, und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht der Grund unten.

Tippe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um in der Unterhaltung zu schreiben, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nach dem Drücken von **Senden** erscheint deine Nachricht unten.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar. Du findest sie dann nicht im Menü **⋮**. In einem eigenen Fenster ist **Infos zur Unterhaltung** weiterhin im Menü verfügbar.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, zeigen der Posteingang, der Unterhaltungs-Kopf und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, auf einen Namen im E-Mail-Kopf oder in **Infos zur Unterhaltung** oder auf eine von The Machine erkannte @Erwähnung. Wenn ein Profil vorhanden ist, öffnet es sich im Graph. Kehre zurück, um dort weiterzulesen, wo du aufgehört hast.

Wenn kein Profil vorhanden ist, öffnet sich beim Klick auf den Namen ein Menü, das, sofern verfügbar, die Adresse oder Telefonnummer enthält. **Nachricht** öffnet eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. **Neue Aufgabe** erstellt eine Aufgabe mit dem Namen der Person. Wenn du auf dem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Esc, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, der Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Mit dem Symbol vor den Namen kannst du zwischen den drei Optionen wechseln. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang kannst du zwischen Antworten, Allen antworten und Weiterleiten wechseln. Außerdem gibt es **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol kannst du ihn verwerfen. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** aufheben.

Auf dem Handy oder nach **In eigenem Fenster öffnen** bleiben der Betreff und die ersten Wörter der beantworteten E-Mail über deinem Text sichtbar. Tippe darauf, um die ganze E-Mail zu lesen. Über den Zurück-Pfeil kehrst du zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Im Chat wird sie ausgeblendet, während du schreibst. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. In anderen Chats kannst du nur Text senden. Jede Datei wird über dem Feld angezeigt. Mit × kannst du sie entfernen.

Bei WhatsApp ist eine Datei pro Nachricht möglich. Dein Text wird darunter eingefügt. Eine E-Mail- oder Intercom-Antwort kann bis zu fünf Dateien enthalten und muss Text enthalten.

Drücke unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Über × kannst du einen Anhang entfernen.

Drücke auf das Funkeln (**Entwurf für mich erstellen**), um einen Entwurf erstellen zu lassen, den du bearbeiten kannst. Erst wenn du auf Senden drückst, wird etwas verschickt. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang ist. Dadurch wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung und deiner Leseposition zurück.

Direkt nach dem Drücken der Schaltfläche steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet, und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand [anzuhalten](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung sichtbar, auch bevor die App selbst synchronisiert ist.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Bei einer Erinnerung wechselt sie zurück zu **Wartet auf andere**. Wenn deine Machine lesen muss, was die Antwort bewirkt hat, zeigt die Aufgabe an, dass die Antwort gesendet wurde und geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um den Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange gestellt werden konnte, wartet sie in einer Aufgabe darauf, dass du sie von dort sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Besprechungen, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgeführt, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls zählen deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel eine Ehefrau oder ein Vater), als private Kontakte, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es bereits eine ähnliche Person in deinem Graph gibt, zeigt das Formular sie zuerst an. So kannst du stattdessen die bestehende Person öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn noch keine Nachrichten vorhanden sind. Ihre erste Nachricht wird der Person zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich sowie die Auswahl zwischen Arbeit und Privat ändern. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen. **Abbrechen** verwirft sie.

Am Computer endet ein langer Name in der Kopfzeile der Bearbeitungsansicht mit Auslassungspunkten, wenn er nicht vollständig hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu sehen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Neben den Telefon- und E-Mail-Zeilen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link, falls verfügbar, den öffentlichen Handle der Person. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden, und ebenso bei **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Vor dem Speichern kannst du das Foto zuschneiden: Ziehe es im Kreis an die richtige Stelle und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz bei dem Paar angezeigt. Anschließend verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald keine offenen Fragen mehr vorhanden sind.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name allein reicht bei unterschiedlichen Domains nie aus, da jeder einen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn noch etwas anderes auf dieselbe Person hindeutet, zum Beispiel gemeinsame Kontakte oder ein kleines Projekt. Bei nur einem Vornamen („Sam“ und „Sam Lee“) braucht es weitere Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand mit deinem Namen, aber einer Adresse, die nicht dir gehört, wird nie als Übereinstimmung vorgeschlagen. Füge deine anderen Adressen stattdessen unter **Einstellungen**, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit dem Namen aus einer Besprechung übereinstimmt, die aus einem Chat erstellt wurde, oder die Adresse einer Person gehört, die du bereits kanntest, und nur die Person im Chat behauptet, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur ein Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden dir zur Prüfung vorgeschlagen.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯, wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Die Person wird auch durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse nicht wieder hinzugefügt. Der Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nicht an diese Adresse gesendet, wenn eine andere Adresse bekannt ist. Ist es die einzige Adresse, warnt dich der Senden-Dialog. Du kannst die Nachricht trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn innerhalb einer Woche drei vorübergehende Fehler auftreten. Der Status wird zurückgesetzt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an diese Adresse zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die Adresse weiterhin als unzustellbar erfasst. Der Bericht bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person von demselben Postfach aus an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird für eine Nachfassnachricht die funktionierende Adresse samt E-Mail-Thread verwendet.
Auch wenn „Personen“ die Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse du verwenden solltest](follow-ups.md).

## Berufsbezeichnung und Foto

Personen mit einer Firmenadresse erhalten eine Berufsbezeichnung, ein Foto, LinkedIn-Profil und eine Stadt. Diese Informationen werden wie [Organisationsdetails](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur der Name und die Domain des Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash der Arbeitsadresse, niemals die Adresse selbst. Deaktiviere diese Funktion unter **Einstellungen**, im Bereich „Sicherheit“: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor dem ersten Treffen](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Lesen von Websites vor dem ersten Treffen und die Websuche (siehe [Vorbereitung auf deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden werden, zeigt die Seite außerdem den Infotext der Person, den Beginn ihrer aktuellen Rolle und die beiden vorherigen Rollen. Auch die Vorbereitungen berücksichtigen diese Informationen. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden um Informationen ergänzt, die sie bereits gelesen haben: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto von LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn der Dienst selbst eines hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt die Fotos von Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie die Berufsbezeichnungen und Firmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 Abfragen pro Tag und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilfoto einer Person hinzu, für die noch kein Foto vorhanden ist ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem geteilten Personeneintrag übertragen. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer dir und nie einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ werden deine Adressen samt Quelle aufgeführt. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deine Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Deine Rolle für andere

Rollen, die deine Machine in Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, an denen die Rolle zu erkennen ist, zum Beispiel eine Berufsbezeichnung. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch Informationen von dir, etwa deine eigenen Nachrichten oder Besprechungen mit der Person. Es wird nicht erst auf deine Bestätigung gewartet. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

Auch in der Suche und im Chat kannst du Personen anhand ihrer Rolle finden: Frag zum Beispiel „Was wollte mein Buchhalter?“ Wenn noch niemand diese Rolle hat, fragt die Suche, um wen es geht. Deine Auswahl wird hier gespeichert. Siehe [Eine Frage stellen](keyboard.md#ask-a-question).

## Was über eine Person bekannt ist

Informationen über die Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** werden allgemeine Informationen gespeichert. Mit **Hinzufügen** kannst du weitere Informationen in deinen eigenen Worten festhalten. Jede Information hat ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über diese Person** wird sie wieder zu einer allgemeinen Information unter **Lernen**, **Fakten**.
- **Entfernen** löscht sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen** werden direkt über dem Verlauf einer Person, Organisation oder eines Projekts die Änderungen und neuen Erkenntnisse deiner Machine aufgeführt: eine Rolle, der Arbeitsort, die Beziehung zwischen zwei Personen, eine Information oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Informationen deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen. Bei einem Projekt übergibt **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
