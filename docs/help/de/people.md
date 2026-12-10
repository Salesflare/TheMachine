---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: e85f06a458922f53
---
Alle, mit denen du Kontakt hast, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, solange du nicht antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Eigenname eines Geschäfts) zählt für die Organisation, nicht als Person. Das gilt auch, nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr Kontakt habt ("Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt."). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe darauf, um anzurufen oder zu schreiben, oder tippe auf **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen ihr miteinander kommuniziert. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) und ihren **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, etwa eine geschäftliche E-Mail-Adresse mit der persönlichen Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Falls die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: Was entschieden, erfragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich Kontakt hast, und prüft vorher jede Zeile. Normalerweise einmal am Tag, bei Änderungen an einer Sache mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder wenn eine Anfrage zurückgezogen wird.

Vage Zeilen werden weggelassen. Gibt es nichts Konkretes zu sagen, gibt es keine Zusammenfassung. Jede Zeile verweist auf ihre Quelle: Nachrichten von einem Tag werden unter einem gemeinsamen Datum mit ihrer Anzahl angezeigt und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Bei Vorbereitungen für Meetings werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Die Filterchips oben zeigen jeweils eine Quelle. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, zuerst das früheste. Mit **Alle anstehenden zeigen** siehst du die übrigen. Bei einem Meeting wird angezeigt, wer dabei war, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Mit **Team** über dem Verlauf werden auf einer Seite auch Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn über den Verlauf, die Suche oder den Posteingang öffnest. Unten findest du das Eingabefeld. Eine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet. Eine E-Mail, auf die du antworten kannst, wird in ihrem Thread geöffnet, die neueste Nachricht zuerst. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet, und die Felder **An** und **Betreff** sind bereits ausgefüllt.

Oben in einem E-Mail-Thread steht der Betreff groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **frühere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Von, An, Cc und das Datum anzuzeigen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe wie in WhatsApp oben in einem Chat oder einer E-Mail auf **Infos zur Unterhaltung**, um zu sehen, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal. Dort findest du auch **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), die Fotos, Dateien und Links aus den Nachrichten, die Personen sowie alle Organisationen, die der Graph ihnen zuordnet, mit ihren Domains.

Jeder Eintrag öffnet die zugehörige Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück, genau dorthin, wo du aufgehört hast, und von dort zurück zur Unterhaltung. Mit einem Absendernamen in einem E-Mail-Thread öffnest du ebenfalls dessen Seite. Personen, die der Graph noch nicht kennt, haben keinen Link.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen wird oben die Gruppe mit ihrem eigenen Namen angezeigt, bei einem Slack-Kanal etwa als #name. Angezeigt wird weder der Name noch das Foto der Person, die zuletzt geschrieben hat. Eine Telegram-Gruppe zeigt dort ihr eigenes Foto. In den Infos werden zuerst alle Personen aufgeführt, von denen zuletzt Nachrichten in der Gruppe eingegangen sind, danach die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, alphabetisch nach Namen. Jede Nachricht zeigt das Foto des Absenders oder dessen Initialen.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf einem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf einem Handy wird eine Nachricht als eigener Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder nutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** werden Bcc und der Betreff angezeigt. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text, hinter **•••**.

Mit dem Zurück-Pfeil kehrst du zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Tippen ausgeblendet. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats senden nur Text. Jede Datei wird über dem Feld mit einem × zum Entfernen angezeigt. Über WhatsApp wird pro Nachricht eine Datei gesendet, dein Text steht darunter. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über das × kannst du einen Anhang entfernen.

Drücke auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Es wird nichts gesendet, bis du auf Senden drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App **öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** der App **öffnen**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später erhalten. Er erscheint wie jede gesendete Nachricht unter „Aktivität“. Kann er nicht gesendet werden, wartet er in einer Aufgabe darauf, dass du ihn von dort aus sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die mit dir verwandt oder befreundet sind (etwa deine Frau oder dein Vater), als privat eingestuft, egal über welche Adresse sie schreiben. Dein Team erhält keine privaten Kontakte.

## Jemanden hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf einem Handy in der oberen Leiste auf **+**. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Über **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten mit ihr gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Eine Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen ändern. Außerdem kannst du festlegen, welche Rolle die Person für dich hat und ob sie ein Arbeits- oder Privatkontakt ist. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf. Du kannst **Bild hochladen**, ein gefundenes Foto der Person auswählen oder **Bild entfernen**. Vor dem Speichern kannst du das Foto zuschneiden: Ziehe es im Kreis an die gewünschte Stelle und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Ziehbewegung an, bis das ganze Bild hineinpasst. Große Fotos vom Handy werden automatisch verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, wirst du auf ihrer Seite gefragt, ob sie identisch sind. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden die Personen unter **Gleiche Person?** geöffnet. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz bei dem Paar angezeigt, dann verschwindet es aus der Liste. Sobald es nichts mehr zu prüfen gibt, wird die Liste ausgeblendet.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird niemals als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jeder kann denselben Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn noch etwas anderes darauf hindeutet, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein ("Sam" und "Sam Lee") braucht es weitere Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird niemals vorgeschlagen. Füge stattdessen deine weiteren Adressen unter Einstellungen hinzu, unter [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel "Sam" und "Sam Lee", werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname mit einer Person übereinstimmt, die ein Meeting über einen Chat erstellt hat, oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird niemals mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als möglicher Treffer aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine von ihnen und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Eine Person dauerhaft löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Die Person und alle Informationen, die deine Machine über sie kennt, werden entfernt: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, sowie Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird neben der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person rückt nach vorn. Neue Entwürfe werden nicht an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendefenster, du kannst die E-Mail aber trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach 3 vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer geschäftlichen Adresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsangaben](organization-data.md) beschrieben. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain ihres Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst das in **Einstellungen** unter „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) ausgeschaltet.

Mit dieser Einstellung wird auch das Lesen der Website vor einem ersten Meeting und die Websuche ausgeschaltet (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden wurden, zeigt die Seite der Person auch ihren Infotext, an, seit wann sie ihre aktuelle Rolle innehat, und ihre zwei vorherigen Rollen. Diese Angaben werden auch für Vorbereitungen verwendet. Der Infotext wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch bereits abgerufene Angaben ergänzt: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, falls es dort selbst gespeichert ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung abgerufen: jeweils bis zu 50 pro Tag, und nur für Personen, die bereits in deinem Graph sind. Es wird nichts an sie gesendet. Ein Import von Facebook-Geburtstagen fügt das Profilfoto einer Person hinzu, wenn du es speicherst und die Person noch kein Foto hat ([Routinen](routines.md)). Alle Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden niemals geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, einschließlich Aliassen, gehören immer zu dir und niemals zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ werden deine Adressen mit ihrer jeweiligen Quelle aufgeführt. Ändere sie in den **Einstellungen** unter „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Rolle für die Person

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt, mit nur den Worten, die die Rolle ausdrücken, etwa einem Titel. Wenn jemand sagt, die Person sei deine Buchhalterin oder Kundin, reicht das nicht. Es braucht auch Hinweise von dir, etwa in deinen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Ist etwas falsch, kannst du es über **Bearbeiten** auf der Seite der Person oder über **⋯** bei der Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über jemanden weiß

Fakten über die Person stehen auf ihrer Seite unter **Über diese Person bekannt**. Unter „Lernen“ bleiben allgemeine Angaben. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- **Entfernen** löscht den Fakt überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Änderungen und Erkenntnisse, die deine Machine dazu hinzugefügt hat: eine Rolle, ein Arbeitsplatz, die Verbindung zwischen zwei Personen, ein Fakt oder eine Änderung an einem Projekt. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Platz zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei jemandem, dessen Angaben deine Machine heute aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht **Heute 4 Personen aktualisiert** und es werden die Namen angezeigt. Siehe [The Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt.
