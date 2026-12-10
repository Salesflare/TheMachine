---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie Infos dazu, wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0a1a726d1f6ddab6
---
Alle, mit denen du Kontakt hast, sortiert nach Nähe, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, solange du nicht antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Über „Als Person anzeigen“ kannst du jemanden hinzufügen. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Shops) zählt für die Organisation, nicht als Person, auch wenn du ihm schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglicher Austausch · zuletzt gestern Kontakt · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob es ein Arbeits- oder Privatkontakt ist und zu deiner Family Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen du mit der Person sprichst. **Slack** öffnet ihr Profil in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit der eigenen Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und Firma oder Nachname übereinstimmen.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: Was beschlossen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, nur für Personen, mit denen du wirklich Kontakt hast, und prüft vorher jede Zeile. In der Regel einmal täglich, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder einer zurückgenommenen Bitte.

Vage Aussagen lässt The Machine weg. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung umformulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Bei Meeting-Vorbereitungen wird die Zusammenfassung verwendet, aber nur die Zeilen aus dem jeweiligen Aufgabenbereich (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** siehst du die übrigen. Bei einem Meeting werden alle Teilnehmenden jeweils einmal angezeigt. Für Meetings mit Notizen oder Transkript erscheint **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind privat: Im Team Graph werden nur Inhalte angezeigt, die deine Freigaberegeln erlauben. Auf einer Seite blendet **Team** über dem Verlauf Inhalte ein, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, die neueste Nachricht zuerst. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread verfasst. **An** und **Betreff** sind bereits ausgefüllt.

Oben steht der Betreff des E-Mail-Threads groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe wie in WhatsApp oben in einem Chat oder einer E-Mail auf den Kopfbereich, um **Infos zur Unterhaltung** zu öffnen. Dort siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die Aufgaben des Chats (**Erledigte anzeigen**), die darin geteilten Fotos, Dateien und Links, die beteiligten Personen und alle Organisationen, die der Graph ihnen zuordnet, samt Domains.

Jeder Eintrag öffnet die jeweilige Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück, genau dorthin, wo du warst, und danach zur Unterhaltung. Auch über den Namen eines Absenders in einem E-Mail-Thread kannst du die Seite der Person öffnen. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben die Gruppe mit ihrem eigenen Namen (ein Slack-Kanal als #name), nicht der Name oder das Foto der Person, die zuletzt geschrieben hat. Bei einer Telegram-Gruppe wird dort ihr eigenes Foto angezeigt. Unter den Infos stehen zuerst alle Personen, von denen in der Gruppe Nachrichten eingegangen sind, neueste zuerst. Danach kommen die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, nach Namen sortiert. Bei jeder Nachricht wird das Foto oder werden die Initialen des Absenders angezeigt.

Im Posteingang kannst du auf eine Zeile klicken oder tippen oder die Eingabetaste drücken, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Auch eine Unterhaltung, auf die du hier nicht antworten kannst, wird zum Lesen geöffnet. Unten steht der Grund, zum Beispiel dein eigener Beitrag in einem Slack-Kanal, da Antworten von hier aus nur an eine Person gesendet werden.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort angezeigt, zusammen mit „Wird geladen …“. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder tippe auf die runde Senden-Schaltfläche, um die Nachricht zu senden. Mit Umschalt+Eingabetaste fügst du einen Zeilenumbruch ein. Auf einem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue Nachricht eingeht, tippe auf **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy wird eine Nachricht in einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Tippe auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die Adresse zu sehen, oder auf sein ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text, hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort im ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text wird als Entwurf gespeichert. Über das Papierkorb-Symbol kannst du ihn verwerfen. **Rückgängig** steht dir einige Sekunden lang zur Verfügung.

Auf einem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, führt der Zurück-Pfeil zum Thread. Dein Text wird als Entwurf am Ende des Threads gespeichert. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Tippe auf die Büroklammer, um eine Datei zu senden: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird die Kamera ausgeblendet, während du schreibst. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt und lässt sich über × entfernen. WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter gesendet. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread, mit der ursprünglichen E-Mail und ihren Anhängen unter deinem Text. Über × kannst du einen Anhang entfernen.

Tippe auf das Funkeln (**Entwurf für mich erstellen**), um einen Entwurf erstellen zu lassen, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ tippst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später gespeichert. Er erscheint wie jede gesendete Nachricht unter „Aktivität“. Kann die Nachricht nicht gesendet werden, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine eigene Auswahl unter **Bearbeiten** hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (etwa eine Ehefrau oder ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf einem Handy in der oberen Leiste auf **+**. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihre Seite öffnen. Über **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Sobald die erste Nachricht eingeht, wird sie der Person zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich sowie „Arbeit“ oder „Privat“ ändern. Im Feld **Notizen** kannst du festhalten, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Bei einem leeren Namen wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Aufziehgeste an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig ausgerichtet. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Über **Prüfen** kannst du sie unter **Gleiche Person?** aufrufen. **Zusammenführen** führt sie zusammen, einschließlich aller Nachrichten, Notizen, Rollen und Projekte. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name reicht bei unterschiedlichen Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn noch etwas anderes sie verbindet, etwa dieselben Personen oder ein kleines Projekt. Bei einem gleichen Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, etwa dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname zu einem Meeting passt, das über einen Chat erstellt wurde, oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet keinen Link, um das herauszufinden.

Eine gemeinsame Adresse, etwa info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als offene Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** werden sie direkt danach wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person wird unter **Zusammengeführt aus** angezeigt, warum. Über **Rückgängig** kannst du die Personen wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**. Bestätige mit **Löschen**. Die Person und alle Informationen, die deine Machine über sie kennt, werden entfernt: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird daraus entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit dem Hinweis **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse dieser Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist sie die einzige Adresse, warnt dich das Sendefenster, du kannst die E-Mail aber trotzdem senden.

Eine Adresse gilt als unzustellbar, wenn der Mailserver meldet, dass sie nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt werden kann.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain ihres Unternehmens verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Deaktiviere die Suche unter **Einstellungen**, im Bereich „Sicherheit“: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch die Website-Recherche vor dem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, werden auf der Seite der Person auch ihr Infotext, der Beginn ihrer aktuellen Rolle und die zwei vorherigen Rollen angezeigt. Die Vorbereitungen verwenden diese Informationen ebenfalls. Der Infotext wird dabei nur genutzt, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Informationen ergänzt, die bereits aus anderen Quellen bekannt sind: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google-Kontakten und Salesflare sowie das Kontaktfoto aus Salesflare, sofern Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deinem Unternehmen sowie von deinen Outlook-Kontakten. Außerdem werden Jobtitel und Unternehmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung übernommen: jeweils bis zu 50 pro Tag, nur für Personen, die bereits in deinem Graph sind. Es wird nichts an sie gesendet. Beim Import von Facebook-Geburtstagen wird beim Speichern das Profilbild einer Person ohne Foto hinzugefügt ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) eines Work Fleet wird eine kleine Kopie eines Arbeitsfotos mit dem geteilten Eintrag einer Person geteilt. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Nummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deinen eigenen Kontakt mit einer Teamkollegin oder einem Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt. Dazu gehören nur die Wörter, die die Rolle bezeichnen, zum Beispiel ein Titel. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa eigene Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Über **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über eine Person weiß

Fakten über die Person findest du auf ihrer Seite unter **Über die Person bekannt**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du in deinen eigenen Worten eine weitere hinzufügen. Zu jeder Tatsache gibt es ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über die Person** machst du sie wieder zu einer allgemeinen Tatsache. Sie erscheint dann unter **Lernen**, **Fakten**.
- Mit **Entfernen** löschst du sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Informationen, die deine Machine geändert oder neu gelernt hat: eine Rolle, der Arbeitsplatz, die Verbindung zwischen zwei Personen, eine Tatsache oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Angabe falsch ist, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Informationen deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht **Heute 4 Personen aktualisiert** und nennt die Personen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Über **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen.
