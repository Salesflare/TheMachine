---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 2dc71132cb41173c
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Massenmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“, unterhalb der Liste. Mit **Als Person anzeigen** wird jemand zur Liste hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsam genutztes Postfach (info@, Kundenservice oder der Name eines Geschäfts) wird der Organisation zugeordnet, nicht einer Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, samt Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich spielt, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, an denen sie beteiligt ist, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie den **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, etwa eine geschäftliche E-Mail-Adresse und die persönliche Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiter erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was beschlossen, gefragt, geplant oder versprochen wurde, mit allen genannten Personen. The Machine aktualisiert die Zusammenfassung, wenn es Neuigkeiten gibt, nur für Personen, mit denen du wirklich in Kontakt bist, und prüft vorher jede Zeile. Normalerweise geschieht das einmal täglich, bei Änderungen an einer Sache mit der Person aber innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Bitte zurückgezogen wird.

Vage Aussagen werden ausgelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle. Nachrichten vom selben Tag werden unter einem Datum mit ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Vorstellungen. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Die Vorbereitung auf Meetings verwendet diese Zusammenfassung, aber nur die Zeilen, die zur Seite der jeweiligen Aufgabe gehören (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings mit ihren Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats auf WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting wird angezeigt, wer dabei war, jede Person nur einmal. Meetings mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Auf einer Seite zeigt **Team** über dem Verlauf, was Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich direkt als Chat, egal ob du ihn über den Verlauf, die Suche oder den Posteingang öffnest. Unten findest du das Eingabefeld. Eine Chatantwort wird an denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet. Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Unter der neuesten Nachricht findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread verfasst, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein langer E-Mail-Thread öffnet sich mit der neuesten Nachricht oben und zeigt die erste und die letzte Nachricht. Klicke zwischen den beiden auf **frühere Nachrichten**, um den Rest zu sehen.

Tippe wie in WhatsApp oben auf einen Chat oder eine E-Mail, um **Infos zur Unterhaltung** zu öffnen. Dort siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien und Links aus den Nachrichten, die Personen sowie alle Organisationen, die der Graph diesen Personen zuordnet, samt ihrer Domains.

Jeder Eintrag öffnet eine eigene Seite. Mit „Zurück“ kehrst du zur Unterhaltung zurück. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, wird ebenfalls dessen Seite geöffnet. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen wird oben die Gruppe angezeigt, nicht das Foto eines einzelnen Mitglieds. Eine Telegram-Gruppe zeigt dort ihr eigenes Foto. In den Infos stehen zuerst alle, von denen in der Gruppe Nachrichten erkannt wurden, neueste zuerst, danach die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder das Initial des Absenders angezeigt.

Im Posteingang kannst du auf eine Zeile klicken oder tippen oder die Eingabetaste drücken, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem Symbol der App, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe unten ins Eingabefeld. Drücke zum Senden die Eingabetaste oder die runde Senden-Schaltfläche. Mit Umschalt+Eingabetaste fügst du eine neue Zeile ein. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Eingabefeld tippst.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder benutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in einer Mail-App. Oben steht der Betreff, darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Über den Pfeil neben **An** fügst du Cc und Bcc hinzu. Entferne Personen über das × neben ihrem Namen oder gib eine Adresse ein, um sie hinzuzufügen. Deine Signatur steht unter deinem Text. Die E-Mail, auf die du antwortest, wird darunter zitiert, wie in Mail-Apps üblich. Tippe auf **•••**, um sie anzuzeigen.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder in der Symbolleiste einer E-Mail. Auf dem Handy nimmt die Kamera daneben ein Foto auf. In einem Chat wird sie ausgeblendet, während du schreibst. Dateien lassen sich per WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Tippe auf das ×, um sie zu entfernen. WhatsApp erlaubt eine Datei pro Nachricht, dein Text wird darunter eingefügt. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Tippe auf das × neben einem Anhang, um ihn zu entfernen.

Tippe auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf „Senden“ tippst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In der App öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In der App öffnen**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Er wird wie jede gesendete Nachricht unter „Aktivität“ angezeigt. Kann die Nachricht nicht gesendet werden, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** zeigen Personen nach ihrem Typ an, der auch auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die dir als Familie oder Freunde nahestehen (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, egal über welche Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf dem Handy in der oberen Leiste auf **+**. Gib einen Namen ein und, falls bekannt, eine E-Mail-Adresse und eine Organisation. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten mit ihr gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen sowie die Beziehung zu dir und die Einordnung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Einträge möglicherweise zu derselben Person gehören, fragt die Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz bei dem Eintragspaar angezeigt, dann verschwindet es aus der Liste. Sobald es keine offenen Fragen mehr gibt, wird die Liste ausgeblendet.

Bei jemandem mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie vorgeschlagen, dass es dieselbe Person ist. Außerdem kannst nur du dieser Person eine Rolle zuweisen.

Ein Name allein reicht über zwei Domains hinweg nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen unter verschiedenen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn es weitere Verbindungen gibt, etwa gemeinsame Personen oder ein kleines Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) braucht es mehr, zum Beispiel dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer fremden Adresse deinen Namen verwendet, wird nie als mögliche Übereinstimmung vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn über verschiedene Domains hinweg nur der Vorname übereinstimmt, etwa bei „Sam“ und „Sam Lee“, wird eine Übereinstimmung nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname mit einer Person aus einem Meeting übereinstimmt, das über einen Chat erstellt wurde, oder wenn die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als offene Frage aufgeführt.

**Alle zusammenführen** führt alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Einträge zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü **⋯** und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden der Eintrag und alles entfernt, was deine Machine über die Person weiß: Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben mit dieser Person bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird neben der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person wird zuerst verwendet. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich der Sendedialog, du kannst die E-Mail aber trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn sie innerhalb einer Woche nach drei vorübergehenden Fehlern nicht zugestellt werden kann. Die Markierung wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an die Adresse zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt wie [Organisationsdaten](organization-data.md) nachgeschlagen. Auf einer gehosteten Machine werden dafür nur ihr Name und die Domain ihrer Firma verwendet. Für Fotos erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, nie die Adresse selbst. Du kannst die Funktion unter „Einstellungen“ im Bereich „Sicherheit“ ausschalten: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Dieser Schalter deaktiviert außerdem das Auslesen von Websites vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Person gefunden wird, zeigt ihre Seite außerdem ihren Infotext, seit wann sie ihre aktuelle Rolle hat und die beiden Rollen davor. Auch die Vorbereitung auf Meetings verwendet diese Angaben. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Angaben ergänzt, die bereits abgerufen wurden: Jobtitel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn es dort selbst gespeichert ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Jobtitel und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats übernommen: bis zu 50 pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. Die Personen werden darüber nicht benachrichtigt. Ein Facebook-Geburtstagsimport ergänzt das Profilbild einer Person, die noch kein Foto hat, wenn du es speicherst ([Routinen](routines.md)). Alle Angaben bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie des Arbeitsfotos mit dem geteilten Eintrag einer Person geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Nummern, auch Aliase, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ findest du deine Adressen und die jeweilige Quelle. Du kannst sie unter „Einstellungen“ im Bereich „Konto“ ändern. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der jeweiligen Seite unter **Für dich** angezeigt, mit den Wörtern, die auf die Rolle hinweisen, etwa einer Berufsbezeichnung. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch etwas von deiner Seite, zum Beispiel deine Nachrichten oder Meetings mit der Person. Deine Bestätigung ist nicht nötig. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite oder über **⋯** in der jeweiligen Zeile unter **Letzte Änderungen** kannst du die Angaben korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über jemanden weiß

Fakten über eine Person findest du auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du eine weitere in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über die Person** wird er wieder zu einer allgemeinen Erkenntnis unter **Lernen**, **Fakten**.
- **Entfernen** löscht ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Angaben, die deine Machine über sie geändert oder gelernt hat: eine Rolle, der Arbeitsort, die Beziehung zwischen zwei Personen, ein Fakt oder eine Änderung an einem Projekt. Jede Zeile enthält Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Angabe nicht stimmt, kannst du sie über **⋯** direkt in der jeweiligen Zeile korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht **Heute 4 Personen aktualisiert** und nennt die Personen. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt.
