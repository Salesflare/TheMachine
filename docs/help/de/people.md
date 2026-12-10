---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ee1b98bceea2f0b
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand zur Liste hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Shops) zählt für die zugehörige Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid ("Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt."). Der letzte Kontakt wird etwa als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, ältere Kontakte als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** steht hier, zusammen mit der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein geschäftlicher oder privater Kontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Chat.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa eine geschäftliche E-Mail-Adresse mit der eigenen Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du der Person geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Meistens geschieht das einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person, etwa einer neuen Frist oder einer zurückgezogenen Bitte, innerhalb weniger Stunden.

Eine vage Zeile wird ausgelassen. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile verweist auf ihre Quelle. Nachrichten von einem Tag werden mit einem gemeinsamen Datum und ihrer Anzahl zusammengefasst und gemeinsam geöffnet.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Vorstellungen. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Bei Meeting-Vorbereitungen werden daraus nur die Zeilen für die jeweilige Aufgabe verwendet, also entweder aus Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, der mit dem Neuesten beginnt: E-Mails, Meetings und deren Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben wird jeweils eine Quelle angezeigt. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war, jede Person einmal. Gibt es Notizen oder ein Transkript, steht dort **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Wenn du auf einer Seite über dem Verlauf auf **Team** tippst, werden auch von Teammitgliedern geteilte Einträge angezeigt, jeweils mit Angabe der Quelle. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Eine Chat-Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, wobei die neueste Nachricht aufgeklappt ist. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, und die Felder **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff oben groß, jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe auf den Namen, das Foto oder den freien Bereich im Kopf einer Chat- oder E-Mail-Unterhaltung, um **Infos zur Unterhaltung** zu öffnen. Du findest die Infos auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf einem Handy werden sie auf einem eigenen Bildschirm angezeigt. Scrolle nach unten, um die späteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem die Unterhaltung stattfindet, die Telefonnummer oder Adresse und den Kanal, **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück, an der Stelle, an der du warst, und danach zur Unterhaltung. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, wird ebenfalls die Seite der Person geöffnet. Personen, die Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, sofern verfügbar, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, die neueste zuerst. Danach folgen die weiteren Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder die Initialen des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Auch eine Unterhaltung, auf die du von hier aus nicht antworten kannst, wird zum Lesen geöffnet. Unten steht der Grund, zum Beispiel dein eigener Beitrag in einem Slack-Kanal, da Antworten von hier aus an eine einzelne Person gehen.

Wenn sich der Name nur aus dem Teil einer E-Mail-Adresse vor dem @ ergibt, zeigt der Posteingang, der Kopf der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreicht werden kann, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, der Name der Person und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe unten in das Feld, um eine Nachricht einzugeben. Drücke zum Senden die Eingabetaste oder die runde Senden-Schaltfläche, mit Umschalt+Eingabetaste fügst du eine neue Zeile ein. Auf einem Handy fügt die Eingabetaste eine neue Zeile ein und die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, tippe auf **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder nutze die Zurück-Funktion deines Handys, um zur Liste und zur vorherigen Position zurückzukehren.

Eine E-Mail-Antwort sieht aus wie in Gmail. Tippe auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um eine Nachricht zu schreiben. Der Cursor steht dabei schon im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** werden Bcc und Betreff angezeigt. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail, die du über **•••** einblendest, stehen unter deinem Text.

Auf einem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf gespeichert. Über das Papierkorb-Symbol verwirfst du ihn. **Rückgängig** ist einige Sekunden lang verfügbar.

Auf einem Handy oder nachdem du **In eigenem Fenster öffnen** ausgewählt hast, führt der Zurück-Pfeil zurück zum Thread. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy nimmt die Kamera daneben ein Foto auf. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien werden über WhatsApp und E-Mail gesendet, andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld mit einem × zum Entfernen angezeigt. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text wird darunter eingefügt. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Tippe unter einem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Tippe auf das × neben einem Anhang, um ihn zu entfernen.

Tippe auf den Funkel-Button (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bis du auf „Senden“ tippst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche Apps) sowie **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, stehen dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Nachdem du auf „Senden“ getippt hast, bleibt die Unterhaltung geöffnet. Deine Nachricht wird sofort unten angezeigt und bleibt mit „Wird gesendet …“ markiert, bis sie gesendet wurde. Wenn das nicht klappt, steht dort **Nicht gesendet**. Tippe auf **Erneut versuchen**, um die Nachricht noch einmal zu senden. Wenn du die Unterhaltung später öffnest, ist die Nachricht weiterhin zu sehen, bevor die App selbst synchronisiert wurde.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Wie jede gesendete Nachricht wird er unter „Aktivität“ angezeigt. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, bleibt die Nachricht in einer Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Für Meetings, Benachrichtigungen und von Teammitgliedern geteilte Nachrichten gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach dem Typ auf ihrer Seite sortiert. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (etwa eine Ehefrau oder ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf einem Handy in der oberen Leiste auf **+**. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und eine Organisation ein. Wenn sich bereits eine ähnliche Person in deinem Graph befindet, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt gespeichert, auch wenn es noch keine Nachrichten mit ihr gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie die Einstufung als geschäftlich oder privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** lässt alles unverändert.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten verwendet.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, eines der gefundenen Fotos oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und zoome mit dem Regler, dem Mausrad oder einer Fingerbewegung heraus, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, wirst du auf ihrer Seite gefragt, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz bei dem Paar angezeigt, danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es keine offenen Fragen mehr gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein gleicher Name allein reicht bei unterschiedlichen Domains nie aus, da jede Person einen beliebigen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung angezeigt, wenn etwas anderes sie verbindet, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) muss noch etwas dazukommen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine weiteren Adressen unter „Einstellungen“ unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur dann vorgeschlagen, wenn sie dieselbe Telefonnummer oder dasselbe LinkedIn-Profil haben.

Wenn nur ein Vorname zu einem Meeting passt, das über einen Chat erstellt wurde, oder wenn die Adresse einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als offene Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person dauerhaft löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, danach **Löschen**. Die Person und alles, was deine Machine über sie weiß, werden entfernt: der Eintrag, Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben mit dieser Person bleiben erhalten, aber ihr Name wird daraus entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht über einen Import oder eine Aufgabe zu Facebook-Geburtstagen, in der ihr Name oder ihre Adresse steht. Dieser Schritt kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an eine Person unzustellbar ist, wird ihre Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nicht an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich der Sende-Dialog, du kannst die E-Mail aber trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche dreimal vorübergehend fehlschlägt. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an die Adresse zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Ort nachgeschlagen, wie unter [Organisationsangaben](organization-data.md). Bei einer gehosteten Machine werden dafür nur der Name und die Firmendomain abgefragt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst die Funktion in **Einstellungen** unter „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit diesem Schalter wird außerdem das Einlesen von Websites vor einem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zu einer Person findet, werden auf ihrer Seite auch der Über mich-Text, die Dauer in ihrer aktuellen Position und ihre beiden vorherigen Positionen angezeigt. Die Informationen fließen auch in Vorbereitungen ein. Der Über mich-Text wird nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Angaben ergänzt, die die jeweiligen Dienste schon kennen: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google-Kontakten und Salesflare sowie ein Kontaktfoto aus Salesflare, sofern der Dienst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten hinzu. Außerdem werden die Jobtitel und Firmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und die Verbindung mit deinen Telegram-Chats abgerufen: bis zu 50 Abfragen pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen nutzen dasselbe Tageslimit. Beim Import von Facebook-Geburtstagen wird das Profilbild einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Die Bilder bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit einem geteilten Personeneintrag gespeichert. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie von dir geänderte oder entfernte Fotos werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, einschließlich Alias-Adressen, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ findest du deine Adressen und die jeweilige Quelle. Ändern kannst du sie in **Einstellungen** unter „Konto“. Um deine Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, aus denen die Rolle hervorgeht, etwa einem Titel. Wenn jemand sagt, dass die Person deine Buchhalterin oder Kundin ist, reicht das nicht aus. Auch Nachrichten oder Meetings von dir mit dieser Person müssen darauf hindeuten. Du musst die Angaben nicht bestätigen. Falsch? Mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du das korrigieren. Die Machine lernt aus deinen Änderungen.

## Was die Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten hinzufügen. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** änderst du den Fakt direkt.
- Mit **Nicht über diese Person** wird der Fakt wieder zu einem allgemeinen Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird der Fakt überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, findest du, was deine Machine über sie geändert oder gelernt hat: eine Rolle, den Arbeitsplatz, die Beziehung zwischen zwei Personen, einen Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn ein Eintrag falsch ist, kannst du ihn direkt über **⋯** korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du die übrigen.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
