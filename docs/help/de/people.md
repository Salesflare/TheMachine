---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 11427303b56ad46a
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich, aber jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsamer Posteingang (info@, Kundenservice, der Name eines Geschäfts) zählt zu der jeweiligen Organisation und nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen das Foto, der Name, die Berufsbezeichnung, die Organisation und der Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei älterem Kontakt als Datum. Fahre mit der Maus darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer, um anzurufen, oder auf eine Adresse, um zu schreiben. Du kannst sie auch **Kopieren**. Der **Geburtstag** steht ebenfalls hier, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob es ein Arbeits- oder Privatkontakt ist und ob sie zu deiner Familie oder deinem Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder den neuesten Slack-Thread mit ihr.
- Die **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass es dieselbe Person ist, zum Beispiel bei einer geschäftlichen E-Mail-Adresse mit der eigenen Adresse in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Jede Zeile wird vorher geprüft. Normalerweise passiert das einmal am Tag, bei einer Änderung in einer Angelegenheit mit der Person aber innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Anfrage zurückgezogen wird.

Vage Aussagen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, gibt es keine Zusammenfassung. Jede Zeile verweist auf ihre Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit der Anzahl der Nachrichten und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten verfassen. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung zurück.

Meeting-Vorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich dieser Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle auswählen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** werden auch die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war. Jede Person wird nur einmal aufgeführt. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar: Im Graph des Teams erscheinen nur Inhalte, die nach deinen Freigabeeinstellungen geteilt werden dürfen. Auf einer Seite kannst du über dem Verlauf **Team** auswählen, um geteilte Inhalte von Teammitgliedern zu sehen. Bei jedem Eintrag steht, von wem er stammt. Unter **Meine** siehst du nur deine eigenen Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn aus dem Verlauf, der Suche, dem Posteingang oder einer Aufgabe öffnest. Unten befindet sich das Eingabefeld. Eine Chat-Antwort geht an denselben Chat in LinkedIn, WhatsApp, Slack und anderen Diensten.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht oben. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, und **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff oben in großer Schrift. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, Empfänger, CC und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe auf den Namen, das Foto oder eine freie Stelle in der Kopfzeile eines Chats oder einer E-Mail, um **Infos zur Unterhaltung** zu öffnen. Du findest den Eintrag auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf einem Handy erscheinen sie auf einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem die Unterhaltung stattfindet, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (mit **Erledigte anzeigen**), Fotos, Dateien, Links, Personen und Organisationen samt Domains.

Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück, genau an die Stelle, an der du aufgehört hast, und von dort wieder zur Unterhaltung. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, wird dessen Seite ebenfalls geöffnet. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Unterhaltung, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, sofern verfügbar, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen zuletzt Nachrichten eingegangen sind, danach die übrigen Mitglieder, die der Dienst aufführt, nach Namen sortiert. Bei jeder Nachricht wird das Foto oder werden die Initialen des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht der Grund unten.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du in das Feld schreiben, um eine Nachricht in der Unterhaltung zu posten, oder bei einer Nachricht **Im Thread antworten** auswählen. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Neben der Uhrzeit deiner gesendeten WhatsApp-Nachrichten werden [Häkchen für Zustellung und Lesen](whatsapp.md#what-it-reads) angezeigt. Andere Apps zeigen diese Häkchen nicht.

Wenn nur der Teil vor dem @ in einer E-Mail-Adresse als Name dient, werden im Posteingang, in der Kopfzeile der Unterhaltung und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Falls sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem Symbol der App, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf einem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eingeht, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste an der Stelle zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail hinter **•••** stehen unter deinem Text.

Auf einem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar und daneben steht dein Foto. Die Namen stehen in einer Zeile. Klicke darauf, um „An“, „Cc“ und „Bcc“ zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort über dem ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol verwirfst du ihn; einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf einem Handy oder nach **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat verschwindet sie beim Schreiben. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld mit einem × zum Entfernen angezeigt. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text steht darunter. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Mit dem × kannst du einen Anhang entfernen.

Drücke auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bis du auf „Senden“ drückst. Über das Menü **⋮** oben rechts kannst du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden** auswählen. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn sich die Unterhaltung dort befindet. Damit wird dieselbe Nachricht im Posteingang geöffnet. Über die Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Nachdem du auf „Senden“ gedrückt hast, bleibt die Unterhaltung geöffnet. Deine Nachricht erscheint sofort unten rechts mit dem Hinweis „Wird gesendet …“, bis sie gesendet wurde. Wenn das nicht klappt, wird **Nicht gesendet** angezeigt. Drücke auf **Erneut versuchen**, um die Nachricht noch einmal zu senden. Wenn du die Unterhaltung später öffnest, ist sie weiterhin dort zu sehen, noch bevor die App selbst sie synchronisiert.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Er erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, wartet sie in einer Aufgabe darauf, dass du sie von dort sendest.

**Antworten** wird nur dort angezeigt, wo The Machine eine Antwort senden kann. Für Meetings, Benachrichtigungen und geteilte Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in der Personenliste oder **+** in der oberen Leiste auf einem Handy kannst du eine Person hinzufügen. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, die Berufsbezeichnung, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen sowie die Rolle der Person für dich und die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** verwirft sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden und nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor es gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis an die gewünschte Stelle und passe den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in der Personenliste steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie mit all ihren Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Entscheidung wird kurz bei dem Paar angezeigt, danach verschwindet es aus der Liste. Wenn es nichts mehr zu prüfen gibt, wird die Liste ausgeblendet.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei verschiedenen Domains nie aus, da jede Person einen Namen eingeben kann. Zwei Adressen von unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es einen weiteren Zusammenhang gibt, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht dir gehört, deinen Namen verwendet, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen unter „Einstellungen“ deine weiteren Adressen hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, wie bei „Sam“ und „Sam Lee“, werden die Personen nur dann zum Zusammenführen vorgeschlagen, wenn sie dieselbe Telefonnummer oder dasselbe LinkedIn-Profil haben.

Wenn nur ein Vorname zu einem Meeting passt, das aus einem Chat erstellt wurde, oder die Adresse einer Person gehört, die du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deiner Firma und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Stattdessen erscheinen sie als offene Frage.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person wird unter **Zusammengeführt aus** angezeigt, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: der Eintrag, Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben mit der Person bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen, in der ihr Name oder ihre Adresse steht. Dieser Vorgang kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendefenster. Du kannst die Nachricht trotzdem senden.

Eine Nachricht gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an diese Adresse zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Ort wie bei [Organisationsangaben](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur der Name und die Firmendomain verwendet. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ ausschalten: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Auslesen der Website vor dem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden werden, zeigt die Seite der Person auch den Infotext, seit wann sie in ihrer aktuellen Rolle ist und ihre beiden vorherigen Rollen. Auch Vorbereitungen greifen darauf zurück. Der Infotext wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden mit Informationen ergänzt, die die jeweiligen Dienste bereits gelesen haben: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, sofern Salesflare selbst eines gespeichert hat. Fahre mit der Maus über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden Berufsbezeichnungen und Firmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung abgerufen: pro Dienst bis zu 50 Abfragen am Tag, und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilbild einer Person ohne Foto hinzugefügt, sobald du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) eines Work Fleet wird eine kleine Kopie eines Arbeitsfotos mit dem geteilten Personeneintrag gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer anderen Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen samt ihrer Quelle aufgeführt. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine aus deinen Nachrichten erkennt, erscheinen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die auf die Rolle hinweisen, zum Beispiel einer Berufsbezeichnung. Wenn jemand sagt, dass die Person dein Steuerberater oder Kunde ist, reicht das nicht aus. Dafür braucht es auch Informationen von deiner Seite, etwa Nachrichten oder Meetings mit der Person. Die Machine wartet nicht auf deine Bestätigung. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über eine Person weiß

Fakten über die Person stehen auf ihrer Seite unter **Über die Person bekannt**. Unter „Lernen“ werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Jeder Fakt hat ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über die Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen** und **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine dazu: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Änderung bei einem Projekt. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht außerdem **Heute wurden 4 Personen aktualisiert** und ihre Namen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen.
