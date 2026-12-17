---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b48ad64e0788d95c
---
Alle, mit denen du in Kontakt bist, sortiert nach Nähe, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste: Mit „Als Person anzeigen“ nimmst du jemanden in die Liste auf. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die zugehörige Organisation und nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Mit **‹ Posteingang** kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Sonst führt **‹ Personen** zur Personenliste. Derselbe Link erscheint am Computer und auf dem Handy.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Der **Geburtstag** wird ebenfalls hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob es ein Arbeits- oder Privatkontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy befindet sich die Schaltfläche zum Einladen unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Docs](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen du mit der Person sprichst. **Slack** öffnet ihr Profil in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel bei einer geschäftlichen E-Mail-Adresse mit der privaten Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt sie um, wenn es Neuigkeiten gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Jede Zeile wird vorher geprüft. Meistens passiert das einmal am Tag, bei einer Änderung in einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder einer zurückgenommenen Bitte.

Vage Aussagen lässt The Machine weg. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile verlinkt zur Quelle: Nachrichten vom selben Tag werden mit ihrem Datum und ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Vorstellungen. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** übergibst du die Zusammenfassung wieder an The Machine.

Die Vorbereitung auf Meetings verwendet die Zusammenfassung, aber nur die Zeilen von der passenden Seite der Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine und ist für dein Team nicht sichtbar.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen Meetings. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder einem Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar: Im Graph des Teams erscheinen nur Inhalte, die deine Freigabeeinstellungen erlauben. Auf einer Seite fügst du mit **Team** über dem Verlauf geteilte Inhalte von Teammitgliedern hinzu. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe geöffnet hast. Unten befindet sich das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht oben. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet. **An** und **Betreff** sind bereits ausgefüllt.

Oben wird der Betreff des E-Mail-Threads groß angezeigt. Darunter erscheint jede Nachricht als Karte, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **Weitere Nachrichten**, um die übrigen zu sehen. Tippe unter dem Absender auf **An …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopf auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest die Infos auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy erscheinen sie auf einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die zugehörige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu allen geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name (bei einem Slack-Kanal zum Beispiel #name). WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten zu sehen sind, neueste zuerst. Danach folgen die weiteren Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder die Initialen des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Gib in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) Text in das Feld ein, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind der E-Mail-Thread und deine Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar und erscheinen deshalb nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet wurde, sind **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, werden im Posteingang, im Unterhaltungsheader und unter **Infos zur Unterhaltung** die ganze Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild über einer Chatnachricht, auf einen Namen im E-Mail-Header oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn es ein Profil gibt, wird es im Graph geöffnet. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Wenn es kein Profil gibt, öffnet sich beim Klick auf den Namen ein Menü mit der Adresse oder Telefonnummer, sofern bekannt. **Nachricht** öffnet eine bestehende Unterhaltung zu zweit über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Drücke die Eingabetaste oder die Leertaste, wenn der Name ausgewählt ist, um den ersten Eintrag im Menü zu fokussieren. Mit Escape schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, erscheint der Name der Unterhaltung sofort mit „Wird geladen …“. Wenn die Unterhaltung nicht erreicht werden kann, wird **Erneut versuchen** angezeigt.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter **•••**, unter deinem Text.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar und dein Foto daneben. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang der Antwort wechselst du zwischen „Antworten“, „Allen antworten“ und „Weiterleiten“. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Letzteres öffnet die Antwort im ganzen Fenster.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorbsymbol verwirfst du den Entwurf. Für einige Sekunden kannst du die Aktion mit **Rückgängig** zurücknehmen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle **Entwurf verwerfen** unter ⋮.

Um eine Datei zu senden, klicke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Im Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp, Intercom und E-Mail versenden. In anderen Chats kannst du nur Text senden. Jede Datei erscheint über dem Eingabefeld und lässt sich über × entfernen.

WhatsApp lässt eine Datei pro Nachricht zu. Dein Text erscheint darunter. Für eine E-Mail- oder Intercom-Antwort sind bis zu fünf Dateien möglich, aber du musst auch Text eingeben.

Klicke unter einem E-Mail-Thread auf **Weiterleiten**, um ihn an eine andere Person zu senden. Die Nachricht wird als neue E-Mail und nicht im Thread verschickt. Die E-Mail und ihre Anhänge erscheinen unter deinem Text. Entferne einen Anhang über das zugehörige ×.

Klicke auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Es wird nichts gesendet, bis du auf „Senden“ klickst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, stehen dort ebenfalls **Infos zur Unterhaltung** und **In**.

Im Posteingang und in einem Unterhaltungsfenster sind **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn die Unterhaltung dort vorhanden ist. Die gleiche Nachricht wird dann dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung und deiner Leseposition zurück.

Sobald du auf die Schaltfläche klickst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [abzubrechen](inbox.md#open-and-reply). Wenn das Senden fehlschlägt, steht dort **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App selbst sie synchronisiert.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) geöffnet hast, zählt die gesendete Antwort für diese Aufgabe. Eine Erinnerungsnachricht setzt den Status wieder auf **Wartet auf andere**. Wenn deine Machine nachsehen muss, was die Antwort bewirkt hat, zeigt die Aufgabe an, dass die Antwort gesendet wurde und dass geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange aufgenommen werden konnte, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** erscheint nur, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** führen Personen anhand ihres Typs auf, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Family und Friends sowie Personen, die für dich Family oder Friends sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy fügst du eine Person hinzu. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation an. Wenn sich bereits eine ähnliche Person in deinem Graph befindet, wird sie zuerst im Formular angezeigt. So kannst du stattdessen die vorhandene Person öffnen. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen sowie die Beziehung zu dir und die Einstellung „Arbeit“ oder „Privat“ ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Am Computer wird ein langer Name in der Kopfzeile beim Bearbeiten mit Auslassungspunkten abgekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei Telefonnummern und E-Mail-Adressen bleibt Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** wird, wenn verfügbar, der öffentliche LinkedIn-Name angezeigt. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden und wenn du **Zusammenführen** oder **Rückgängig** verwendest. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto der Person oder **Bild entfernen**. Bevor du das Foto speicherst, kannst du es zuschneiden: Ziehe es im Kreis an die gewünschte Stelle und passe den Zoom mit dem Regler, dem Mausrad oder einer Ziehbewegung an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ wird angezeigt, wie viele mögliche Dubletten es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz beim Personenpaar angezeigt, dann verschwindet es aus der Liste. Die Liste verschwindet, sobald es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jede Person kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann zur Zusammenführung vorgeschlagen, wenn etwas anderes sie verbindet, zum Beispiel gemeinsame Kontakte oder ein kleines Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) braucht es mehr Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen unter einer Adresse verwendet, die nicht dir gehört, wird nie als dieselbe Person vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder wenn die Adresse zu einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse, zum Beispiel info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage angezeigt.

Mit **Alle zusammenführen** führst du alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine von ihnen und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Die Person wird auch nicht erneut hinzugefügt, weder durch einen Import noch durch eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Der Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an eine Person nicht zugestellt werden kann, wird ihre Adresse mit dem Status **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nicht an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Versandfenster, aber du kannst trotzdem senden.

Eine Adresse gilt als unzustellbar, wenn der Mailserver meldet, dass sie nicht existiert, oder wenn innerhalb einer Woche drei vorübergehende Fehler auftreten. Der Status wird gelöscht, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an die Adresse zugestellt werden kann.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie [Organisationsangaben](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain ihrer Firma verwendet. Für Fotos erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) ausgeschaltet.

Mit dieser Einstellung wird auch das Auslesen der Website vor einem ersten Meeting und die Websuche ausgeschaltet (siehe [Vorbereitung auf Meetings](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden wurden, zeigt die Seite der Person auch ihren „Über mich“-Text, seit wann sie ihre aktuelle Rolle innehat und die beiden Rollen davor. Auch bei der Vorbereitung werden diese Informationen berücksichtigt. Der „Über mich“-Text wird nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Angaben ergänzt, die bereits in anderen Diensten vorhanden sind: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Foto eines Kontakts aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um zu sehen, woher die Information stammt.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats übernommen: bis zu 50 Abfragen pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich das Tageslimit. Beim Import von Facebook-Geburtstagen wird beim Speichern das Profilfoto von Personen ohne Foto hinzugefügt ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem geteilten Eintrag der Person gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und niemals zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen mit ihrer jeweiligen Quelle aufgeführt. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deinen eigenen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Beziehung zu einer Person

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt. Dabei erscheinen nur die Wörter, die die Rolle kennzeichnen, zum Beispiel ein Titel. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Es braucht auch Hinweise von deiner Seite, etwa in deinen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Falsch? Mit **Bearbeiten** auf der Seite der Person oder **⋯** in der zugehörigen Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Machine lernt aus deinen Änderungen.

## Was deine Machine über eine Person weiß

Fakten über die Person findest du auf ihrer Seite unter **Bekanntes**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Zu jedem Fakt gibt es ein Menü:

- Mit **Bearbeiten** änderst du den Fakt direkt.
- Mit **Nicht über die Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** löschst du ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz einer Person, eine Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Wenn deine Machine heute etwas über eine Person aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht dann **Heute 4 Personen aktualisiert**, zusammen mit ihren Namen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu diesem Eintrag.
