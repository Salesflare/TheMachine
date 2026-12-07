---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2056ed69c6a019dd
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Seite einer Person

Oben stehen das Foto, der Name, Titel, Organisation und Ort der Person sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Kontakt · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe eine an, um anzurufen oder zu schreiben, oder **Kopieren**. Hier steht auch der **Geburtstag** und woher er stammt (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob es ein geschäftlicher oder privater Kontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. Über **Slack** öffnest du die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass es sich um dieselbe Person handelt, zum Beispiel bei einer geschäftlichen E-Mail-Adresse, die mit der privaten Adresse in CC steht. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen: was entschieden, gefragt, geplant oder versprochen wurde, mit allen Beteiligten. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich Kontakt hast. Jede Zeile wird vorher geprüft. In der Regel geschieht das einmal am Tag, bei Änderungen in einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder einer zurückgezogenen Anfrage.

Unklare Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten vom selben Tag stehen unter einem Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen Worten formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** übergibst du ihr die Zusammenfassung wieder.

Vorbereitungen für Meetings verwenden diese Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats in WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Bevorstehende Meetings stehen oben unter **Demnächst**, zuerst das früheste. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting werden die Teilnehmenden angezeigt, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Auf einer Seite blendet **Team** über dem Verlauf Inhalte ein, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** listen Personen nach ihrem Typ, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Family und Freunde sowie Familienmitglieder oder Freunde von dir (eine Ehefrau, ein Vater) als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht private Kontakte nie.

## Person hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf **+** in der oberen Leiste auf dem Handy. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Gibt es in deinem Graph bereits eine ähnliche Person, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen sowie die Beziehung zu dir und die Einstufung als geschäftlich oder privat ändern. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verworfen.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen oder Personen mit **Zusammenführen** verbunden und mit **Rückgängig** wieder getrennt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist das Namensfeld leer, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, eines der gefundenen Fotos auswählen oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen dieselbe sein könnten, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. **Zusammenführen** verbindet sie samt Nachrichten, Notizen, Rollen und Projekten. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim jeweiligen Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald es keine offenen Fragen mehr gibt.

Eine Person mit einer Adresse, die einer dir bekannten nur ähnlich sieht, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Außerdem kannst nur du ihr eine Rolle zuweisen.

Ein Name allein reicht bei zwei verschiedenen Domains nie aus, weil ihn jeder verwenden kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es noch eine Verbindung gibt, zum Beispiel dieselben Kontakte oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen in den **Einstellungen** unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting übereinstimmt, das über einen Chat erstellt wurde, oder die Adresse zu einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet keinen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als offene Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** werden sie direkt danach wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine ihrer Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie verbunden wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person dauerhaft löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie gespeichert hat: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch ausgetauscht wurden, und Notizen über sie.

Aufgaben mit Bezug zu der Person bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Versandfenster darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gibt. Die Markierung wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsangaben](organization-data.md). Auf einer gehosteten Machine werden dafür nur der Name und die Domain des Unternehmens übermittelt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, nie die Adresse selbst. Du kannst die Funktion in den **Einstellungen** unter „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch die Website vor einem ersten Meeting nicht mehr aufgerufen und die Websuche deaktiviert (siehe [Vorbereitung auf deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite der Person auch ihren Infotext, seit wann sie ihre aktuelle Position innehat und ihre beiden vorherigen Positionen. Auch Vorbereitungen verwenden diese Informationen. Der Infotext wird aber nur herangezogen, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Informationen ergänzt, die bereits verfügbar sind: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn dort eines hinterlegt ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie die Berufsbezeichnungen und Firmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung hinzugefügt: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. Es wird nichts an sie gesendet. Ein Facebook-Geburtstagsimport fügt das Profilbild einer Person ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem geteilten Eintrag einer Person angezeigt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und werden nie als Person in deinem Graph angezeigt. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie in den **Einstellungen** unter „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, aus denen die Rolle hervorgeht, zum Beispiel einer Berufsbezeichnung. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Es braucht auch Informationen von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite oder **⋯** neben der Zeile unter **Letzte Änderungen** kannst du es korrigieren. The Machine lernt aus deinen Änderungen.

## Was sie über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Allgemeine Erkenntnisse stehen unter „Lernen“. Mit **Hinzufügen** kannst du weitere Fakten in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Informationen, die deine Machine geändert oder gelernt hat: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Änderung an einem Projekt. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Angabe falsch ist, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt.
