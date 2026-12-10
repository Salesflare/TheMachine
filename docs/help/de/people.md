---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles dazu, wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2421849026b1dece
---
Alle, mit denen du in Kontakt bist, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“, unter der Liste: Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Geschäfts) zählt für die zugehörige Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei älterem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder **Kopieren**, um sie zu kopieren. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Family Fleet oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Auch auf**: weitere Orte, an denen ihr miteinander sprecht. **Slack** öffnet das Slack-Profil der Person oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse, die mit der eigenen Adresse in CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und Firma oder Nachname übereinstimmen.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine formuliert sie neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Außerdem prüft sie jede Zeile zuerst. Normalerweise geschieht das einmal täglich, bei Änderungen an einer Angelegenheit mit der Person, etwa einer neuen Frist oder einer zurückgenommenen Bitte, innerhalb weniger Stunden.

Vage Aussagen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile führt zur Quelle: Nachrichten von einem Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Bei Neuigkeiten zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Bei Meeting-Vorbereitungen wird sie verwendet, aber nur die Zeilen für den jeweiligen Aufgabenbereich (Arbeit oder Privat). Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und deren Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Änderungen an Projekten. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, zuerst das nächste. **Alle anstehenden zeigen** blendet die übrigen ein. Bei einem Meeting wird angezeigt, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder einem Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Auf einer Seite blendet **Team** über dem Verlauf die von Teammitgliedern geteilten Einträge ein, jeweils mit Angabe der Person, von der sie stammen. **Meine** zeigt nur deine Einträge.

### Im Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe aufrufst. Unten befindet sich das Eingabefeld. Eine Chatantwort geht in denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht oben. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Oben in einem E-Mail-Thread steht der Betreff groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe darauf, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **frühere Nachrichten**, um die übrigen zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe oben in einem Chat oder einer E-Mail, wie in WhatsApp, auf **Infos zur Unterhaltung**, um zu sehen, mit wem du schreibst, welche Nummer oder Adresse die Person hat und über welchen Kanal ihr kommuniziert. Dort findest du auch **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), die in den Nachrichten enthaltenen Fotos, Dateien und Links, die Personen sowie alle Organisationen, die der Graph für sie kennt, samt Domains.

Jeder Eintrag öffnet eine eigene Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung an der Stelle zurück, an der du sie verlassen hast, und von dort wieder zur Unterhaltung. Auch der Name eines Absenders in einem E-Mail-Thread öffnet dessen Seite. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben die Gruppe mit ihrem eigenen Namen (ein Slack-Kanal als #name), nicht der Name oder das Foto der zuletzt schreibenden Person. Eine Telegram-Gruppe zeigt dort ihr eigenes Foto. In den Infos stehen zuerst alle Personen, die dort geschrieben haben, neueste zuerst, danach die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, alphabetisch nach Namen. Jede Nachricht zeigt das Foto des Absenders oder dessen Initialen.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, während sie ausgewählt ist, um die Unterhaltung genauso zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten kannst du zwischen Unterhaltungen wechseln.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht ganz unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste einen Zeilenumbruch ein, und die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf dem Handy wird eine Nachricht als eigene Seite geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dabei in deinem Text. Mit dem Symbol vor den Namen kannst du zwischen den drei Optionen wechseln. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Mit dem Zurück-Pfeil kehrst du zum Thread zurück. Dein Text bleibt als Entwurf am Ende erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie während des Schreibens ausgeblendet. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Feld mit einem × zum Entfernen angezeigt. In WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text wird darunter eingefügt. In einer E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread, mit der E-Mail und ihren Anhängen unter deinem Text. Mit dem × kannst du einen Anhang entfernen.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Es wird nichts gesendet, bis du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, stehen dort ebenfalls **Infos zur Unterhaltung** und **In** der jeweiligen App **öffnen**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. In der Aktivität erscheint er wie jede andere Nachricht, die du sendest. Kann er nicht gesendet werden, bleibt er in einer Aufgabe, von der aus du ihn senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und von Teammitgliedern geteilten Nachrichten gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auch auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die mit dir verwandt oder befreundet sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, egal von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben im Bereich „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es in deinem Graph bereits jemanden Ähnlichen gibt, wird diese Person zuerst angezeigt. So kannst du stattdessen die vorhandene Person öffnen. **Hinzufügen** öffnet die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen ändern. Außerdem kannst du festlegen, in welcher Beziehung die Person zu dir steht und ob sie privat oder geschäftlich ist. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben bei Zusammenführungen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben bestehen, auch wenn die Details der Person erneut nachgeschlagen werden, und bleiben auch nach **Zusammenführen** und **Rückgängig** erhalten. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist der Name leer, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Foto hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall gleichzeitig angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie übereinstimmen. Oben im Bereich „Personen“ wird außerdem angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht für eine Zuordnung über zwei Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann zur Zusammenführung vorgeschlagen, wenn es noch eine Verbindung gibt, etwa gemeinsame Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es weitere Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand mit deinem Namen, aber einer Adresse, die nicht dir gehört, wird nie zur Zusammenführung vorgeschlagen. Füge stattdessen unter Einstellungen in [Deine Adressen](settings.md#your-addresses) deine anderen Adressen hinzu.

Wenn nur der Vorname bei unterschiedlichen Domains übereinstimmt, etwa bei „Sam“ und „Sam Lee“, wird eine Zusammenführung nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit dem Namen in einem aus einem Chat erstellten Meeting übereinstimmt oder die Adresse zu einer Person gehört, die du bereits kanntest, aber nur die Person im Chat behauptet, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Stattdessen werden sie als offene Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben mit Bezug zu dieser Person bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit dem Status **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Sendefenster darauf hin, du kannst die Nachricht aber trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass es die Adresse nicht gibt, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Status wird aufgehoben, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie gesendet werden kann.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsdetails](organization-data.md) beschrieben. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens abgefragt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, nie die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** deaktivieren.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Lesen der Website vor dem ersten Meeting sowie die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden werden, zeigt die Seite der Person außerdem ihren Infotext, seit wann sie ihre aktuelle Rolle hat und ihre beiden vorherigen Rollen. Die Vorbereitungen beziehen diese Informationen ebenfalls ein. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch bereits gelesene Informationen ergänzt: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google-Kontakten und Salesflare sowie das Kontaktfoto aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie Jobtitel und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats übernommen: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. Niemand erhält eine Benachrichtigung. Beim Import von Facebook-Geburtstagen wird beim Speichern das Profilbild von Personen ohne Foto hinzugefügt ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag der Person weitergegeben. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie von dir geänderte oder entfernte Fotos werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ sind deine Adressen samt Quelle aufgeführt. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deinen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## In welcher Beziehung die Person zu dir steht

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt, nur mit den Worten, die die Rolle erkennen lassen, etwa einem Titel. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Es braucht auch Hinweise von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit dieser Person. Du musst nichts bestätigen. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite der Person oder über **⋯** neben dem Eintrag unter **Letzte Änderungen** kannst du es korrigieren. Die Machine lernt aus deinen Änderungen.

## Was deine Machine über eine Person weiß

Fakten über eine Person findest du auf ihrer Seite unter **Bekannt über**. Unter **Lernen** werden allgemeine Fakten gesammelt. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Jeder Fakt hat ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über** diese Person wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- **Entfernen** löscht ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts eingeklappt, findest du, was deine Machine geändert oder dazugelernt hat: eine Rolle, den Arbeitsplatz, die Beziehung zwischen zwei Personen, einen Fakt oder eine Projektänderung. Jeder Eintrag nennt Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn ein Eintrag nicht stimmt, kannst du ihn über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über** diese Person oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Einträge angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Bei Personen, deren Informationen deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie unter **Heute 4 Personen aktualisiert** genannt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen.
