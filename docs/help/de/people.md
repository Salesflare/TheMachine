---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie das Hinzufügen, Bearbeiten, Zusammenführen und Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0403a1a3dfcbea0b
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste: Mit „Als Person anzeigen“ fügst du jemanden hinzu. Felder, Tags und Import funktionieren in allen drei Listen gleich, und jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Geschäfts) zählt für die jeweilige Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Mit **‹ Posteingang** kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link erscheint auf dem Computer und dem Handy.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid ("Ihr sprecht täglich · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt."). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei älteren Kontakten als Datum. Fahre mit der Maus darüber, um das genaue Datum zu sehen. Darunter:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder **Kopieren**. Hier steht auch der **Geburtstag**, mit Angabe der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich spielt, ob sie ein beruflicher oder privater Kontakt ist und ob sie zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungsentwurf erstellen. Auf dem Handy steht die Schaltfläche zum Einladen unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Docs](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa bei einer geschäftlichen E-Mail-Adresse, die in CC an ihre eigene Adresse gesendet wird. Das passiert auch, wenn eine Person, mit der du chattest, über den Link, den du ihr geschickt hast, einen Anruf bucht und Firma oder Nachname übereinstimmen.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine schreibt sie um, wenn es etwas Neues gibt, nur für Personen, mit denen du wirklich Kontakt hast, und prüft vorher jede Zeile. Normalerweise einmal täglich, bei Änderungen an einer Angelegenheit mit dieser Person, etwa einer neuen Frist oder einer zurückgezogenen Bitte, innerhalb weniger Stunden.

Unklare Zeilen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, gibt es keine Zusammenfassung. Jede Zeile verweist auf ihre Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du sie nach deinem Geschmack um. Bei Neuigkeiten zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** übergibst du ihr die Zusammenfassung wieder.

Vorbereitungen für Meetings verwenden sie, aber nur die Zeilen aus dem Bereich dieser Aufgabe, Arbeit oder Privat. Sie bleibt auf deiner Machine; dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben wird jeweils eine Quelle angezeigt. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das früheste zuerst. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einem Meeting wird angezeigt, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Auf einer Seite werden mit **Team** über dem Verlauf die Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Eine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, wobei die neueste Nachricht geöffnet ist. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Die Antwort wird im selben Thread gesendet, und die Felder **An** und **Betreff** sind ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff oben groß, und jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. In langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopfbereich auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement kurz hervorgehoben, auf das du tippst.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy werden sie auf einem eigenen Bildschirm geöffnet. Scrolle nach unten, um die späteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal, **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen samt Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen ihr eigenes Foto, sofern eines vorhanden ist. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die übrigen vom Dienst aufgeführten Mitglieder, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links, und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) schreibst du im Eingabefeld, um etwas in der Unterhaltung zu posten, oder wählst bei einer Nachricht **Im Thread antworten**. Mit **×** schließt du die Thread-Antwort und kehrst zum Kanal zurück. Nachdem du auf **Senden** gedrückt hast, erscheint deine Nachricht unten.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit angezeigt](whatsapp.md#what-it-reads), wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang stehen E-Mail-Thread und Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar und sind daher nicht im Menü **⋮** zu finden. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn als Name nur der Teil einer E-Mail-Adresse vor dem @ bekannt ist, werden im Posteingang, im Unterhaltungs-Kopfbereich und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chat-Nachricht, auf einen Namen im E-Mail-Kopfbereich oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn es ein Profil gibt, wird es im Graph geöffnet. Gehe zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Wenn es kein Profil gibt, öffnet sich beim Klick auf den Namen ein Menü, in dem gegebenenfalls die Adresse oder Telefonnummer steht. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Drückst du bei einem Namen die Eingabetaste oder die Leertaste, wird die erste Aktion ausgewählt. Mit Escape schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Falls sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm, die neuesten Nachrichten stehen unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe unten ins Eingabefeld. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um zu senden, oder Umschalttaste+Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dabei im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** werden Bcc und Betreff eingeblendet. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail hinter **•••** stehen unter deinem Text.

Auf dem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber, dein Foto erscheint daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort im ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabe, um zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. **Rückgängig** ist einige Sekunden lang verfügbar.

Auf dem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Mit × entfernst du sie. Über WhatsApp kannst du pro Nachricht eine Datei senden. Dein Text wird darunter eingefügt. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail, nicht im Thread, gesendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × entfernst du einen Anhang.

Drücke auf den Zauberstab (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ drückst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In der App öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, stehen dort ebenfalls **Infos zur Unterhaltung** und **In der App öffnen**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Nachdem du auf Senden gedrückt hast, bleibt die Unterhaltung geöffnet, und deine Nachricht erscheint sofort unten rechts. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand [abzubrechen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu probieren. Eine gesendete Antwort bleibt in der Unterhaltung, wenn du sie später öffnest, auch bevor die App selbst synchronisiert wurde.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für später erhalten. In der Aktivität erscheint er wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, wartet sie in einer Aufgabe. Von dort kannst du sie senden.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach dem Typ auf ihrer Seite aufgelistet. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Family und Friends sowie Familienmitglieder und Freunde für dich (etwa deine Frau oder dein Vater) als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy fügst du jemanden hinzu. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn sich jemand Ähnliches bereits in deinem Graph befindet, wird die Person zuerst im Formular angezeigt. So kannst du stattdessen diesen Eintrag öffnen. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Sobald sie dir zum ersten Mal schreibt, werden die Einträge zusammengeführt.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite änderst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir und die Einstufung als beruflich oder privat. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Auf dem Computer wird ein langer Name in der Kopfzeile der Bearbeitungsansicht mit Auslassungspunkten gekürzt, wenn er nicht hineinpasst. Fahre mit der Maus darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Neben Telefonnummern und E-Mail-Adressen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** wird beim LinkedIn-Link der öffentliche Nutzername angezeigt, sofern verfügbar. Andernfalls steht dort **LinkedIn-Profil**. Beide Links öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf: Mit **Bild hochladen** lädst du ein Bild hoch, wählst eines der gefundenen Bilder oder verwendest **Bild entfernen**. Bevor das Bild gespeichert wird, kannst du es zuschneiden: Ziehe es, um es im Kreis zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz bei dem Paar angezeigt, dann verschwindet es aus der Liste. Die Liste verschwindet, wenn es keine offenen Fragen mehr gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jede Person kann irgendeinen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es noch einen anderen Zusammenhang gibt, etwa dieselben Personen oder ein kleines Projekt. Bei gleichem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht deine ist, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen deine weiteren Adressen unter Einstellungen unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa bei „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname mit einer Person aus einem Meeting übereinstimmt, das über einen Chat zustande kam, oder die Adresse zu einer Person gehört, die du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse, etwa info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein beruflicher Kontakt außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als offene Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Personen. Wähle dann **⋯**, **Gleiche Person wie…** und anschließend die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie hat: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse dieser Person steht an erster Stelle. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich der Sende-Bildschirm, du kannst die E-Mail aber trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Ort nachgeschlagen, wie unter [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain ihrer Firma verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst das unter **Einstellungen** im Bereich Sicherheit deaktivieren: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Lesen der Website vor dem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Informationen gefunden wurden, zeigt die Seite der Person auch ihren Infotext, seit wann sie ihre aktuelle Position innehat und ihre beiden vorherigen Positionen. Die Vorbereitungen verwenden diese Informationen ebenfalls. Der Infotext wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden anhand bereits gelesener Informationen ergänzt: um einen Titel, eine Telefonnummer und eine Zeitzone aus Slack, eine Biografie und einen Ort aus X, eine Überschrift und ein Foto von LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines speichert. Fahre mit der Maus über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten hinzu, außerdem Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung abgerufen: pro Dienst bis zu 50 Abfragen am Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilfoto einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines beruflichen Fotos zusammen mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und sind nie eine andere Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag ausgelassen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie unter **Einstellungen** im Bereich Konto. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich spielt

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, mit nur den Wörtern, die auf die jeweilige Rolle hinweisen, etwa einem Titel. Dass jemand sagt, er sei dein Steuerberater oder Kunde, reicht nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa Nachrichten oder Meetings mit der Person. Du musst nicht erst gefragt werden. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite der Person oder **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. Die Machine lernt aus deinen Änderungen.

## Was die Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Über die Person bekannt**. Unter **Lernen** findest du allgemeine Fakten. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Jeder Fakt hat ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** machst du daraus wieder einen allgemeinen Fakt. Er steht dann unter **Lernen**, **Fakten**.
- Mit **Entfernen** löschst du ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts eingeklappt, stehen die Informationen, die deine Machine über sie geändert oder gelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile nicht stimmt, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seine vorherige Stelle zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie mit **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
