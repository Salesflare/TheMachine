---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2622d9fafc928b59
---
Alle, mit denen du in Kontakt bist, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand in die Liste aufgenommen. Felder, Tags und Importe funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder tippe auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, mit Angabe der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [The Graph](graph.md#birthday).
- **Mit dir**: was die Person für dich ist, ob Arbeits- oder Privatkontakt und ob sie zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander kommuniziert. Über **Slack** öffnest du die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit der eigenen Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du dort geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiter angezeigt wird, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was vereinbart, gefragt, geplant oder versprochen wurde und wer dabei war. The Machine formuliert sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal täglich, bei Änderungen in einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Anfrage zurückgenommen wird.

Vage Zeilen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, wird keine Zusammenfassung angezeigt. Jede Zeile führt zur Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du es in deinen eigenen Worten. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Über **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Bei Meetingvorbereitungen wird sie verwendet, aber nur die Zeilen von der Seite der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine und ist für dein Team nicht sichtbar.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Filtern oben wird jeweils eine Quelle angezeigt. Über **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. Über **Alle anstehenden zeigen** werden auch die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Auf einer Seite werden über **Team** oberhalb des Verlaufs Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. Über **Meine** werden nur deine Inhalte angezeigt.

### Im Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche oder im Posteingang öffnest. Unten kannst du deine Nachricht eingeben. Eine Chat-Antwort wird an denselben Chat in LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet. Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet. Unter der neuesten Nachricht findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein langer E-Mail-Thread wird mit der neuesten Nachricht oben geöffnet und zeigt die erste und die letzte Nachricht. Klicke dazwischen auf **frühere Nachrichten**, um den Rest zu sehen.

Tippe wie in WhatsApp oben auf einen Chat oder eine E-Mail, um **Infos zur Unterhaltung** zu öffnen: mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal, **Profil** und **Neue Aufgabe**. Darunter findest du die Aufgaben (über **Erledigte anzeigen** die abgeschlossenen), die Fotos, Dateien und Links aus den Nachrichten, die Personen und alle Organisationen, die der Graph für sie kennt, samt Domains.

Jeder Eintrag öffnet seine eigene Seite. Über „Zurück“ kommst du wieder zu den Infos zur Unterhaltung und von dort zur Unterhaltung. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, wird dessen Seite ebenfalls geöffnet. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen wird oben die Gruppe mit ihrem eigenen Namen angezeigt (ein Slack-Kanal als #name), nicht der Name oder das Foto der Person, die zuletzt geschrieben hat. Bei einer Telegram-Gruppe wird dort ihr eigenes Foto angezeigt. Unter den Infos stehen zuerst alle Personen, die darin geschrieben haben, neueste zuerst, dann die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder werden die Initialen des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person samt App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Gib deine Nachricht unten in das Feld ein. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um sie zu senden, oder Umschalttaste und Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in einer Mail-App. Oben steht der Betreff, darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um eine Nachricht zu schreiben. Über den Pfeil neben **An** findest du Cc und Bcc. Entferne jemanden über das × neben dem Namen oder gib eine Adresse ein, um jemanden hinzuzufügen. Deine Signatur steht unter deinem Text. Die E-Mail, auf die du antwortest, wird darunter zitiert, wie in Mail-Apps üblich. Tippe auf **•••**, um sie einzublenden.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder in der Symbolleiste einer E-Mail. Auf dem Handy nimmt die Kamera daneben ein Foto auf. In einem Chat wird sie beim Tippen ausgeblendet. Dateien kannst du per WhatsApp und E-Mail senden, in anderen Chats nur Text. Jede Datei wird oberhalb des Felds angezeigt und lässt sich über das × entfernen. Bei WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text steht darunter. Bei einer E-Mail sind bis zu fünf Dateien möglich.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Entferne einen Anhang über das × daneben.

Tippe auf den Funkel-Button (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf „Senden“ tippst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App öffnen (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** der jeweiligen App öffnen.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text bis zum nächsten Mal erhalten. Er wird wie jede gesendete Nachricht in der Aktivität angezeigt. Wenn er nicht gesendet werden kann, wartet er in einer Aufgabe, von der aus du ihn senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach dem Typ auf ihrer Seite aufgeführt. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel eine Ehefrau oder ein Vater), als privat eingestuft, egal von welcher Adresse sie schreiben. Dein Team sieht deine privaten Kontakte nie.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder über **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits jemanden Ähnliches gibt, wird diese Person zuerst im Formular angezeigt, damit du stattdessen ihre Seite öffnen kannst. Über **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten mit ihr gibt. Mit der ersten Nachricht wird sie zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir und die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Über **Speichern** werden die Änderungen übernommen, mit **Abbrechen** bleiben die bisherigen Angaben erhalten.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Über **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Über **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Die Liste verschwindet, wenn es nichts mehr zu prüfen gibt.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name allein reicht bei unterschiedlichen Domains nie aus, denn jeder kann sich so nennen. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es noch eine Verbindung gibt, zum Beispiel dieselben Kontakte oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, etwa dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht dir gehört, deinen Namen verwendet, wird nie vorgeschlagen. Füge deine anderen Adressen stattdessen unter Einstellungen, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur dann vorgeschlagen, wenn sie dieselbe Telefonnummer oder dasselbe LinkedIn-Profil haben.

Wenn nur ein Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass es ihre Adresse ist, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als mögliche Übereinstimmung aufgeführt.

Über **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Über **Rückgängig** direkt danach werden sie alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person stehen unter **Zusammengeführt aus** die Gründe dafür. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht wieder hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Dieser Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit dem Status **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse dieser Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendeformular. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gibt. Der Status wird aufgehoben, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn und Stadt wie [Organisationsdaten](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur der Name und die Domain des Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, nie die Adresse selbst. Deaktiviere diese Funktion in **Einstellungen** unter Sicherheit: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch das Lesen der Website vor einem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, werden auf der Seite auch der Infotext, der Beginn der aktuellen Rolle und die zwei vorherigen Rollen angezeigt. Diese Informationen werden auch für Vorbereitungen verwendet. Der Infotext wird nur verwendet, wenn kein eigener Lebenslauf vorhanden ist.

Deine Kontakte werden durch Informationen ergänzt, die andere bereits abgerufen haben: Jobtitel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt die Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie Jobtitel und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. An diese Personen wird nichts gesendet. Ein Facebook-Geburtstagsimport fügt das Profilfoto einer Person ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag einer Person freigegeben. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen mit ihrer jeweiligen Quelle aufgeführt. Ändere sie in **Einstellungen** unter „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt, zusammen mit den Wörtern, an denen die Rolle erkennbar ist, etwa einem Titel. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Auch deine Seite muss darauf hindeuten, etwa durch deine Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht, kannst du es über **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. Die Machine lernt aus deinen Änderungen.

## Was die Machine über jemanden weiß

Fakten über die Person findest du auf ihrer Seite unter **Bekannt über**. Unter „Erkenntnisse“ stehen allgemeine Fakten. Über **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Zu jedem Fakt gibt es ein Menü:

- Über **Bearbeiten** kannst du ihn direkt ändern.
- **Nicht über diese Person** macht daraus wieder einen allgemeinen Fakt unter **Lernen**, **Fakten**.
- Über **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, wird aufgeführt, was deine Machine über sie geändert oder gelernt hat: eine Rolle, wo jemand arbeitet, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Über **Mehr anzeigen** findest du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Über **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu diesem Eintrag.
