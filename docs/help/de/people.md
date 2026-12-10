---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie das Hinzufügen, Bearbeiten, Zusammenführen und Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f1dbdf63ed6cd41e
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundschreiben fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ nimmst du jemanden auf. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter. Siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die zugehörige Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, ältere Kontakte als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du). Siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, sowie **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse und ihre eigene Adresse im CC. Das gilt auch, wenn jemand, mit dem du chattest, über den von dir gesendeten Link einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit Namen aller Beteiligten. The Machine schreibt sie um, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Außerdem prüft sie jede Zeile vorher. In der Regel passiert das einmal am Tag. Wenn sich etwas mit der Person ändert, etwa eine neue Frist oder eine zurückgezogene Bitte, geschieht es innerhalb weniger Stunden.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle. Nachrichten vom selben Tag stehen unter einem gemeinsamen Datum mit ihrer Anzahl und lassen sich zusammen öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Wünschen. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** übergibst du die Zusammenfassung wieder an The Machine.

Die Vorbereitungen für Meetings verwenden diese Zusammenfassung, aber nur die Zeilen aus dem passenden Bereich der Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine und ist für dein Team nicht sichtbar.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, die nächsten zuerst. **Alle anstehenden zeigen** zeigt alle weiteren. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind privat. Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Über dem Verlauf kannst du auf einer Seite mit **Team** Inhalte sehen, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Im Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Unterhaltung, egal ob du ihn im Verlauf, über die Suche, im Posteingang oder bei einer Aufgabe öffnest. Unten befindet sich das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich im Thread. Die neueste Nachricht ist geöffnet. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread verfasst, und **An** und **Betreff** sind bereits ausgefüllt.

Oben im E-Mail-Thread steht der Betreff groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. In langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, Empfänger, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe wie in WhatsApp oben in einem Chat oder einer E-Mail auf **Infos zur Unterhaltung**, um zu sehen, mit wem du schreibst, welche Nummer oder Adresse die Person hat und über welchen Kanal ihr kommuniziert. Dort findest du auch **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), die Fotos, Dateien und Links aus den Nachrichten, die beteiligten Personen sowie alle Organisationen, die der Graph ihnen zuordnet, samt deren Domains.

Jeder Eintrag öffnet eine eigene Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück, an der Stelle, an der du aufgehört hast, und von dort wieder zur Unterhaltung. Auch der Name eines Absenders in einem E-Mail-Thread öffnet dessen Seite. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen wird oben die Gruppe mit ihrem eigenen Namen angezeigt (ein Slack-Kanal als #name), nicht der Name oder das Foto der Person, die zuletzt geschrieben hat. Bei einer Telegram-Gruppe wird dort auch ihr eigenes Foto angezeigt. Unter den Infos stehen zuerst alle Personen, von denen Nachrichten in der Gruppe eingegangen sind, neueste zuerst. Danach folgen die anderen Mitglieder aus WhatsApp, Telegram oder Slack, alphabetisch nach Namen. Bei jeder Nachricht siehst du das Foto des Absenders oder dessen Initialen.

Öffne im Posteingang eine Unterhaltung auf dieselbe Weise: Klicke oder tippe auf eine Zeile oder drücke die Eingabetaste. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Auch Unterhaltungen, auf die du hier nicht antworten kannst, lassen sich zum Lesen öffnen. Unten steht dann der Grund, zum Beispiel dein eigener Beitrag in einem Slack-Kanal, da Antworten von hier aus nur an eine Person gehen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalttaste+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du gerade ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail befinden sich unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, und neben der Antwort wird dein Foto angezeigt. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort im gesamten Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text wird als Entwurf gespeichert. Über das Papierkorbsymbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du über den Zurück-Pfeil zum Thread zurück. Dein Text bleibt als Entwurf am Ende des Threads erhalten. Um ihn zu verwerfen, wähle **Entwurf verwerfen** unter ⋮.

Zum Senden einer Datei drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben zur Seite geschoben. Dateien werden über WhatsApp und E-Mail gesendet. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Tippe auf das ×, um sie zu entfernen. Über WhatsApp lässt sich eine Datei pro Nachricht senden, und dein Text steht darunter. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um ihn an jemand anderen zu senden. Die Nachricht wird als neue E-Mail und nicht im Thread gesendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit dem × entfernst du einen Anhang.

Drücke auf den Glitzer (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Gesendet wird erst, wenn du auf Senden drückst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für später erhalten. In der Aktivität wird er wie jede gesendete Nachricht angezeigt. Kann die Nachricht nicht gesendet werden, bleibt sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auch auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben auf der Seite „Personen“ oder **+** in der oberen Leiste auf dem Handy fügst du eine Person hinzu. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Gibt es in deinem Graph bereits jemanden, der dazu passen könnte, zeigt das Formular diese Person zuerst an, damit du stattdessen deren Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen einer Person sowie ihre Rolle für dich und die Einstellung „Arbeit“ oder „Privat“ ändern. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben bei Zusammenführungen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** verwirft sie.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen oder Personen mit **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist der Name leer, wird der Name aus den Nachrichten wieder eingesetzt.

Um das Bild zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Bild der Person oder **Bild entfernen**. Bevor du das Bild speicherst, kannst du es zuschneiden: Ziehe es, um es im Kreis zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Bild überall übernommen. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie zusammengeführt werden sollen. Oben auf der Seite „Personen“ siehst du, wie viele mögliche Duplikate es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Sobald es nichts mehr zu prüfen gibt, wird die Liste ausgeblendet.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name allein reicht bei unterschiedlichen Domains nie aus, da jede Person einen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zusammengeführt, wenn es weitere Verbindungen gibt, zum Beispiel gemeinsame Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, etwa dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen unter Einstellungen die anderen Adressen hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn nur der Vorname bei unterschiedlichen Domains übereinstimmt, wie bei „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Stimmt nur der Vorname mit einem Meeting überein, das über einen Chat erstellt wurde, oder gehört die Adresse zu einer Person, die du bereits kanntest, und behauptet nur die Person im Chat, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt, sondern als mögliche Übereinstimmung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite der zusammengeführten Person wird unter **Zusammengeführt aus** angezeigt, warum. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: der Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, etwa durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Diese Aktion kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird bei der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person wird an erster Stelle angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Sendefenster darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche zu drei vorübergehenden Fehlern kommt. Der Hinweis wird entfernt, sobald die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt werden kann.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens abgefragt. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Deaktiviere diese Funktion unter **Einstellungen** im Bereich Sicherheit: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Lesen der Website vor einem ersten Meeting sowie die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zu einer Person findet, zeigt ihre Seite auch den Infotext, an, seit wann sie ihre aktuelle Rolle hat und welche zwei Rollen sie davor hatte. Auch die Meetingvorbereitung liest diese Informationen. Den Infotext verwendet sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die bereits in anderen Quellen stehen: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto von LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deinem Unternehmen und von deinen Outlook-Kontakten sowie Jobtitel und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram kommen über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats: bis zu 50 pro Tag und App, nur für Personen, die bereits in deinem Graph sind. Es wird nichts an sie gesendet. Beim Import von Facebook-Geburtstagen wird das Profilbild einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie des Arbeitsfotos mit dem geteilten Eintrag einer Person geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen samt Quelle. Ändere sie unter **Einstellungen** im Bereich Konto. Um deine Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Rolle für andere

Rollen, die deine Machine aus deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die die Rolle erkennen lassen, etwa einem Titel. Es reicht nicht, wenn jemand sagt, dass er dein Buchhalter oder Kunde ist. Dafür braucht es auch etwas von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Du musst nicht erst zustimmen. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** neben dem Eintrag unter **Letzte Änderungen** korrigieren. Deine Machine lernt aus deinen Änderungen.

## Was deine Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Über die Person**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über die Person** wird daraus wieder eine allgemeine Erkenntnis unter **Lernen**, **Fakten**.
- **Entfernen** löscht den Fakt überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, werden Änderungen und neue Erkenntnisse deiner Machine angezeigt: eine Rolle, ein Arbeitsort, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Stimmt ein Eintrag nicht, kannst du ihn über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
