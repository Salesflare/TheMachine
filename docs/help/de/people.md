---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie das Hinzufügen, Bearbeiten, Zusammenführen oder Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8da60a83ad4a3ee
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert und aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ fügst du sie hinzu. Felder, Tags und Importe funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die jeweilige Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei älterem Kontakt steht dort ein Datum. Fahre mit der Maus darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder tippe auf **Kopieren**. Hier wird auch der **Geburtstag** mit der Quelle angezeigt (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Familie oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse zusammen mit ihrer persönlichen Adresse in CC. Auch wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was beschlossen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung um, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist. Außerdem prüft The Machine jede Zeile vorher. Meistens geschieht das einmal am Tag, bei Änderungen an einer Sache mit der Person, etwa einer neuen Frist oder einer zurückgenommenen Bitte, innerhalb weniger Stunden.

Vage Aussagen lässt The Machine weg. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle. Nachrichten von einem Tag teilen sich ein Datum mit der Anzahl der Nachrichten und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Meeting-Vorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite zu einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle anzeigen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** siehst du die übrigen. Bei einem Meeting werden alle Teilnehmenden angezeigt, jede Person nur einmal. Meetings mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar: Im Team Graph wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Über der Timeline auf einer Seite kannst du mit **Team** die von Teammitgliedern geteilten Einträge einblenden. Bei jedem Eintrag steht, von wem er stammt. Mit **Meine** siehst du nur deine eigenen Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst. Das gilt für den Verlauf, die Suche, den Posteingang und eine Aufgabe. Unten befindet sich das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread mit der neuesten Nachricht ganz oben. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet, und **An** sowie **Betreff** sind bereits ausgefüllt.

In einem E-Mail-Thread steht der Betreff oben groß, und jede Nachricht wird als Karte angezeigt. Die neueste Nachricht steht oben auf dem Bildschirm. Ältere Nachrichten sind zu einer Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und das Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopf auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf einem Handy werden sie als eigene Ansicht geöffnet. Scrolle nach unten, um die folgenden Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (mit **Erledigte anzeigen**), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name (bei einem Slack-Kanal zum Beispiel #name). WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten stammen, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, während sie ausgewählt ist, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links, während die Unterhaltung daneben geöffnet wird. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um in der Unterhaltung zu schreiben, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Neben der Uhrzeit deiner gesendeten WhatsApp-Nachrichten siehst du [Häkchen für Zustellung und Lesen](whatsapp.md#what-it-reads). Andere Apps zeigen diese Häkchen nicht.

Im Posteingang mit nebeneinander angezeigten Bereichen stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar und erscheinen deshalb nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, der Unterhaltungskopf und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, auf einen Namen im E-Mail-Kopf oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn es ein Profil gibt, wird es im Graph geöffnet. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Wenn es kein Profil gibt, öffnet sich beim Klick auf den Namen ein Menü. Dort stehen, falls vorhanden, die Adresse oder Telefonnummer. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Liste im Posteingang steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du auf dem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke die Esc-Taste, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person neben dem App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm aus. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf einem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy wird eine Nachricht als eigener Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste an der Stelle zurückzukehren, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** blendest du Bcc und den Betreff ein. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar und dein Foto steht daneben. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem gibt es **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort über das ganze Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol verwirfst du ihn. Danach kannst du ihn einige Sekunden lang mit **Rückgängig** wiederherstellen.

Auf einem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, führt dich der Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, klicke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben zur Seite geschoben. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Mit × kannst du sie entfernen. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text steht darunter. Bei einer E-Mail sind bis zu fünf Dateien möglich.

Klicke unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × kannst du einen Anhang entfernen.

Klicke auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ klickst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In … öffnen** in der jeweiligen App (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In … öffnen**.

Im Posteingang und in einem Unterhaltungsfenster sind **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang ist. Dadurch wird dieselbe Nachricht dort geöffnet. Über die Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der du die Unterhaltung geöffnet hast.

Nach dem Senden bleibt die Unterhaltung geöffnet. Deine Nachricht erscheint sofort unten rechts mit dem Status „Wird gesendet …“, bis sie gesendet wurde. Wenn das Senden fehlschlägt, steht dort **Nicht gesendet**. Klicke auf **Erneut versuchen**, um die Nachricht noch einmal zu senden. Sie bleibt in der Unterhaltung sichtbar, wenn du sie später öffnest, noch bevor die App selbst synchronisiert wurde.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Er erscheint unter „Aktivität“ wie jede Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, wartet sie in einer Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und von Teammitgliedern geteilten Nachrichten gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl unter **Bearbeiten** hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team erhält keinen Zugriff auf private Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf einem Handy kannst du jemanden hinzufügen. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen deren Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen sowie die Rolle der Person für dich und ihre Zuordnung zu Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten verwendet.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor du es speicherst, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom über den Schieberegler, das Mausrad oder eine Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen vielleicht dieselbe sind, wirst du auf ihrer Seite gefragt, ob sie dieselbe Person sind. Oben in „Personen“ siehst du, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie mit all ihren Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Wenn es nichts mehr zu prüfen gibt, wird die Liste ausgeblendet.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da ihn jede Person eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zusammen als Vorschlag angezeigt, wenn noch etwas anderes sie verbindet, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei nur einem Vornamen wie „Sam“ und „Sam Lee“ braucht es weitere Übereinstimmungen: dasselbe Unternehmen, dieselbe Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt außerhalb deines Unternehmens und ein persönlicher Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage aufgelistet.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** werden sie sofort wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alles entfernt, was deine Machine über sie weiß: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben mit der Person bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden zurückkommt, wird bei der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Versandfenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gab. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt wie [Organisationsdaten](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst das unter **Einstellungen** im Bereich „Sicherheit“ ausschalten: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Auslesen von Websites vor einem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden werden, zeigt die Seite außerdem den Infotext der Person, seit wann sie in ihrer aktuellen Rolle ist und ihre beiden vorherigen Rollen. Auch die Vorbereitungen verwenden diese Informationen. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Weitere Angaben zu deinen Kontakten stammen aus Quellen, die sie bereits gelesen haben: Jobtitel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Fahre mit der Maus über die Zeile unter dem Namen, um zu sehen, woher die Information stammt.

Outlook fügt Fotos von Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Jobtitel und Unternehmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos von Personen auf WhatsApp und Telegram kommen über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats: jeweils bis zu 50 Abfragen pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen zählen zum selben Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilfoto einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines beruflichen Fotos mit dem geteilten Eintrag der Person angezeigt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ findest du deine Adressen mit der jeweiligen Quelle. Ändere sie unter „Einstellungen“ im Bereich „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Rolle für die Person

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die auf die Rolle hinweisen, zum Beispiel ein Titel. Wenn jemand sagt, dass er oder sie deine Buchhaltung macht oder dein Kunde ist, reicht das nicht. Dazu braucht es auch etwas von deiner Seite, etwa deine Nachrichten oder Meetings mit der Person. Es wartet nichts auf deine Bestätigung. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite der Person oder **⋯** in der jeweiligen Zeile unter **Letzte Änderungen** kannst du es korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ werden allgemeine Erkenntnisse gespeichert. Mit **Hinzufügen** kannst du in deinen eigenen Worten weitere Fakten ergänzen. Zu jedem Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du den Fakt direkt ändern.
- Mit **Nicht über diese Person** wird daraus wieder eine allgemeine Erkenntnis unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird der Fakt überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, siehst du, was deine Machine über sie geändert oder gelernt hat: eine Rolle, den Arbeitsort, die Beziehung zwischen zwei Personen, einen Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei einer Person, die deine Machine heute aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** und nennt die Personen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
