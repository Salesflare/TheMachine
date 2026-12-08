---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen einer Person.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: a9643c6e67018300
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Verborgene Absender“ am Ende der Liste. Mit **Als Person anzeigen** wird jemand in die Liste aufgenommen. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter. Siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Geschäfts) zählt für die Organisation und nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei älterem Kontakt erscheint ein Datum. Bewege den Zeiger darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder tippe auf **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, samt Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst). Siehe [The Graph](graph.md#birthday).
- **Mit dir**: Was die Person für dich ist, ob es ein beruflicher oder privater Kontakt ist und zu welcher Familie oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Auch auf**: Andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet das Slack-Profil der Person oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu ein und derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit der eigenen Adresse der Person in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du dort geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wenn die Meldung wieder erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was beschlossen, gefragt, geplant oder versprochen wurde, mit allen genannten Personen. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Meistens einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Bitte zurückgenommen wird.

Unklare Zeilen werden weggelassen. Gibt es nichts Konkretes zu sagen, gibt es keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag stehen mit Datum und Anzahl zusammen und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten formulieren. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Meeting-Vorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Konversationen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Die Filterchips oben zeigen jeweils eine Quelle. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen ganz oben unter **Demnächst**, zuerst das früheste. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph des Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Über einem Verlauf zeigt **Team** die freigegebenen Inhalte von Kolleginnen und Kollegen an. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Mit **Antworten** unten öffnest du direkt dort ein Antwortfenster. Eine E-Mail-Antwort erscheint im selben Thread, die Felder **An** und **Betreff** sind bereits ausgefüllt. Eine Chat-Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten. Bei deiner eigenen Nachricht steht **Nachfassen**. Die Unterhaltung wird über dem Eingabefeld angezeigt, die neueste Nachricht unten. Scrolle nach oben, um ältere Nachrichten zu sehen.

Schreibe deine Antwort in das Feld oder klicke auf **Entwurf für mich erstellen**, um einen Entwurf zu bekommen, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf **Jetzt senden** oder **Später senden** klickst. Die Nachricht erscheint wie jede andere von dir gesendete Nachricht unter „Aktivität“. Kann sie nicht gesendet werden, wartet sie als Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Meetings, Benachrichtigungen und freigegebene Nachrichten von Teammitgliedern haben diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** führen Personen anhand ihres Typs auf, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die mit dir verwandt oder befreundet sind (eine Ehefrau, ein Vater), als private Kontakte eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Gibt es in deinem Graph bereits jemanden, der ähnlich ist, zeigt das Formular diese Person zuerst an, damit du stattdessen deren Seite öffnen kannst. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt gespeichert, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie die Auswahl zwischen Arbeit und Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen. Mit **Abbrechen** bleibt alles wie zuvor.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen oder Personen mit **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wieder eingesetzt.

Um das Bild zu ändern, klicke darauf: **Bild hochladen**, eines der gefundenen Bilder auswählen oder **Bild entfernen**. Das Bild bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden die Personen unter **Gleiche Person?** geöffnet. **Zusammenführen** verbindet sie samt Nachrichten, Notizen, Rollen und Projekten. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Wenn es nichts mehr zu prüfen gibt, wird die Liste nicht mehr angezeigt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name reicht bei zwei unterschiedlichen Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als dieselbe Person vorgeschlagen, wenn es weitere Verbindungen gibt, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei nur einem übereinstimmenden Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen verwendet, aber eine andere Adresse hat, wird nie vorgeschlagen. Füge deine anderen Adressen stattdessen unter „Einstellungen“ in [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei übereinstimmender Telefonnummer oder übereinstimmendem LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname bei einem Meeting übereinstimmt, das über einen Chat erstellt wurde, oder die Adresse einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein beruflicher Kontakt von außerhalb deiner Firma und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden dir als mögliche Übereinstimmung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle **⋯**, **Gleiche Person wie…** und dann die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Die Person und alle Informationen, die deine Machine über sie gespeichert hat, werden entfernt: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Geburtstagsaufgabe aus Facebook mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird dessen Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine weitere Adresse der Person wird an erster Stelle angezeigt. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere Adresse bekannt ist. Ist es die einzige Adresse, warnt dich das Versandfenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an diese Adresse zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt wie [Organisationsdetails](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur der Name und die Domain der Firma verwendet. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich „Sicherheit“ deaktivieren: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert auch das Aufrufen von Websites vor einem ersten Meeting und die Websuche. Siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings).

Wenn die Suche Ergebnisse findet, zeigt die Seite auch den Infotext der Person, an, seit wann sie ihre aktuelle Rolle innehat und welche zwei Rollen sie davor hatte. Auch die Vorbereitungen greifen darauf zurück. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die die jeweiligen Dienste bereits gelesen haben: Jobtitel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto von LinkedIn, Jobtitel aus Google-Kontakten und Salesflare sowie ein Kontaktbild aus Salesflare, sofern der Dienst selbst eines gespeichert hat. Bewege den Zeiger auf die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten, außerdem Jobtitel und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Bilder aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chatverbindung übernommen: jeweils bis zu 50 pro Tag, nur für Personen, die bereits in deinem Graph sind. Niemandem wird etwas zugesendet. Ein Facebook-Geburtstagsimport fügt das Profilbild einer Person ohne Foto hinzu, wenn du den Import speicherst ([Routinen](routines.md)). Alle Bilder bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem freigegebenen Datensatz einer Person geteilt. Bilder aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Bilder, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Nummern, einschließlich Alias-Adressen, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deine Kontaktdaten an eine Kollegin, einen Kollegen oder eine befreundete Person zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die auf die Rolle hinweisen, zum Beispiel ein Jobtitel. Dass jemand sagt, dein Steuerberater oder Kunde zu sein, reicht nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa in deinen Nachrichten oder Meetings mit der Person. Du wirst nicht um Bestätigung gebeten. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite der Person korrigieren oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen**. The Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du in deinen eigenen Worten einen weiteren Fakt hinzufügen. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Informationen, die deine Machine geändert oder gelernt hat: eine Rolle, wo jemand arbeitet, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile nicht stimmt, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert**, gefolgt von ihren Namen. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu dieser Person erstellen.
