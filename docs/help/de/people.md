---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1e0a27f5153e6248
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie erscheinen unter „Verborgene Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand zur Liste hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsam genutztes Postfach (info@, Kundenservice oder der Name eines Geschäfts) zählt für die Organisation, nicht als Person. Das gilt auch, nachdem du an diese Adresse geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegenden Kontakten steht dort ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Hier steht auch der **Geburtstag** und woher er stammt (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein geschäftlicher oder privater Kontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: an welchen anderen Orten du mit der Person sprichst. **Slack** öffnet sie in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen die Person gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören. Das kann zum Beispiel eine geschäftliche E-Mail-Adresse sein, bei der die persönliche Adresse der Person in CC steht. Auch wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit allen Beteiligten. The Machine formuliert sie neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Jede Zeile wird vorher geprüft. Normalerweise passiert das einmal täglich, bei einer Änderung in einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder einer zurückgezogenen Anfrage.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag teilen sich ein Datum mit der Anzahl der Nachrichten. Sie lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Vorbereitungen für Meetings verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe, Arbeit oder Privat. Sie bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, mit den neuesten Einträgen zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen ganz oben unter **Demnächst**, mit dem frühesten zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen zulassen. Mit **Team** über dem Verlauf auf einer Seite werden auch von Teammitgliedern freigegebene Einträge angezeigt. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst. Das funktioniert über den Verlauf, die Suche, den Posteingang oder eine Aufgabe. Unten findest du das Eingabefeld. Deine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Die neueste Nachricht ist geöffnet. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet. **An** und **Betreff** sind bereits ausgefüllt.

In einem E-Mail-Thread steht der Betreff oben groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile zusammengeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopfbereich auf den Namen, das Foto oder den leeren Bereich, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung angezeigt. Auf einem Handy öffnen sie sich als eigener Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben der Unterhaltung (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung an der Stelle zurück, an der du warst, und danach zur Unterhaltung. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, öffnet sich ebenfalls dessen Seite. Personen, die The Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name (ein Slack-Kanal wird als #name angezeigt). WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ werden zuerst die Personen aufgelistet, von denen Nachrichten stammen, die neuesten zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, nach Namen sortiert. Bei jeder Nachricht wird das Foto oder werden die Initialen des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du in das Feld schreiben, um etwas in der Unterhaltung zu posten, oder bei einer Nachricht **Im Thread antworten** auswählen. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** gedrückt hast, erscheint deine Nachricht unten.

Wenn ein Name nur aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, der Kopfbereich der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein in The Graph bekannter Name wird weiterhin als Name angezeigt.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Ist sie nicht erreichbar, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf einem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy öffnet sich eine Nachricht als eigener Bildschirm. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor befindet sich dabei bereits im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um seine Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, und daneben wird dein Foto angezeigt. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang kannst du zwischen „Antworten“, „Allen antworten“ und „Weiterleiten“ wechseln. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit öffnest du die Antwort im ganzen Fenster.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol kannst du ihn verwerfen. Einige Sekunden lang steht dir **Rückgängig** zur Verfügung.

Auf einem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt dabei am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du mit der danebenliegenden Kamera ein Foto aufnehmen. In einem Chat verschwindet sie beim Tippen. Dateien werden über WhatsApp und E-Mail gesendet. Andere Chats senden nur Text. Jede Datei erscheint über dem Eingabefeld. Mit dem × kannst du sie entfernen. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text wird darunter eingefügt. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit dem × kannst du einen Anhang entfernen.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bis du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Damit wird dieselbe Nachricht dort geöffnet. Über die Zurück-Schaltfläche deines Browsers gelangst du zurück zu der Seite, von der du die Unterhaltung geöffnet hast.

Nachdem du auf „Senden“ gedrückt hast, bleibt die Unterhaltung geöffnet. Deine Nachricht erscheint sofort unten rechts. Bis sie gesendet wurde, steht dort „Wird gesendet …“. Wenn sie nicht gesendet werden kann, steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um sie noch einmal zu senden. Wenn du die Unterhaltung später öffnest, ist die Nachricht dort weiterhin zu sehen, noch bevor die App selbst sie synchronisiert.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für später erhalten. In der Aktivität wird er wie jede andere Nachricht angezeigt, die du sendest. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, wartet sie in einer Aufgabe. Von dort kannst du sie senden.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Meetings, Benachrichtigungen und von Teammitgliedern geteilte Nachrichten haben diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** zeigen Personen nach ihrem Typ an, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (eine Ehefrau, ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf einem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und eine Organisation an. Wenn es in The Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt. Du kannst dann stattdessen ihre Seite öffnen. **Hinzufügen** öffnet die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden und nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist der Name leer, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto der Person oder **Bild entfernen**. Bevor du es speicherst, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** geöffnet. **Zusammenführen** führt sie mit all ihren Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz bei dem Paar angezeigt, danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da jeder einen beliebigen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zusammen als Vorschlag angezeigt, wenn etwas anderes auf sie verweist, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand mit deinem eigenen Namen und einer Adresse, die nicht dir gehört, wird nie als Vorschlag angezeigt. Füge stattdessen deine anderen Adressen unter **Einstellungen** und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei verschiedenen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden sie nur mit derselben Telefonnummer oder demselben LinkedIn-Profil als Vorschlag angezeigt.

Wenn nur ein Vorname zu einem aus einem Chat erstellten Meeting passt oder die Adresse einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse, wie info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als offene Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** werden sie sofort wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Die Person und alles, was deine Machine über sie weiß, werden entfernt: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben mit Bezug zu dieser Person bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, etwa durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird neben der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse dieser Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendefenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach 3 vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an diese Adresse erfolgreich gesendet wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn und Ort nachgeschlagen, wie unter [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden für die Suche nur ihr Name und die Domain ihres Unternehmens verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) ausgeschaltet.

Diese Einstellung schaltet außerdem das Lesen der Website vor einem ersten Meeting und die Websuche aus (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite der Person auch ihren Infotext, seit wann sie ihre aktuelle Rolle hat und die zwei Rollen davor. Auch Vorbereitungen verwenden diese Informationen. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden durch Informationen ergänzt, die sie bereits gelesen haben: einen Titel, eine Telefonnummer und Zeitzone aus Slack, eine Biografie und einen Ort aus X, eine Überschrift und ein Foto aus LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn Salesflare eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um zu sehen, woher die Information stammt.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten hinzu, ebenso wie Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und deine Telegram-Chat-Verbindung abgerufen: jeweils bis zu 50 Abfragen pro Tag und nur für Personen, die bereits in The Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilfoto einer Person ohne Foto hinzugefügt, sobald du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem freigegebenen Eintrag einer Person geteilt. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in The Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine aus deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die auf die Rolle hinweisen, zum Beispiel ein Titel. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch etwas von dir, etwa deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Ist die Information falsch, kannst du sie mit **Bearbeiten** auf der Seite der Person oder mit **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten hinzufügen. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** wird er wieder zu einem allgemeinen Fakt und erscheint unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts eingeklappt, stehen Informationen, die deine Machine geändert oder gelernt hat: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas falsch ist, kannst du es direkt über **⋯** in der Zeile korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seine vorherige Stelle zu verschieben. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** mit ihren Namen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person.
