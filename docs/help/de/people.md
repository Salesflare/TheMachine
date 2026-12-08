---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f40f59208092ad35
---
Alle, mit denen du Kontakt hast, zuerst die engsten, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Serienmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“, unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsamer Posteingang (info@, Kundenservice, der eigene Name eines Geschäfts) zählt zu seiner Organisation und nicht als Person, auch wenn du ihm schreibst.

## Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei älterem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, mit Angabe der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein geschäftlicher oder privater Kontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihren **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit der persönlichen Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den von dir gesendeten Link einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich Kontakt hast. Jede Zeile wird vorher geprüft. Normalerweise passiert das einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person, etwa einer neuen Frist oder einer zurückgezogenen Bitte, innerhalb weniger Stunden.

Vage Aussagen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile führt zur Quelle: Nachrichten von einem Tag werden unter einem gemeinsamen Datum mit ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Vorstellungen. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Für die Vorbereitung auf Besprechungen werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und deren Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Besprechungen stehen ganz oben unter **Demnächst**, die nächste zuerst. Mit **Alle anstehenden zeigen** siehst du den Rest. Bei einer Besprechung wird angezeigt, wer dabei war, jede Person nur einmal. Besprechungen mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Auf einer Seite kannst du über **Team** oberhalb des Verlaufs geteilte Inhalte von Teammitgliedern einblenden. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Mit **Antworten** unten erstellst du eine Aufgabe, um darauf zu antworten. Die Nachricht wird angehängt, wie bei **Neue Aufgabe**. Der Antwortentwurf wird dort erstellt, im Konto und in der App, über die die Nachricht eingegangen ist. Gesendet wird er erst, wenn du in der Aufgabe auf **Senden** klickst. Bei deiner eigenen Nachricht steht dort **Nachfassen**.

Wenn eine Aufgabe diese Nachricht bereits enthält, führt **Öffnen** in der Notiz direkt zu ihr. Es wird keine zweite Aufgabe erstellt. Bei Besprechungen, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es keine Möglichkeit zum **Antworten**.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (etwa eine Ehefrau oder ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf **+** in der oberen Leiste auf dem Handy. Gib einen Namen sowie, falls bekannt, eine E-Mail-Adresse und eine Organisation ein. Gibt es bereits eine ähnliche Person in deinem Graph, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich und die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verworfen.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden und nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wieder eingesetzt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie mit all ihren Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz beim jeweiligen Paar angezeigt, danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es keine offenen Fragen mehr gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da jede Person einen beliebigen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als dieselbe Person vorgeschlagen, wenn etwas anderes sie verbindet, etwa gemeinsame Kontakte oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine weiteren Adressen unter „Einstellungen“ und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa bei „Sam“ und „Sam Lee“, werden die Personen nur bei gleicher Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname bei einer Besprechung übereinstimmt, die über einen Chat erstellt wurde, oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse, etwa info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deiner Firma und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als offene Frage angezeigt.

**Alle zusammenführen** führt alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird daraus entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe für Facebook-Geburtstage mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist das Versandfenster darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gibt. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie bei [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur der Name und die Firmendomain übermittelt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Deaktiviere die Suche unter **Einstellungen**, im Bereich „Sicherheit“: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch das Auslesen der Website vor dem ersten Meeting sowie die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite auch den Info-Text der Person, seit wann sie in ihrer aktuellen Rolle ist und welche zwei Rollen sie davor hatte. Diese Angaben werden auch für die Vorbereitungen verwendet. Der Info-Text wird nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden mit Informationen ergänzt, die sie bereits veröffentlicht haben: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie das Bild eines Kontakts aus Salesflare, sofern Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie die Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram kommen über deine WhatsApp-Synchronisierung und deine Telegram-Chatverbindung: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. An diese Personen wird nichts gesendet. Wenn du einen Facebook-Geburtstagsimport speicherst, wird das Profilbild einer Person ohne Foto hinzugefügt ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie von dir geänderte oder entfernte Fotos werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ werden deine Adressen mit ihrer jeweiligen Quelle aufgeführt. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen eigenen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die die Rolle belegen, etwa einem Titel. Wenn jemand sagt, dass die Person deine Buchhalterin oder dein Kunde ist, reicht das nicht aus. Dazu braucht es auch etwas von deiner Seite, etwa deine eigenen Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Falsch? Mit **Bearbeiten** auf der Seite oder über **⋯** in der jeweiligen Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Machine lernt aus deinen Änderungen.

## Was deine Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Erkenntnisse** werden allgemeine Fakten gesammelt. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Jeder Fakt hat ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt oberhalb des Verlaufs einer Person, Organisation oder eines Projekts, stehen Informationen, die deine Machine geändert oder dazugelernt hat: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** mit den Namen der Personen. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt.
