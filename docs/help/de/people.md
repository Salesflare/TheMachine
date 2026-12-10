---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 396d8f1f0ae73f3f
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“, unterhalb der Liste. Mit **Als Person anzeigen** nimmst du jemanden in die Liste auf. Felder, Tags und Import funktionieren in allen drei Listen gleich, und jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Shops) zählt zur entsprechenden Organisation, nicht als Person, auch wenn du ihm schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegenden Kontakten als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**, um sie zu kopieren. Auch der **Geburtstag** steht hier, mit Angabe der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet das Profil in Slack oder euren neuesten Slack-Thread.
- Die **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihren **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse, bei der die eigene Adresse in CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und Firmenname oder Nachname übereinstimmen.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Meistens einmal täglich, innerhalb weniger Stunden, wenn sich etwas mit der Person ändert, zum Beispiel eine neue Frist oder eine zurückgezogene Bitte.

Vage Aussagen lässt The Machine weg. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle: Nachrichten von einem Tag werden mit Datum und Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung selbst formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung zurück an The Machine.

Vorbereitungen für Meetings verwenden diese Zusammenfassung, aber nur die Zeilen aus dem Bereich dieser Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und deren Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats in WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle auswählen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, nach Zeitpunkt sortiert. Mit **Alle anstehenden zeigen** siehst du auch die übrigen. Bei einem Meeting wird angezeigt, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Der Graph deines Teams zeigt nur, was deine Freigabeeinstellungen erlauben. Auf einer Seite blendet **Team** über dem Verlauf Inhalte ein, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich direkt aus dem Verlauf, der Suche, dem Posteingang oder einer Aufgabe. Unten befindet sich das Eingabefeld. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread mit der neuesten Nachricht. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

In einem E-Mail-Thread steht der Betreff oben in großer Schrift. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind zu einer Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **frühere Nachrichten**, um die übrigen zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, CC und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe oben in einem Chat oder einer E-Mail wie in WhatsApp auf **Infos zur Unterhaltung**, um zu sehen, mit wem du schreibst, die Nummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben (mit **Erledigte anzeigen**), die Fotos, Dateien und Links aus den Nachrichten, die zugehörigen Personen und alle Organisationen, die der Graph für sie kennt, einschließlich ihrer Domains.

Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zu den Unterhaltungsinfos an der Stelle zurück, an der du warst, und von dort wieder zur Unterhaltung. Auch der Name eines Absenders in einem E-Mail-Thread öffnet dessen Seite. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen wird oben die Gruppe mit ihrem eigenen Namen angezeigt (ein Slack-Kanal als #name), nicht der Name oder das Foto der Person, die zuletzt geschrieben hat. Eine Telegram-Gruppe zeigt dort ihr eigenes Foto. In den Infos werden zuerst alle angezeigt, von denen Nachrichten in der Gruppe gesehen wurden, neueste zuerst. Danach folgen die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, nach Namen sortiert. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Im Posteingang kannst du auf eine Zeile klicken oder tippen oder die Eingabetaste drücken, um sie genauso zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links stehen und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Auch eine Unterhaltung, auf die du von hier aus nicht antworten kannst, öffnet sich zum Lesen. Unten steht der Grund, zum Beispiel dein eigener Beitrag in einem Slack-Kanal, da Antworten von hier aus nur an eine Person gehen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem Symbol der App, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neuesten Nachrichten stehen unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe in das Feld unten, um zu schreiben. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf dem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder nutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Über das Symbol vor den Namen kannst du zwischen den drei Optionen wechseln. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du BCC und Betreff einblenden. Tippe auf einen Namen, um seine Adresse zu sehen, oder auf sein ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Mit dem Zurück-Pfeil kehrst du zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ die Option **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Tippe auf ×, um sie zu entfernen. WhatsApp unterstützt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread, und die E-Mail sowie ihre Anhänge stehen unter deinem Text. Tippe auf ×, um einen Anhang zu entfernen.

Drücke auf den Funkel-Button (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du ändern kannst. Gesendet wird erst, wenn du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und andere) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später erhalten. Er wird in der Aktivität wie jede gesendete Nachricht angezeigt. Kann die Nachricht nicht gesendet werden, bleibt sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** listen Personen nach dem Typ auf, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (etwa deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Jemanden hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen deren Seite öffnen. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Eine Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen. **Abbrechen** verwirft sie.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden und wenn du Personen mit **Zusammenführen** zusammenführst oder die Änderung mit **Rückgängig** rückgängig machst. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wird der Name geleert, erscheint wieder der Name aus den Nachrichten.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall gleichzeitig angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn es sich bei zwei Personen möglicherweise um dieselbe Person handelt, fragt die Seite danach. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden die Personen unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz bei dem Paar angezeigt, dann verschwindet es aus der Liste. Die Liste verschwindet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein gleicher Name allein reicht über zwei Domains nie aus, da jeder einen Namen eingeben kann. Zwei Adressen auf verschiedenen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es noch eine andere Verbindung gibt, etwa gemeinsame Kontakte oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, zum Beispiel dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen deine anderen Adressen unter **Einstellungen** und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn nur der Vorname bei unterschiedlichen Domains übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder wenn die Adresse einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als mögliche Zusammenführung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person stehen unter **Zusammengeführt aus** die Gründe. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Eine Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit dem Datum als **Unzustellbar** angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich der Sende-Bildschirm. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt wie unter [Organisationsdetails](organization-data.md) beschrieben nachgeschlagen. Bei einer gehosteten Machine werden dafür nur der Name und die Firmendomain abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, nie die Adresse selbst. Deaktiviere diese Funktion in **Einstellungen** unter „Sicherheit“ mit **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert auch das Auslesen der Website vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite auch den Infotext, seit wann die Person in ihrer aktuellen Rolle ist und ihre beiden vorherigen Positionen. Auch die Vorbereitungen verwenden diese Informationen. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Bio hat.

Deine Kontakte erhalten weitere Informationen aus Quellen, die sie bereits abgerufen haben: Jobtitel, Telefonnummer und Zeitzone aus Slack, Bio und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn dort eines gespeichert ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Jobtitel und Firmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 pro Tag und nur für Personen, die bereits in deinem Graph sind. Die Personen werden nicht benachrichtigt. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilfoto einer Person hinzu, wenn noch kein Foto vorhanden ist ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit einem geteilten Personeneintrag geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Nummern, auch Aliase, gehören immer zu dir und werden nie als andere Personen in deinem Graph behandelt. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen mit Angabe der jeweiligen Quelle. Ändere sie in **Einstellungen** unter „Konto“. Um deine Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Beziehung zu einer Person

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite unter **Für dich** angezeigt, nur mit den Wörtern, die die Rolle erkennen lassen, etwa einem Titel. Wenn jemand sagt, die Person sei deine Steuerberaterin oder dein Kunde, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa deine Nachrichten oder Meetings mit der Person. Es wird nicht auf deine Bestätigung gewartet. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten hinzufügen. Jeder Fakt hat ein Menü:

- Mit **Bearbeiten** änderst du den Fakt direkt.
- Mit **Nicht über die Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Informationen, die deine Machine geändert oder dazugelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** und nennt die Personen. Siehe [The Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt.
