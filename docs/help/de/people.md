---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen und Löschen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f8fedb30a059c70b
---
Alle, mit denen du Kontakt hast, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ am Ende der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter. Mehr dazu unter [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) wird der Organisation zugeordnet, nicht einer Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegenden Kontakten als Datum. Zeig darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Hier steht auch der **Geburtstag** und woher er stammt (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst). Mehr dazu unter [The Graph](graph.md#birthday).
- **Mit dir**: in welcher Beziehung die Person zu dir steht, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen du mit der Person kommunizierst. **Slack** öffnet ihr Profil in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (beidseitige Versprechen mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine Arbeitsadresse und die persönliche Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn die Meldung **Diese Seite konnte nicht geladen werden.** angezeigt wird, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was mit ihr entschieden, gefragt, geplant oder versprochen wurde, mit allen genannten Personen. The Machine schreibt sie neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich Kontakt hast. Außerdem prüft sie jede Zeile. Normalerweise einmal am Tag, bei Änderungen in einer Angelegenheit mit der Person innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Anfrage zurückgezogen wird.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag werden unter einem gemeinsamen Datum mit ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung anpassen. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** überlässt du das Schreiben wieder The Machine.

Für die Vorbereitung auf Meetings wird sie ebenfalls verwendet, aber nur mit den Zeilen aus dem Bereich der jeweiligen Aufgabe, Arbeit oder Privat. Sie bleibt auf deiner Machine und ist für dein Team nicht sichtbar.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen mit **In Intercom öffnen**, Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle anzeigen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar. Im Graph deines Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Über der Timeline kannst du auf einer Seite **Team** auswählen, um freigegebene Inhalte von Teammitgliedern zu sehen. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat, egal ob du ihn aus dem Verlauf, der Suche oder dem Posteingang öffnest. Unten befindet sich das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet. Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Unter der neuesten Nachricht findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread verfasst, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein langer E-Mail-Thread öffnet sich mit der neuesten Nachricht oben und zeigt die erste und die letzte Nachricht. Klicke dazwischen auf **frühere Nachrichten**, um die übrigen zu sehen.

Klicke auf das Foto oder den Namen in einem Chat, um die Person im Graph zu öffnen. Klicke auf die Zeile unter dem Namen oder unter dem Betreff einer E-Mail, um **Infos zur Unterhaltung** zu öffnen. Dort stehen die Personen, Organisationen, Projekte und Aufgaben der Unterhaltung. Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zur Unterhaltung zurück. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, öffnet sich ebenfalls dessen Seite. Personen, die The Graph noch nicht kennt, werden ohne Link angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung nimmt den ganzen Bildschirm ein, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in einer Mail-App. Oben steht der Betreff, darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um eine Nachricht zu verfassen. Über den Pfeil neben **An** kannst du CC und BCC hinzufügen. Entferne jemanden mit dem × neben dem Namen oder gib eine Adresse ein, um die Person hinzuzufügen. Deine Signatur steht unter deinem Text und die E-Mail, auf die du antwortest, darunter als Zitat, wie in Mail-Apps üblich. Tippe auf **•••**, um sie anzuzeigen.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder in der Symbolleiste einer E-Mail. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Während du tippst, wird die Kamera ausgeblendet. Jede Datei wird über dem Eingabefeld angezeigt. Mit dem × kannst du sie entfernen. Über WhatsApp kannst du pro Nachricht eine Datei senden. Dein Text steht darunter. Bei E-Mails kannst du bis zu fünf Dateien anhängen.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Mit dem × kannst du einen Anhang entfernen.

Tippe auf das Funkeln (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Es wird nichts gesendet, bis du auf „Senden“ tippst. Im Menü **⋮** oben rechts findest du **Öffnen in** der jeweiligen App (WhatsApp, Gmail und andere) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, gibt es dort ebenfalls **Öffnen in**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später erhalten. Er wird unter „Aktivität“ wie jede gesendete Nachricht angezeigt. Kann die Nachricht nicht gesendet werden, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Für Meetings, Benachrichtigungen und freigegebene Nachrichten von Teammitgliedern gibt es keine Antwortmöglichkeit.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** zeigen Personen entsprechend ihrem Typ auf ihrer Seite an. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, egal von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder über **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Gibt es in deinem Graph bereits eine ähnliche Person, wird sie dir zuerst angezeigt. So kannst du stattdessen deren Seite öffnen. Mit **Hinzufügen** wird die neue Seite erstellt.

Eine hinzugefügte Person bleibt auch dann erhalten, wenn es noch keine Nachrichten mit ihr gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir und die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben auch erhalten, wenn die Details der Person erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie übereinstimmen. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** aufrufen. **Zusammenführen** verbindet sie mitsamt Nachrichten, Notizen, Rollen und Projekten. Mit **Nicht dieselbe** werden sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Wenn es nichts mehr zu prüfen gibt, wird die Liste ausgeblendet.

Bei einer Adresse, die einer bekannten nur ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie vorgeschlagen, dass es dieselbe Person ist. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da ihn jede Person eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn noch etwas anderes sie verbindet, zum Beispiel gemeinsame Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, etwa dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie zum Zusammenführen vorgeschlagen. Füge deine anderen Adressen stattdessen unter „Einstellungen“ im Abschnitt „Deine Adressen“ hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur dann zum Zusammenführen vorgeschlagen, wenn sie dieselbe Telefonnummer oder dasselbe LinkedIn-Profil haben.

Wenn nur der Vorname zu einem Meeting passt, das aus einem Chat erstellt wurde, oder die Adresse zu jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Stattdessen werden sie als Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste gleichzeitig zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine von ihnen und wähle dann im Menü **⋯** die Option **Gleiche Person wie…** und die andere Person aus. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird entfernt. Sie wird auch durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse nicht wieder hinzugefügt. Der Vorgang kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere Adresse bekannt ist. Ist nur diese Adresse vorhanden, wirst du vor dem Senden gewarnt, kannst die Nachricht aber trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es über eine Woche hinweg drei vorübergehende Fehler gibt. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn und Ort wie [Organisationsdetails](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur der Name und die Domain des Unternehmens abgefragt. Für ein Foto erhält Gravatar einen Hash der Arbeitsadresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** deaktivieren.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch das Auslesen von Websites vor dem ersten Meeting sowie die Websuche deaktiviert. Mehr dazu unter [Bereit für deine Meetings](calendar.md#ready-for-your-meetings).

Wenn die Suche Informationen findet, werden auf der Seite der Person auch der „Über mich“-Text, die Dauer ihrer aktuellen Rolle und die beiden vorherigen Rollen angezeigt. Diese Informationen werden auch für Vorbereitungen verwendet. Der „Über mich“-Text wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die bereits vorhanden sind: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines speichert. Zeig auf die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden Jobtitel und Unternehmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats übernommen: bis zu 50 pro Tag und Dienst, aber nur für Personen, die bereits in deinem Graph sind. Es wird nichts an diese Personen gesendet. Beim Import von Facebook-Geburtstagen wird das Profilfoto einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem freigegebenen Datensatz einer Person geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Bei einem Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deine Kontaktdaten an ein Teammitglied oder einen Freund weiterzugeben, wähle **Meinen Kontakt teilen**. Mehr dazu unter [Einen Kontakt teilen](share-contact.md).

## Deine Beziehung zu anderen

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der jeweiligen Seite unter **Für dich**. Angezeigt werden nur die Wörter, die die Rolle erkennen lassen, zum Beispiel eine Berufsbezeichnung. Wenn jemand sagt, die Person sei deine Buchhalterin oder Kundin, reicht das nicht aus. Dafür braucht es auch etwas von deiner Seite, zum Beispiel deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite oder über **⋯** in der Zeile unter **Letzte Änderungen** korrigieren. Die Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Fakten über eine Person stehen auf ihrer Seite unter **Über sie bekannt**. Unter „Lernen“ werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du weitere Fakten in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über sie** wird er wieder zu einem allgemeinen Fakt und steht dann unter **Lernen**, **Fakten**.
- **Entfernen** löscht ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, werden Änderungen und neue Erkenntnisse deiner Machine aufgelistet: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** direkt in der Zeile korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über sie** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Bei Personen, die deine Machine heute aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht **Heute 4 Personen aktualisiert** und nennt sie. Mehr dazu unter [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt erstellen.
