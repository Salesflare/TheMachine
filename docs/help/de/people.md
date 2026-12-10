---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f78ab9daf196f6fe
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand in die Liste aufgenommen. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt zur entsprechenden Organisation und nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Sprecht täglich · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegendem Kontakt steht dort ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**, um sie zu kopieren. Hier steht auch der **Geburtstag**, mit Angabe der Quelle (Google Kontakte, Google Calendar, Facebook, deine Notizen oder du selbst): siehe [The Graph](graph.md#birthday).
- **Mit dir**: wer die Person für dich ist, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. Über **Slack** öffnest du die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine Arbeitsadresse mit der persönlichen Adresse in CC. Oder wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen einige kurze Zeilen dazu, was beschlossen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du tatsächlich in Kontakt bist. Außerdem prüft sie jede Zeile. Normalerweise passiert das einmal täglich, bei einer Änderung in einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder einer zurückgezogenen Bitte.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zur Quelle: Nachrichten vom selben Tag werden mit einem Datum und ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung in deinen eigenen Worten. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Bei Meeting-Vorbereitungen werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team kann sie nicht sehen.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, sortiert vom Neuesten zum Ältesten: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben wird jeweils eine Quelle angezeigt. Über **Mehr anzeigen** lädst du ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, zuerst das nächste. Mit **Alle anstehenden zeigen** siehst du die übrigen. Bei einem Meeting werden alle Teilnehmenden angezeigt, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams wird nur angezeigt, was deine Freigaberegeln erlauben. Über **Team** oberhalb des Verlaufs auf einer Seite werden die Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche oder im Posteingang öffnest. Unten findest du das Eingabefeld. Eine Chat-Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten. Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet. Unter der neuesten Nachricht findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread verfasst, mit ausgefüllten Feldern **An** und **Betreff**.

Ein langer E-Mail-Thread öffnet sich mit der neuesten Nachricht oben und zeigt die erste und die letzte Nachricht. Klicke zwischen ihnen auf **frühere Nachrichten**, um die übrigen zu sehen.

Tippe wie in WhatsApp oben in einem Chat oder einer E-Mail auf **Infos zur Unterhaltung**, um zu sehen, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal, außerdem **Profil** und **Neue Aufgabe**. Darunter stehen die dazugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), die Fotos, Dateien und Links aus den Nachrichten, die Personen sowie alle Organisationen, die der Graph für sie kennt, samt Domains.

Jeder Eintrag öffnet seine eigene Seite. Über „Zurück“ kehrst du zur Unterhaltung zurück. Auch der Name eines Absenders in einem E-Mail-Thread öffnet die Seite. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben die Gruppe, nicht das Foto eines einzelnen Mitglieds. Unter den Infos werden alle angezeigt, von denen dort Nachrichten zu sehen sind. Bei jeder Nachricht steht das Foto oder die Initialen der sendenden Person.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei markierter Zeile die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe unten in das Eingabefeld. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf einem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Auf einem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in einer Mail-App. Oben steht der Betreff, darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Über den Pfeil neben **An** findest du CC und BCC. Entferne eine Person über das × neben ihrem Namen oder füge sie hinzu, indem du eine Adresse eingibst. Deine Signatur steht unter deinem Text. Die E-Mail, auf die du antwortest, wird darunter zitiert, wie in Mail-Apps üblich. Tippe auf **•••**, um sie anzuzeigen.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder in der Symbolleiste einer E-Mail. Auf einem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien werden über WhatsApp und E-Mail gesendet. In anderen Chats kannst du nur Text senden. Jede Datei wird oberhalb des Felds mit einem × angezeigt, über das du sie entfernen kannst. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text steht darunter. Bei einer E-Mail kannst du bis zu fünf Dateien anhängen.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Entferne einen Anhang über das × daneben.

Tippe auf den Funkel-Button (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ tippst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Dienste) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** öffnen.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Er wird in der Aktivität wie jede gesendete Nachricht angezeigt. Kann er nicht gesendet werden, wartet er in einer Aufgabe, von wo aus du ihn senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (etwa deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf einem Handy kannst du eine Person hinzufügen. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn es in deinem Graph bereits eine passende Person gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, deine Beziehung zur Person sowie die Einstufung als Arbeit oder Privat ändern. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben der Person erneut nachgeschlagen werden und wenn du Personen über **Zusammenführen** und **Rückgängig** zusammenführst oder trennst. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf: Wähle **Bild hochladen**, ein gefundenes Foto der Person oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite danach. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein gleicher Name allein reicht bei unterschiedlichen Domains nie aus, da jeder einen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es noch eine andere Verbindung gibt, etwa dieselben Kontakte oder ein kleines Projekt. Bei übereinstimmendem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, zum Beispiel dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen unter Einstellungen unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname zu einem Meeting passt, das über einen Chat erstellt wurde, oder die Adresse einer Person gehört, die du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als mögliche Übereinstimmung angezeigt.

Mit **Alle zusammenführen** führst du alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach trennst du sie alle wieder.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Über **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dabei werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen und nachgeschlagenen Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, sowie Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, weder durch einen Import noch durch eine Aufgabe für Facebook-Geburtstage, in der ihr Name oder ihre Adresse steht. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird neben der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person wird bevorzugt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, wirst du vor dem Senden gewarnt, kannst aber trotzdem senden.

Eine Nachricht gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn und Stadt wie [Organisationsdetails](organization-data.md) nachgeschlagen. Auf einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Deaktiviere die Suche in **Einstellungen** unter Sicherheit mit **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Auslesen der Website vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zur Person findet, werden auf ihrer Seite auch der Infotext, die Dauer ihrer aktuellen Position und die beiden vorherigen Positionen angezeigt. Bei Vorbereitungen werden diese Informationen ebenfalls berücksichtigt. Der Infotext wird nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Informationen ergänzt, die bereits gefunden wurden: Jobtitel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn dort eines hinterlegt ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kollegen in deinem Unternehmen und deinen Outlook-Kontakten sowie die Jobtitel und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. Niemand wird darüber benachrichtigt. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilfoto einer Person hinzu, wenn noch kein Foto vorhanden ist ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem geteilten Eintrag einer Person angezeigt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen mit ihrer jeweiligen Quelle aufgelistet. Ändere sie in **Einstellungen** unter Konto. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Beziehung zu einer Person

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt, zusammen mit den Worten, die auf die Rolle hindeuten, etwa einem Titel. Dass jemand sagt, er sei dein Steuerberater oder Kunde, reicht nicht aus. Dafür braucht es auch etwas von deiner Seite, etwa eigene Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Korrigiere es über **Bearbeiten** auf der Seite oder über **⋯** neben der Zeile unter **Letzte Änderungen**. Deine Änderungen helfen der Machine dazuzulernen.

## Was die Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Erkenntnisse“ werden allgemeine Fakten gesammelt. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Bei jedem Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- **Entfernen** löscht den Fakt überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt oberhalb des Verlaufs einer Person, Organisation oder eines Projekts, stehen die Änderungen und Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Über **Mehr anzeigen** siehst du die übrigen.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie mit **Heute 4 Personen aktualisiert** aufgeführt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
