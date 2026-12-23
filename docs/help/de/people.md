---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie Informationen dazu, wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 04d108ab276957d6
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert. Die Informationen stammen aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Rundmails fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Verborgene Absender“, unterhalb der Liste. Mit **Als Person anzeigen** wird jemand in die Liste aufgenommen. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt zu seiner Organisation und nicht als Person, auch nachdem du dorthin geschrieben hast.

Jemand erscheint in der Liste, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und wird unter Personen angezeigt, sobald der Name bekannt ist. Der Name eines Dienstes wie LinkedIn oder Slack wird nie als Name der Person verwendet.

## Die Seite einer Person

Der Link oben führt zurück zu der Stelle, von der aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender** oder **Personen**, wenn du sie über die Personenliste geöffnet hast. Auf dem Computer und dem Handy ist es derselbe Link.

Oben stehen das Foto, der Name, die Berufsbezeichnung, die Organisation und der Ort der Person sowie eine Zeile dazu, wie du mit ihr in Kontakt bist („Täglicher Austausch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegenden Kontakten steht ein Datum. Zeige darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf einen Eintrag, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** steht hier, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: die Rolle der Person für dich, ob sie ein Arbeits- oder privater Kontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy steht die Einladen-Schaltfläche unter dem Status.
- **Dokumente**: die Google Docs- und Word-Dateien, die die Person besitzt oder zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen du mit der Person sprichst. **Slack** öffnet sie in Slack oder deinen neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine berufliche E-Mail-Adresse, bei der die eigene Adresse der Person in CC steht. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was beschlossen, erfragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung um, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Dabei prüft sie jede Zeile zuerst. Meistens passiert das einmal am Tag. Ändert sich etwas Wichtiges, etwa eine neue Frist oder eine zurückgezogene Bitte, geschieht es innerhalb weniger Stunden.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung umformulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an sie zurück.

Die Vorbereitung auf Besprechungen nutzt diese Zusammenfassung, aber nur die Zeilen von der Seite der jeweiligen Aufgabe, also Arbeit oder privat. Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Filtern oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Besprechungen stehen oben unter **Demnächst**, die nächste zuerst. **Alle anstehenden zeigen** zeigt auch die übrigen. Bei einer Besprechung werden alle Teilnehmenden angezeigt, jede Person nur einmal. Bei Besprechungen mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Über **Team** oberhalb des Verlaufs auf einer Seite werden die freigegebenen Inhalte von Teammitgliedern hinzugefügt. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe öffnest. Unten findest du das Eingabefeld. Eine Chatantwort geht an denselben Chat in LinkedIn, WhatsApp, Slack und anderen Diensten.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Die neueste Nachricht ist geöffnet. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort geht in den Thread. Die Felder **An** und **Betreff** sind bereits ausgefüllt.

Oben steht der Betreff des E-Mail-Threads in großer Schrift. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile eingeklappt. Tippe auf eine Zeile, um die Nachricht zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **Weitere Nachrichten**, um die übrigen zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe in der Kopfzeile eines Chats oder einer E-Mail auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement kurz hervorgehoben, das du antippst.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy erscheinen sie auf einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die Aufgaben der Unterhaltung (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den Informationen zurück, die du geöffnet hast.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ werden zuerst die Personen aufgeführt, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die anderen Mitglieder, die der Dienst auflistet, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten kannst du zwischen Unterhaltungen wechseln. Wenn du nicht antworten kannst, steht unten eine Erklärung.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du im Eingabefeld eine Nachricht an die Unterhaltung senden oder bei einer Nachricht **Im Thread antworten** auswählen. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten werden [neben der Uhrzeit Häkchen angezeigt](whatsapp.md#what-it-reads), wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich angeordnet. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar und erscheinen deshalb nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil vor dem @ in einer E-Mail-Adresse als Name bekannt ist, zeigen der Posteingang, die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, auf einen Namen in einer E-Mail-Kopfzeile oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn es ein Profil gibt, wird es im Graph geöffnet. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet der Name ein Menü mit der Adresse oder Telefonnummer, falls bekannt. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du auf dem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen…“ angezeigt. Falls sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm. Die neuesten Nachrichten stehen unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe in das Feld unten. Drücke zum Senden die Eingabetaste oder die runde Senden-Schaltfläche. Mit Umschalttaste+Eingabetaste fügst du eine neue Zeile ein. Auf dem Handy wird mit der Eingabetaste eine neue Zeile eingefügt. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest, sobald etwas Neues ankommt, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder benutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann im Textfeld. Über das Symbol vor den Namen kannst du zwischen den drei Optionen wechseln. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen hinter **•••** unter deinem Text.

Auf dem Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar und daneben erscheint dein Foto. Die Empfänger werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang kannst du zwischen Antworten, Allen antworten und Weiterleiten wechseln. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**, wodurch sich die Antwort über das ganze Fenster öffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Das Papierkorb-Symbol verwirft ihn. **Rückgängig** ist einige Sekunden lang verfügbar.

Auf dem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, führt der Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle **Entwurf verwerfen** unter ⋮.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird die Kamera ausgeblendet, während du schreibst. Dateien können über WhatsApp, Intercom und E-Mail gesendet werden. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Mit × kannst du sie entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Eine E-Mail- oder Intercom-Antwort kann bis zu fünf Dateien enthalten und benötigt Text.

Drücke unter dem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × kannst du einen Anhang entfernen.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Gesendet wird erst, wenn du auf Senden drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und so weiter) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster sind **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Dadurch wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, führt „Zurück“ zur selben Unterhaltung und behält deine Leseposition bei.

Sobald du auf Senden drückst, steht auf der Schaltfläche **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang zu [stoppen](inbox.md#open-and-reply). Wenn das Senden fehlschlägt, steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App selbst synchronisiert ist.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, wird die gesendete Antwort auf diese Aufgabe angerechnet. Eine Erinnerung verschiebt sie zurück zu **Wartet auf andere**. Wenn deine Machine lesen muss, was die Antwort bewirkt hat, wird in der Aufgabe angezeigt, dass die Antwort gesendet wurde und dass sie prüft, was noch offen ist.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint unter „Aktivität“ wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange aufgenommen werden konnte, bleibt sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Für Besprechungen, Benachrichtigungen und freigegebene Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und privat

Die Tabs **Arbeit** und **Privat** listen Personen nach ihrem Typ auf, der auf ihrer Seite steht. Deine Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich zur Familie oder zu Freunden gehören (zum Beispiel eine Ehefrau oder ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht private Kontakte nie.

## Person hinzufügen

Über **Neue Person** oben auf der Personen-Seite oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es bereits eine ähnliche Person in deinem Graph gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen die bestehende Person öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, den Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen der Person ändern, ebenso wie ihre Rolle für dich und die Einstellung Arbeit oder privat. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen. **Abbrechen** lässt alles unverändert.

Auf dem Computer endet ein langer Name in der Kopfzeile der Bearbeitungsansicht mit Auslassungspunkten, wenn er nicht hineinpasst. Zeige darauf oder sieh im Feld **Name** nach, um den vollständigen Namen zu sehen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Für Telefonnummern und E-Mail-Adressen bleibt neben jeder Zeile Platz für eine Entfernen-Schaltfläche.

Unter **Kontakt** zeigt der LinkedIn-Link, falls verfügbar, den öffentlichen Namen der Person. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden, und ebenso bei **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf. Du kannst **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden verkleinert und automatisch richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben auf der Personenliste steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie mit allen Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald es nichts mehr zu prüfen gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht über zwei Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn etwas anderes sie miteinander verbindet, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, etwa dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie als mögliche Übereinstimmung vorgeschlagen. Füge stattdessen deine anderen Adressen unter **Einstellungen**, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn bei einem aus einem Chat erstellten Besprechungstermin nur der Vorname übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein beruflicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden zur Prüfung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen, in der ihr Name oder ihre Adresse steht. Dieser Vorgang kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Senden-Fenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn nach einer Woche drei vorübergehende Fehler aufgetreten sind. Der Status wird gelöscht, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an diese Adresse zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die Adresse weiterhin als unzustellbar erfasst. Der Bericht bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person über dasselbe Postfach an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird bei einer Nachfassnachricht ihre funktionierende Adresse und der zugehörige E-Mail-Thread verwendet. Auch wenn Personen die Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse du verwenden solltest](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie bei [Organisationsdaten](organization-data.md). Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen E-Mail-Adresse, nie die Adresse selbst. Deaktiviere die Funktion unter **Einstellungen**, im Bereich „Sicherheit“: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Treffen](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Auslesen der Website vor einem ersten Treffen und die Websuche (siehe [Bereit für deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen über die Person findet, zeigt ihre Seite auch den Infotext, den Beginn ihrer aktuellen Position und die beiden Positionen davor. Auch die Vorbereitungen lesen diese Angaben. Der Infotext wird dort nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die andere Dienste bereits gelesen haben: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Foto eines Kontakts aus Salesflare, wenn der Dienst selbst eines speichert. Zeige auf die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten hinzu, außerdem Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 Abfragen am Tag und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses tägliche Limit. Ein Import von Facebook-Geburtstagen fügt beim Speichern das Profilbild einer Person ohne Foto hinzu ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines beruflichen Fotos zusammen mit dem freigegebenen Personeneintrag geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, einschließlich Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen und ihre jeweilige Quelle aufgelistet. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Deine Rolle für die Person

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt. Dabei erscheinen nur die Wörter, die auf die Rolle hinweisen, zum Beispiel eine Berufsbezeichnung. Dass jemand sagt, er sei dein Buchhalter oder Kunde, reicht nicht aus. Dafür braucht es auch Informationen von deiner Seite, etwa eigene Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Ist eine Angabe falsch, kannst du sie über **Bearbeiten** auf der Seite der Person korrigieren oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen**. Deine Änderungen helfen ihr beim Lernen.

Über die Rolle findest du Personen auch in der Suche und im Chat. Frag zum Beispiel: „Was wollte mein Buchhalter haben?“ Siehe [Eine Frage stellen](keyboard.md#ask-a-question).

## Was über eine Person bekannt ist

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter Lernen werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Jeder Fakt hat ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über** die Person machst du daraus wieder einen allgemeinen Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** löschst du ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, werden Änderungen und neue Erkenntnisse deiner Machine angezeigt: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Änderung am Projekt. Zu jeder Zeile gehören das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas falsch ist, kannst du es über **⋯** in der jeweiligen Zeile direkt ändern: mit **Bearbeiten**, **Entfernen**, **Nicht über** die Person oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. **Mehr anzeigen** zeigt die übrigen.

Bei einer Person, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht **Heute wurden 4 Personen aktualisiert** und nennt die Personen. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu. Bei einem Projekt übergibt **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
