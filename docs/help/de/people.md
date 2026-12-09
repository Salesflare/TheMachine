---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8e72a089933355cf
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Massenmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ fügst du jemanden hinzu. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die zugehörige Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

## Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei älterem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder tippe auf **Kopieren**. Der **Geburtstag** wird ebenfalls angezeigt, zusammen mit seiner Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: was die Person für dich ist, ob sie ein geschäftlicher oder privater Kontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse, die zusammen mit der privaten Adresse der Person im CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und Firma oder Nachname übereinstimmen.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was beschlossen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft vorher jede Zeile. Meist einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder einer zurückgenommenen Bitte.

Vage Aussagen werden ausgelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl gruppiert und lassen sich zusammen öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. **The Machine schreiben lassen** überlässt die Zusammenfassung wieder The Machine.

Meeting-Vorbereitungen verwenden sie, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, mit den neuesten Einträgen zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Über die Filterchips oben wird jeweils eine Quelle angezeigt. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, zuerst das früheste. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Ein Meeting mit Notizen oder Transkript ist mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe sind privat: Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Auf einer Seite blendet **Team** über dem Verlauf frei gegebene Inhalte von Teammitgliedern ein. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn im Verlauf, über die Suche oder im Posteingang öffnest. Das Eingabefeld steht unten. Eine Chatantwort geht im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten ein. Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Unter der neuesten Nachricht findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein langer E-Mail-Thread öffnet sich mit der neuesten Nachricht oben und zeigt die erste und letzte Nachricht. Klicke dazwischen auf **frühere Nachrichten**, um den Rest zu sehen.

Tippe oben in einem Chat oder einer E-Mail an eine beliebige Stelle, wie in WhatsApp, um **Infos zur Unterhaltung** zu öffnen. Dort stehen zuerst die zugehörigen Aufgaben, dann die Personen, Organisationen und Projekte. Jede davon öffnet ihre eigene Seite. Mit „Zurück“ gelangst du wieder zur Unterhaltung. Auch über den Namen eines Absenders in einem E-Mail-Thread öffnest du dessen Seite. Personen, die Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen wird oben die Gruppe angezeigt, nicht das Foto eines einzelnen Mitglieds. In den Infos stehen alle Personen, von denen Nachrichten darin erkannt wurden. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Öffne im Posteingang einen Eintrag, indem du darauf klickst oder tippst oder die Eingabetaste drückst. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe unten in das Eingabefeld. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf einem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf einem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in einer E-Mail-App. Oben steht der Betreff und darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Über den Pfeil neben **An** kannst du Cc und Bcc hinzufügen. Entferne Personen über das × neben ihrem Namen oder füge sie hinzu, indem du eine Adresse eingibst. Deine Signatur steht unter deinem Text, die beantwortete E-Mail darunter als Zitat, wie in E-Mail-Apps üblich. Tippe auf **•••**, um sie einzublenden.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder in der Symbolleiste einer E-Mail. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat verschwindet sie, während du tippst. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei erscheint über dem Eingabefeld, mit einem × zum Entfernen. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text steht darunter. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread, und steht zusammen mit ihren Anhängen unter deinem Text. Über das × kannst du einen Anhang entfernen.

Tippe auf den Glitzer (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Es wird nichts gesendet, bevor du auf „Senden“ tippst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App **öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** der App **öffnen**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Er erscheint in „Aktivität“ wie jede Nachricht, die du sendest. Kann er nicht gesendet werden, bleibt er als Aufgabe offen, damit du ihn von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und freigegebenen Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** führen Personen anhand ihres Typs auf, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls sind deine Family und Friends sowie Familienmitglieder und Freunde (etwa eine Ehefrau oder ein Vater) privat, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder über **+** in der oberen Leiste auf einem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn sich eine ähnliche Person bereits in deinem Graph befindet, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Mit der ersten Nachricht wird sie zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen ändern, außerdem, was die Person für dich ist und ob sie geschäftlich oder privat ist. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verworfen.

Deine Änderungen bleiben bestehen, auch wenn die Angaben erneut nachgeschlagen werden, sowie nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist der Name leer, wird der Name aus den Nachrichten wiederhergestellt.

Um das Bild zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Bild oder **Bild entfernen**. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. **Zusammenführen** führt sie mitsamt Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da jede Person einen beliebigen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn noch etwas anderes sie verbindet, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es weitere Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen eigenen Namen unter einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen unter „Einstellungen“ deine anderen Adressen hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei gleicher Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname bei einem über einen Chat vereinbarten Meeting übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage aufgeführt.

**Alle zusammenführen** führt alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine ihrer Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person dauerhaft löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich der Sendevorgang darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie unter [Organisationsangaben](organization-data.md) beschrieben nachgeschlagen. Bei einer gehosteten Machine werden dafür nur Name und Unternehmensdomain übermittelt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich „Sicherheit“ deaktivieren: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Lesen von Websites vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Angaben zur Person findet, zeigt ihre Seite außerdem den Infotext, den Beginn ihrer aktuellen Rolle und die zwei Rollen davor. Auch Vorbereitungen greifen darauf zurück. Der Infotext wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit bereits gefundenen Angaben ergänzt: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto von LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn es dort hinterlegt ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie die Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Bilder aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung abgerufen: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. Es wird nichts an sie gesendet. Ein Facebook-Geburtstagsimport ergänzt beim Speichern das Profilbild von Personen ohne Foto ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

In einem Work Fleet-[Team Graph](team-graph.md) wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem freigegebenen Eintrag einer Person angezeigt. Bilder aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Bilder, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine aus deinen Nachrichten erkennt, erscheinen auf der Seite unter **Für dich**. Angezeigt werden nur die Wörter, die die Rolle bezeichnen, etwa eine Berufsbezeichnung. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Es braucht auch etwas von deiner Seite, etwa deine Nachrichten oder Meetings mit der Person. Auf deine Bestätigung wird nicht gewartet. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite oder über **⋯** neben dem Eintrag unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über jemanden weiß

Fakten über die Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ bleiben allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du in deinen eigenen Worten eine weitere ergänzen. Für jede Tatsache gibt es ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über diese Person** wird sie wieder zu einer allgemeinen Tatsache und steht unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird sie überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Angaben, die deine Machine geändert oder dazugelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, eine Tatsache oder eine Projektänderung. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Angabe falsch ist, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zu verschieben. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** und nennt die Personen. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt erstellen.
