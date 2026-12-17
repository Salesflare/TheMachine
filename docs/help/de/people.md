---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: cb95b832ecb1b1a3
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt zu seiner Organisation und nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Mit **‹ Posteingang** kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link ist auf dem Computer und dem Handy zu sehen.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird etwa als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Ältere Kontakte werden als Datum angezeigt. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [Graph](graph.md#birthday).
- **Mit dir**: in welcher Beziehung die Person zu dir steht, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy steht die Schaltfläche zum Einladen unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, die der Person gehören oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse und die persönliche Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und Firma oder Nachname übereinstimmen.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was besprochen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung um, wenn es etwas Neues gibt, aber nur bei Personen, mit denen du wirklich in Kontakt bist, und prüft vorher jede Zeile. Normalerweise einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Bitte zurückgenommen wurde.

Vage Zeilen werden weggelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl angezeigt und gemeinsam geöffnet.

Mit **Bearbeiten** formulierst du die Zusammenfassung in deinen eigenen Worten. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Vorbereitungen für Besprechungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Die Seite jeder Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Filtern oben wird jeweils eine Quelle angezeigt. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Besprechungen stehen oben unter **Demnächst**, die nächste zuerst. Mit **Alle anstehenden zeigen** siehst du alle weiteren. Bei einer Besprechung wird angezeigt, wer dabei war, jede Person nur einmal. Bei Besprechungen mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams ist nur zu sehen, was deine Freigabeeinstellungen erlauben. Mit **Team** über dem Verlauf auf einer Seite werden auch von Teammitgliedern freigegebene Einträge angezeigt, jeweils mit Angabe, von wem sie stammen. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe aufrufst. Unten befindet sich das Eingabefeld. Deine Antwort geht im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten ein.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, die neueste Nachricht ist aufgeklappt. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort geht in diesen Thread. **An** und **Betreff** sind bereits ausgefüllt.

Oben steht der Betreff des E-Mail-Threads in großer Schrift. Jede Nachricht erscheint als Karte, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile eingeklappt. Tippe auf eine Zeile, um die Nachricht zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **Weitere Nachrichten**, um die übrigen zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopfbereich auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest die Infos auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy erscheinen sie auf einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Bereiche zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name (ein Slack-Kanal als #name). WhatsApp- und Telegram-Gruppen zeigen, falls verfügbar, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ werden zuerst die Personen aufgeführt, von denen Nachrichten eingegangen sind, neueste zuerst, danach die übrigen vom Dienst angezeigten Mitglieder, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um eine Nachricht in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nach dem Drücken von **Senden** erscheint deine Nachricht unten.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Ist genug Platz für drei Spalten, bleiben **Infos zur Unterhaltung** rechts sichtbar. Du findest sie dann nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet wurde, stehen **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, zeigt der Posteingang, der Unterhaltungsbereich und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Foto über einer Chatnachricht, einen Namen im E-Mail-Kopfbereich oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Mit „Zurück“ kannst du an der Stelle weiterlesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich über den Namen ein Menü mit der Adresse oder Telefonnummer, falls vorhanden. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. **Neue Aufgabe** erstellt eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke die Esc-Taste, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Ist sie nicht erreichbar, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe unten ins Eingabefeld. Drücke die Eingabetaste oder die runde Schaltfläche zum Senden, um die Nachricht zu senden, oder Umschalttaste+Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur wird nur geöffnet, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eingeht, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder benutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** werden Bcc und der Betreff angezeigt. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter **•••**, unter deinem Text.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber und dein Foto steht daneben. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen „Antworten“, „Allen antworten“ und „Weiterleiten“. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** zurücknehmen.

Auf dem Handy oder nach Auswahl von **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat weicht sie beim Schreiben zur Seite. Dateien können über WhatsApp, Intercom und E-Mail gesendet werden. In anderen Chats kannst du nur Text senden. Jede Datei wird über dem Eingabefeld angezeigt. Mit × kannst du sie entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Bei E-Mails und Intercom-Antworten sind bis zu fünf Dateien möglich. Außerdem muss die Nachricht Text enthalten.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail und nicht im Thread verschickt. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × kannst du einen Anhang entfernen.

Drücke auf das Funkeln (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du ändern kannst. Es wird nichts gesendet, bis du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn die Unterhaltung dort zu finden ist. Damit wird dieselbe Nachricht im Posteingang geöffnet. Über die Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung zurück und bleibst an derselben Stelle.

Sobald du auf die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [anzuhalten](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Sendevorgang steht **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu probieren. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App selbst synchronisiert wurde.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort zu dieser Aufgabe. Eine Erinnerungsnachricht setzt sie wieder auf **Wartet auf andere**. Eine Antwort, die du jemandem schuldest, kann die Aufgabe abschließen, wenn sie die Aufgabe erfüllt.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, wirst du darauf hingewiesen, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint unter „Aktivität“ wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange aufgenommen werden konnte, wartet sie in einer Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Besprechungen, Benachrichtigungen und von Teammitgliedern geteilten Nachrichten gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite angezeigt wird. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls zählen deine Family und Friends sowie Personen, die dir nahestehen (zum Beispiel deine Frau oder dein Vater), als privat, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy fügst du eine Person hinzu. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Gibt es bereits eine ähnliche Person in deinem Graph, wird diese zuerst im Formular angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Mit der ersten Nachricht wird sie mit der Person verknüpft.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen ändern sowie festlegen, in welcher Beziehung die Person zu dir steht und ob sie zu Arbeit oder Privat gehört. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** lässt du alles unverändert.

Am Computer wird ein langer Name in der Kopfzeile der Bearbeitung mit Auslassungspunkten abgeschnitten, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Neben den Telefonnummern und E-Mail-Adressen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** wird, falls verfügbar, der öffentliche LinkedIn-Handle angezeigt. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut abgerufen werden, sowie nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den abgerufenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto der Person oder **Bild entfernen**. Vor dem Speichern kannst du das Foto zuschneiden: Ziehe es im Kreis an die gewünschte Stelle und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste so weit an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn es sich bei zwei Personen möglicherweise um dieselbe Person handelt, fragt ihre Seite nach, ob sie dieselbe Person sind. Oben in „Personen“ wird außerdem angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie mit all ihren Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Entscheidung wird kurz beim Paar angezeigt. Danach wird das Paar aus der Liste entfernt. Die Liste verschwindet, sobald nichts mehr zu prüfen ist.

Jemand mit einer Adresse, die nur einer dir bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da ihn jede Person eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es eine weitere Verbindung gibt, zum Beispiel gemeinsame Kontakte oder ein kleines Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht dir gehört, deinen Namen verwendet, wird nie vorgeschlagen. Füge stattdessen unter Einstellungen unter [Deine Adressen](settings.md#your-addresses) deine anderen Adressen hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil zum Zusammenführen vorgeschlagen.

Wenn nur der Vorname bei einer Besprechung übereinstimmt, die über einen Chat erstellt wurde, oder wenn die Adresse jemandem gehört, den du schon kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse, zum Beispiel info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie erscheinen stattdessen als mögliche Zusammenführung.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, Adressen, abgerufene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, weder durch einen Import noch durch eine Geburtstagsaufgabe aus Facebook mit ihrem Namen oder ihrer Adresse. Der Vorgang kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an eine Person unzustellbar ist, wird ihre Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird an erster Stelle angezeigt. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere Adresse bekannt ist. Ist nur diese Adresse bekannt, weist dich der Sendevorgang darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn über eine Woche hinweg drei vorübergehende Fehler auftreten. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an die Adresse zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie [Organisationsdetails](organization-data.md) abgerufen. Bei einer gehosteten Machine werden dafür nur der Name und die Firmendomain abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ deaktivieren: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einer ersten Besprechung](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Lesen der Website vor einer ersten Besprechung und die Websuche (siehe [Bereit für deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn die Informationen gefunden werden, zeigt die Seite der Person außerdem ihren Infotext, seit wann sie in ihrer aktuellen Position ist und ihre zwei vorherigen Positionen. Bei Vorbereitungen werden diese Informationen ebenfalls verwendet. Der Infotext wird nur berücksichtigt, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die bereits aus anderen Quellen vorliegen: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie das Kontaktfoto aus Salesflare, wenn es dort gespeichert ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Berufsbezeichnungen und Firmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos von Personen aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Verbindung zu Telegram-Chats abgerufen: jeweils bis zu 50 Abfragen pro Tag und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen nutzen dasselbe Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilfoto einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem freigegebenen Personeneintrag geteilt. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie von dir geänderte oder entfernte Fotos werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, einschließlich Alias-Adressen, gehören immer dir und sind nie eine andere Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen samt Quelle aufgeführt. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt, zusammen mit den Wörtern, die die Rolle belegen, zum Beispiel einem Titel. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch deine Seite, zum Beispiel deine Nachrichten oder Besprechungen mit der Person. Du musst die Angabe nicht bestätigen. Ist sie falsch, kannst du sie mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was deine Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Allgemeine Erkenntnisse findest du unter „Lernen“. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über die Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, werden die Änderungen und Erkenntnisse deiner Machine aufgeführt: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Bei einer Person, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden die betreffenden Personen unter **Heute aktualisierte Personen: 4** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person.
