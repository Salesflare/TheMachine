---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du jemanden hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 13c24539ed718f05
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“, unterhalb der Liste: Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice oder der Name eines Geschäfts) zählt für die zugehörige Organisation, nicht als Person, auch wenn du darauf schreibst.

## Seite einer Person

Mit **‹ Posteingang** kehrst du zur Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link wird am Computer und auf dem Handy angezeigt.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid ("Täglich im Gespräch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt."). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, ältere Kontakte als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, mit Angabe der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy steht die Einladen-Schaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. Mit **Slack** öffnest du die Person in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, an denen sie beteiligt ist, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass es sich um dieselbe Person handelt, etwa bei einer geschäftlichen E-Mail mit der eigenen Adresse in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du dort geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was beschlossen, gefragt, geplant oder versprochen wurde, mit allen genannten Personen. The Machine formuliert sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal täglich; innerhalb weniger Stunden, wenn sich etwas mit der Person ändert, etwa eine neue Frist oder eine zurückgenommene Anfrage.

Vage Aussagen lässt The Machine weg. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zur Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung umformulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Vorbereitungen für Besprechungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und einer Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Filtern oben wird jeweils eine Quelle angezeigt. **Mehr anzeigen** lädt ältere Einträge.

Bevorstehende Besprechungen stehen oben unter **Demnächst**, die früheste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einer Besprechung wird angezeigt, wer dabei war, jede Person nur einmal. Bei Besprechungen mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams werden nur Inhalte angezeigt, die deine Freigaberegeln erlauben. Wenn du auf einer Seite oberhalb des Verlaufs **Team** auswählst, werden zusätzlich die von Teammitgliedern freigegebenen Inhalte angezeigt. Bei jedem Eintrag steht, von wem er stammt. Mit **Meine** werden nur deine Inhalte angezeigt.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe öffnest. Unten kannst du deine Nachricht eingeben. Eine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht oben und den Schaltflächen **Antworten**, **Allen antworten** und **Weiterleiten** darunter. Deine Antwort geht in diesen Thread. **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden auf eine Zeile reduziert. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe auf den Namen, das Foto oder den freien Bereich in der Kopfzeile eines Chats oder einer E-Mail, um **Infos zur Unterhaltung** zu öffnen. Du findest den Eintrag auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy werden sie auf einem eigenen Bildschirm geöffnet. Scrolle nach unten, um die weiteren Bereiche zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben der Unterhaltung (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu allen geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, zum Beispiel ein Slack-Kanal als #name. WhatsApp- und Telegram-Gruppen zeigen, sofern vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst, danach die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Schreib in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um eine Nachricht in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb werden sie nicht im Menü **⋮** angezeigt. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chat-Nachricht, auf einen Namen in einer E-Mail-Kopfzeile oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn es ein Profil gibt, wird es im Graph geöffnet. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klicken auf den Namen ein Menü, das, sofern vorhanden, die Adresse oder Telefonnummer enthält. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Drückst du bei ausgewähltem Namen die Eingabetaste oder die Leertaste, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, wird außerdem **Erneut versuchen** angezeigt.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Gib deine Nachricht in das Feld unten ein. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um sie zu senden, oder Umschalttaste+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest, sobald eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die zugehörige Adresse zu sehen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail hinter **•••** stehen unter deinem Text.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar und dein Foto wird daneben angezeigt. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang kannst du zwischen Antworten, Allen antworten und Weiterleiten wechseln. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort im gesamten Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Mit dem Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, klicke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien werden über WhatsApp, Intercom und E-Mail versendet. Andere Chats können nur Text senden. Jede Datei wird oberhalb des Eingabefelds angezeigt. Mit × kannst du sie entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter angezeigt. Eine E-Mail oder Intercom-Antwort kann bis zu fünf Dateien enthalten und muss Text enthalten.

Klicke unter dem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Entferne einen Anhang mit ×.

Klicke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bis du auf „Senden“ klickst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** der App **öffnen**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn sich die Unterhaltung im Posteingang befindet. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung und deiner Leseposition zurück.

Nachdem du auf „Senden“ geklickt hast, bleibt die Unterhaltung geöffnet und deine Nachricht erscheint sofort unten rechts. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um [den Versand zu stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, wenn du sie später öffnest, auch wenn die App selbst noch nicht synchronisiert wurde.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Eine Nachfassnachricht setzt sie zurück auf **Wartet auf andere**. Eine Antwort, die du noch schuldest, kann die Aufgabe erledigen, wenn sie die Aufgabe erfüllt.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Wie alle von dir gesendeten Nachrichten wird er unter „Aktivität“ angezeigt. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, bleibt sie in einer Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Besprechungen, Benachrichtigungen und von Teammitgliedern freigegebenen Nachrichten gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach dem Typ auf ihrer Seite sortiert. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls zählen deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (etwa eine Frau oder ein Vater), als privat, egal von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie zuerst im Formular angezeigt. So kannst du stattdessen deren Seite öffnen. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Standort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie Arbeit oder Privat ändern. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Am Computer wird ein langer Name in der Kopfzeile der Bearbeitungsansicht am Ende mit Auslassungspunkten gekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei den Telefon- und E-Mail-Zeilen ist Platz für eine Entfernen-Schaltfläche.

Unter **Kontakt** wird beim LinkedIn-Link der öffentliche Handle angezeigt, falls vorhanden. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden, und ebenso beim **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Bevor du es speicherst, kannst du es zuschneiden: Zieh es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder durch Zusammendrücken an, bis das ganze Foto hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Personen“ wird außerdem angezeigt, wie viele mögliche Dubletten es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. Mit **Zusammenführen** werden sie mit allen Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst der Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da ihn jede Person eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es eine weitere Verbindung gibt, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) muss mehr übereinstimmen: die Firma, Telefonnummer oder das LinkedIn-Profil.

Jemand mit deinem Namen an einer Adresse, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen unter Einstellungen, [Deine Adressen](settings.md#your-addresses), deine anderen Adressen hinzu.

Wenn nur ein Vorname bei unterschiedlichen Domains übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname bei einer Besprechung übereinstimmt, die aus einem Chat erstellt wurde, oder wenn die Adresse jemandem gehört, den du bereits kanntest, aber nur die Person im Chat behauptet, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als offene Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite der zusammengeführten Person wird unter **Zusammengeführt aus** angezeigt, warum. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Person dauerhaft löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Diese Aktion kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit dem Datum als **Unzustellbar** angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich der Sende-Dialog. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn innerhalb einer Woche nach drei vorübergehenden Fehlern keine Zustellung erfolgt. Der Hinweis wird entfernt, wenn die Person erneut von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt ähnlich wie [Organisationsdaten](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden nur ihr Name und die Domain des Unternehmens für die Suche verwendet. Für Fotos erhält Gravatar einen Hash ihrer geschäftlichen Adresse, nie die Adresse selbst. Deaktiviere die Suche unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einer ersten Besprechung](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem der Website-Aufruf vor einer ersten Besprechung und die Websuche deaktiviert (siehe [Bereit für deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite außerdem den Infotext der Person, seit wann sie die aktuelle Rolle innehat und ihre zwei vorherigen Rollen. Auch die Vorbereitungen verwenden diese Informationen. Den Infotext verwenden sie nur, wenn kein eigener Lebenslauf vorhanden ist.

Deine Kontakte werden mit Informationen ergänzt, die sie bereits geteilt haben: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie das Kontaktfoto aus Salesflare, sofern es dort gespeichert ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos stammen aus deiner WhatsApp-Synchronisierung und der Verbindung zu deinen Telegram-Chats: pro Dienst werden täglich bis zu 50 Personen nachgeschlagen, aber nur Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Durch einen Facebook-Geburtstagsimport wird beim Speichern das Profilfoto einer Person ohne Foto hinzugefügt ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem freigegebenen Personeneintrag geteilt. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer dir und sind nie eine andere Person in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ werden deine Adressen und ihre Quellen aufgeführt. Du kannst sie in **Einstellungen** unter „Konto“ ändern. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite unter **Für dich** angezeigt, aber nur die Wörter, die die Rolle erkennen lassen, etwa eine Berufsbezeichnung. Wenn jemand sagt, dass die Person deine Steuerberaterin oder Kundin ist, reicht das nicht aus. Dafür braucht es auch Belege von deiner Seite, etwa deine eigenen Nachrichten oder Besprechungen mit der Person. Es bleibt nichts offen, bis du etwas bestätigst. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite oder **⋯** in der Zeile unter **Letzte Änderungen** kannst du es korrigieren. The Machine lernt aus deinen Änderungen.

## Was die Machine über eine Person weiß

Informationen über die Person findest du auf ihrer Seite unter **Bekannt über**. Unter „Erkenntnisse“ stehen allgemeine Informationen. Mit **Hinzufügen** kannst du in eigenen Worten weitere Informationen hinzufügen. Für jede Information gibt es ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über die Person** wird daraus wieder eine allgemeine Information unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird sie überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, wird aufgeführt, was deine Machine geändert oder über die Person gelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, eine Information oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es direkt über **⋯** in der jeweiligen Zeile korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** mit den Namen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
