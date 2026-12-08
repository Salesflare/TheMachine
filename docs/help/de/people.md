---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 56a6a50ed393d32e
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste: Mit „Als Person anzeigen“ fügst du jemanden hinzu. Felder, Tags und Importe funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid ("Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt."). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, ältere Kontakte als Datum. Fahre mit der Maus darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**, um sie zu kopieren. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen du mit der Person sprichst. Über **Slack** öffnest du ihr Profil in Slack oder euren neuesten Slack-Chat.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse, die zusammen mit der privaten Adresse in CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du dort geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiter angezeigt wird, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was besprochen, erfragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung um, wenn es Neuigkeiten gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft vorher jede Zeile. Normalerweise einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Anfrage zurückgezogen wird.

Vage Zeilen werden weggelassen. Gibt es nichts Konkretes zu sagen, gibt es keine Zusammenfassung. Jede Zeile verweist auf ihre Quelle: Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl gruppiert und lassen sich zusammen öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen Worten schreiben. Bei Neuigkeiten zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** übergibst du die Zusammenfassung wieder an The Machine.

Vorbereitungen für Meetings verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, mit den neuesten Einträgen zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. Über **Mehr anzeigen** lädst du ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. Über **Alle anstehenden zeigen** siehst du auch die übrigen. Bei einem Meeting werden alle Teilnehmenden angezeigt, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind privat: Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen zulassen. Über **Team** oberhalb des Verlaufs auf einer Seite werden Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Über **Antworten** unten öffnet sich direkt dort ein Antwortfenster. Eine E-Mail-Antwort wird im selben Thread verfasst, mit ausgefüllten Feldern **An** und **Betreff**. Eine Chat-Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten. Bei deiner eigenen Nachricht steht **Nachfassen**.

Schreib deine Antwort in das Feld oder klicke auf **Entwurf für mich erstellen**, um einen Entwurf zu erhalten, den du bearbeiten kannst. Die Nachricht wird erst gesendet, wenn du auf **Jetzt senden** oder **Später senden** klickst. Sie erscheint wie jede gesendete Nachricht unter „Aktivität“. Wenn sie nicht gesendet werden kann, bleibt sie als Aufgabe liegen, damit du sie von dort aus senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Möglichkeit nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls sind deine Familie und Freunde sowie Personen, die für dich zur Familie oder zu Freunden gehören (zum Beispiel deine Frau oder dein Vater), privat, egal, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, zeigt das Formular sie zuerst an, damit du stattdessen ihre Seite öffnen kannst. Über **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt auch dann erhalten, wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich und den Typ „Arbeit“ oder „Privat“ ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben bei Zusammenführungen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen dieselbe sein könnten, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Über **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jeder kann einen beliebigen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn es noch eine weitere Verbindung gibt, etwa gemeinsame Kontakte oder ein kleines Projekt. Bei einem Vornamen allein ("Sam" und "Sam Lee") braucht es mehr, zum Beispiel dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine weiteren Adressen unter „Einstellungen“ unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa bei "Sam" und "Sam Lee", werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname bei einem Meeting aus einem Chat übereinstimmt oder die Adresse jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse, zum Beispiel info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Über **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person dauerhaft löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird neben der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person wird dann zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Versandfenster. Du kannst die Nachricht trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach 3 vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsdetails](organization-data.md) beschrieben. Bei einer gehosteten Machine werden dafür nur der Name und die Domain der Firma abgefragt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Deaktiviere die Funktion unter **Einstellungen** im Bereich „Sicherheit“: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert auch das Lesen der Website vor dem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn Informationen gefunden werden, zeigt die Seite der Person außerdem den Infotext, seit wann sie ihre aktuelle Rolle hat und ihre beiden vorherigen Rollen. Auch Vorbereitungen verwenden diese Informationen. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Informationen ergänzt, die bereits verfügbar sind: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Fahre mit der Maus über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten hinzu sowie Berufsbezeichnungen und Firmennamen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos kommen über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung. Pro Dienst werden bis zu 50 Fotos am Tag hinzugefügt, und zwar nur für Personen, die bereits in deinem Graph sind. Niemand wird darüber benachrichtigt. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilbild einer Person hinzu, wenn sie noch kein Foto hat ([Routinen](routines.md)). Alle Informationen bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Nummern, auch Alias-Adressen, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und jeweils ihre Quelle. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle jemand für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt. Dabei werden nur die Wörter angezeigt, die die Rolle erkennen lassen, zum Beispiel ein Titel. Dass jemand sagt, er sei dein Buchhalter oder Kunde, reicht nicht aus. Dafür braucht es auch etwas von deiner Seite, zum Beispiel deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Ist etwas falsch? Mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Über die Person**. Unter „Lernen“ stehen die allgemeinen Fakten. Über **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten hinzufügen. Für jeden Fakt gibt es ein Menü:

- Über **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über die Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Über **Entfernen** löschst du ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine: eine Rolle, der Arbeitsort, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas falsch ist, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Über **Mehr anzeigen** siehst du die übrigen.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert**. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu dieser Person erstellen.
