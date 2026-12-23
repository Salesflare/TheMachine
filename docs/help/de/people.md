---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und Chronik sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: bcce58e2784dc22c
---
Alle, mit denen du in Kontakt bist, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“ unterhalb der Liste: Mit „Als Person anzeigen“ fügst du jemanden hinzu. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du dorthin schreibst.

Eine Person wird aufgeführt, sobald ihr Name eingeht. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und erscheint unter Personen, sobald der Name eintrifft. Der Name eines Dienstes (LinkedIn, Slack) wird nie als Personenname verwendet.

## Seite einer Person

Der Link oben führt zurück zu dem Bereich, von dem aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder aus der Personenliste zu **Personen**. Am Computer und auf dem Handy ist das gleich.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid ("Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt."). Der letzte Kontakt wird etwa als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegenden Kontakten steht ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, samt Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wird keine Machine gefunden, kannst du über **Zu The Machine einladen** einen Einladungstext entwerfen. Auf dem Handy steht die Einladungsschaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, die der Person gehören oder zuletzt von ihr bearbeitet wurden, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. Über **Slack** öffnest du die Person in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihre **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit ihrer eigenen Adresse in Cc. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt sie neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Jede Zeile wird vorher geprüft. Das passiert normalerweise einmal täglich, bei Änderungen an einer Angelegenheit mit der Person, etwa einer neuen Frist oder einer zurückgezogenen Anfrage, innerhalb weniger Stunden.

Eine vage Aussage wird weggelassen. Gibt es nichts Konkretes zu sagen, gibt es auch keine Zusammenfassung. Jede Zeile führt zur Quelle: Nachrichten vom selben Tag werden mit Datum und Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Bei der Vorbereitung auf Meetings wird sie ebenfalls verwendet, aber nur die Zeilen, die zur jeweiligen Aufgabe gehören (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Chronik

Jede Personen- und Organisationsseite hat eine Chronik, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats auf WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle auswählen. Mit **Mehr anzeigen** lädst du ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das früheste zuerst. **Alle anstehenden zeigen** zeigt den Rest. Bei einem Meeting werden alle Teilnehmenden angezeigt, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Chroniken gehören dir: Im Graph des Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen zulassen. Über **Team** oberhalb der Chronik werden Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Aus der Chronik antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn in der Chronik, über die Suche, im Posteingang oder über eine Aufgabe öffnest. Unten findest du das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht offen. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread verfasst, und **An** und **Betreff** sind bereits ausgefüllt.

Oben steht der Betreff des E-Mail-Threads in großer Schrift. Jede Nachricht erscheint als Karte, die neueste ganz oben. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Von, An, Cc und das Datum zu sehen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Kopf einer Unterhaltung auf den Namen, das Foto oder einen leeren Bereich, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy werden sie auf einer eigenen Seite geöffnet. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die Aufgaben der Unterhaltung (**Erledigte anzeigen**), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil führen zur jeweiligen Seite. Zurück bringt dich zur Unterhaltung und zu den Infos, die du geöffnet hattest.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Unterhaltung, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder das Initial des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) im Eingabefeld, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Deine Nachricht erscheint unten, sobald du auf **Senden** drückst.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im Posteingang mit nebeneinander angezeigten Bereichen stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie dann nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn als Name nur der Teil einer E-Mail-Adresse vor dem @ bekannt ist, zeigen der Posteingang, der Unterhaltungskopf und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Foto über einer Chatnachricht, einen Namen im E-Mail-Kopf oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Geh zurück, um dort weiterzulesen, wo du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Anklicken des Namens ein Menü. Darin findest du, falls vorhanden, die Adresse oder Telefonnummer. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung desselben Kontos, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Drücke die Eingabetaste oder die Leertaste, während der Name ausgewählt ist, um die erste Aktion auszuwählen. Mit Esc schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort zusammen mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person neben dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe ins Feld am unteren Rand. Drücke die Eingabetaste oder die runde Schaltfläche zum Senden, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy erzeugt die Eingabetaste eine neue Zeile. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, tippe auf **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einer eigenen Seite geöffnet. Tippe oben links auf den Zurück-Pfeil oder nutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** werden Bcc und der Betreff angezeigt. Tippe auf einen Namen, um seine Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail unter **•••** stehen unter deinem Text.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit du die Antwort im gesamten Fenster öffnest.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol verwirfst du ihn. Danach kannst du ihn einige Sekunden lang mit **Rückgängig** wiederherstellen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** führt der Zurück-Pfeil zum Thread zurück. Dein Text bleibt als Entwurf am Ende des Threads erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy macht die Kamera daneben ein Foto. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt und lässt sich über das × entfernen.

WhatsApp unterstützt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Bei einer E-Mail oder Intercom-Antwort kannst du bis zu fünf Dateien anhängen und musst etwas Text eingeben.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über das × kannst du einen Anhang entfernen.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster sind **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs findest du im Menü **⋮** auch **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang liegt. Dadurch wird dieselbe Nachricht dort geöffnet. Über die Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit Zurück zur selben Unterhaltung zurück und deine Leseposition bleibt erhalten.

Sobald du auf die Schaltfläche drückst, wird **Wird gesendet…** angezeigt. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [abzubrechen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Sendevorgang wird **Nicht gesendet** angezeigt. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung sichtbar, auch bevor die App selbst sie synchronisiert hat.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Bei einer Erinnerung wechselt sie zurück zu **Wartet auf andere**. Wenn deine Machine lesen muss, was die Antwort bewirkt hat, zeigt die Aufgabe an, dass die Antwort gesendet wurde und überprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Konnte eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht zum Senden vorgemerkt werden konnte, bleibt sie in einer Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Für Meetings, Benachrichtigungen und geteilte Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls zählen deine Familie und Freunde sowie Personen, die für dich zur Familie oder zu Freunden gehören (etwa deine Frau oder dein Vater), als privat, egal, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in der Personenliste oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen ein sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation. Gibt es bereits eine ähnliche Person in deinem Graph, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen sowie die Rolle der Person für dich und die Einstellung Arbeit oder Privat ändern. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** verwirfst du sie.

Am Computer wird ein langer Name in der Bearbeitungsleiste am Ende mit Auslassungspunkten gekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu sehen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei Telefonnummern und E-Mail-Adressen bleibt neben den Zeilen Platz für eine Entfernen-Schaltfläche.

Unter **Kontakt** wird beim LinkedIn-Link, falls verfügbar, der öffentliche Handle angezeigt. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten verwendet.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto der Person oder **Bild entfernen**. Vor dem Speichern kannst du das Foto zuschneiden: Ziehe es im Kreis, um es zu verschieben, und zoome mit dem Schieberegler, dem Mausrad oder einer Ziehbewegung auseinander oder zusammen, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie zusammengeführt werden sollen. Oben in der Personenliste steht, wie viele mögliche Duplikate es gibt. Über **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein gleicher Name reicht bei unterschiedlichen Domains nie aus, denn Namen kann jeder eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es einen weiteren Zusammenhang gibt, etwa dieselben Personen oder ein kleines Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dasselbe Unternehmen, dieselbe Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen deine weiteren Adressen unter Einstellungen hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil zum Zusammenführen vorgeschlagen.

Wenn nur der Vorname mit einem Meeting aus einem Chat übereinstimmt oder die Adresse zu einer Person gehört, die du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihre ist, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt außerhalb deines Unternehmens und ein privater Chat, bei denen nur ein Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden zur Prüfung aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Wenn du zwei Personen selbst zusammenführen möchtest, öffne eine ihrer Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Über **Rückgängig** kannst du die Zusammenführung wieder aufheben.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe für Facebook-Geburtstage, in der ihr Name oder ihre Adresse steht. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an eine Person nicht zugestellt werden kann, wird ihre Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Sendefenster darauf hin, aber du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn innerhalb einer Woche drei vorübergehende Fehler auftreten. Der Hinweis wird entfernt, sobald die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter eine Zustellungsbenachrichtigung ausblendet, wird die E-Mail weiterhin als unzustellbar gezählt. Die Benachrichtigung bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person von demselben Postfach aus an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird bei einer Nachfassnachricht die funktionierende Adresse und der zugehörige E-Mail-Thread verwendet. Selbst wenn Personen diese Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse du verwenden solltest](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn und Stadt wie [Organisationsdaten](organization-data.md) nachgeschlagen. Auf einer gehosteten Machine werden dabei nur ihr Name und die Domain ihres Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich „Sicherheit“ deaktivieren: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung werden auch das Auslesen von Websites vor dem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zu einer Person findet, zeigt ihre Seite auch ihren Infotext, seit wann sie ihre aktuelle Rolle hat und ihre beiden vorherigen Rollen. Diese Informationen werden auch zur Vorbereitung verwendet. Der Infotext wird dabei nur berücksichtigt, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die andere Dienste bereits gelesen haben: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Foto eines Kontakts aus Salesflare, wenn Salesflare selbst eines speichert. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten hinzu. Außerdem werden Berufsbezeichnungen und Unternehmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos von Personen aus WhatsApp und Telegram kommen über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung. Pro Dienst werden täglich bis zu 50 Personen nachgeschlagen, und zwar nur Personen, die bereits in deinem Graph sind. Bei WhatsApp-Gruppen gilt dasselbe Tageslimit. Ein Facebook-Geburtstagsimport fügt das Profilbild einer Person ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem geteilten Personeneintrag gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ findest du deine Adressen samt ihrer Quelle. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt. Dabei erscheinen nur die Wörter, die die Rolle ausdrücken, etwa ein Titel. Wenn jemand sagt, sie sei deine Buchhalterin oder Kundin, reicht das nicht aus. Dafür braucht es auch Informationen von deiner Seite, etwa deine Nachrichten oder Meetings mit ihr. Es wird nicht auf deine Bestätigung gewartet. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der jeweiligen Zeile unter **Letzte Änderungen** korrigieren. Deine Machine lernt aus deinen Änderungen.

Über die Suche und im Chat kannst du Personen auch anhand ihrer Rolle finden: Frage zum Beispiel „Was wollte meine Buchhalterin?“. Hat noch niemand diese Rolle, fragt die Suche, wer gemeint ist. Deine Auswahl wird hier gespeichert. Siehe [Eine Frage stellen](keyboard.md#ask-a-question).

## Was deine Machine über jemanden weiß

Informationen über eine Person findest du auf ihrer Seite unter **Bekannt über**. Unter **Lernen** werden allgemeine Informationen gespeichert. Mit **Hinzufügen** kannst du eine weitere Information in deinen eigenen Worten hinzufügen. Jede Information hat ein Menü:

- Mit **Bearbeiten** änderst du sie direkt.
- Mit **Nicht über diese Person** machst du daraus wieder eine allgemeine Information unter **Lernen** und **Fakten**.
- Mit **Entfernen** löschst du sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt oberhalb der Chronik einer Person, Organisation oder eines Projekts, findest du, was deine Machine daran geändert oder neu gelernt hat: eine Rolle, den Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, eine Information oder eine Projektänderung. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Ist etwas falsch, kannst du es über **⋯** in der jeweiligen Zeile direkt ändern: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt wieder an seine vorherige Stelle zu setzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie unter **Heute aktualisierte Personen: 4** aufgeführt. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu. Bei einem Projekt übergibst du mit **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
