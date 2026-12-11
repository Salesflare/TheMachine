---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie Infos dazu, wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1f1cc930c8d88e4f
---
Alle, mit denen du Kontakt hast, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Quittungen und andere Mailings fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Eigenname eines Geschäfts) zählt für die zugehörige Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegendem Kontakt steht dort ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder **Kopieren**. Auch der **Geburtstag** wird hier mit seiner Quelle angezeigt (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- Ihre **Personen** und **Projekte**, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie ihren **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass es sich um dieselbe Person handelt, etwa bei einer geschäftlichen E-Mail-Adresse mit der eigenen Adresse in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen: was entschieden, gefragt, geplant oder versprochen wurde, jeweils mit allen Namen. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich Kontakt hast. Außerdem prüft The Machine jede Zeile zuerst. Meist passiert das einmal am Tag, bei Änderungen an einer Sache mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder einer zurückgenommenen Anfrage.

Vage Aussagen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle: Nachrichten vom selben Tag werden unter einem gemeinsamen Datum mit ihrer Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Wünschen. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** überlässt du die Zusammenfassung wieder The Machine.

Meeting-Vorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und deren Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting siehst du, wer dabei war, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph des Teams siehst du nur, was deine Freigabeeinstellungen erlauben. Auf einer Seite kannst du über **Team** oberhalb des Verlaufs geteilte Inhalte von Teammitgliedern anzeigen. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten findest du das Eingabefeld. Eine Chat-Antwort geht in denselben Chat bei LinkedIn, WhatsApp, Slack und ähnlichen Diensten.

Eine E-Mail, auf die du antworten kannst, öffnet sich in ihrem Thread, die neueste Nachricht ist geöffnet. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort geht in diesen Thread, die Felder **An** und **Betreff** sind bereits ausgefüllt.

In einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads siehst du die erste und die letzte Nachricht. Klicke auf **weitere Nachrichten**, um die übrigen anzuzeigen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopfbereich auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf einem Handy öffnet sich dafür ein eigener Bildschirm. Scrolle nach unten, um die späteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Nummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Jeder Eintrag öffnet die zugehörige Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück, genau dorthin, wo du warst, und von dort zur Unterhaltung. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders tippst, wird die Person ebenfalls geöffnet. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, zum Beispiel ein Slack-Kanal als #name. WhatsApp- und Telegram-Gruppen zeigen, sofern vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung stehen zuerst die Personen, von denen Nachrichten vorliegen, die neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke Enter, während sie ausgewählt ist, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du in das Feld schreiben, um in der Unterhaltung zu posten, oder bei einer Nachricht **Im Thread antworten** auswählen. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Deine Nachricht erscheint unten, nachdem du auf **Senden** gedrückt hast.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, der Kopfbereich der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort zusammen mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke Enter oder die runde Senden-Schaltfläche, um zu senden, oder Umschalt+Enter für eine neue Zeile. Auf einem Handy fügt Enter eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, genau dorthin, wo du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail findest du hinter **•••** unter deinem Text.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**, wodurch die Antwort das ganze Fenster einnimmt.

Drücke Strg+Enter oder ⌘Enter, um zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. **Rückgängig** steht einige Sekunden lang zur Verfügung.

Auf einem Handy oder nachdem du **In eigenem Fenster öffnen** ausgewählt hast, bringt dich der Zurück-Pfeil zurück zum Thread. Dein Text bleibt am Ende als Entwurf gespeichert. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Tippen ausgeblendet. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats senden nur Text. Jede Datei wird oberhalb des Felds mit einem × zum Entfernen angezeigt. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text wird darunter eingefügt. Eine E-Mail kann bis zu fünf Dateien enthalten.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail und nicht im Thread gesendet, mit der E-Mail und ihren Anhängen unter deinem Text. Entferne einen Anhang mit dem zugehörigen ×.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Nach dem Senden bleibt die Unterhaltung geöffnet. Deine Nachricht erscheint sofort unten rechts, zunächst mit „Wird gesendet …“. Wenn sie nicht gesendet werden kann, steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um sie noch einmal zu senden. Wenn du die Unterhaltung später öffnest, bleibt sie dort, bevor die App selbst synchronisiert wurde.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal gespeichert. Er erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn sich **Später senden** oder eine Weiterleitung nicht einrichten lässt, wartet sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern ist diese Option nicht verfügbar.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** listen Personen nach ihrem Typ auf, der auf ihrer Seite angezeigt wird. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten sind deine Familie und Freunde sowie Personen, die mit dir verwandt oder befreundet sind (etwa deine Frau oder dein Vater), privat, egal von welcher Adresse sie schreiben. Dein Team sieht private Kontakte nie.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf einem Handy kannst du eine Person hinzufügen. Gib einen Namen ein und, falls vorhanden, eine E-Mail-Adresse und Organisation. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt auch dann erhalten, wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite änderst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich sowie die Auswahl Arbeit oder Privat. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten eingetragen.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor du speicherst, kannst du das Foto zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Foto hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** geöffnet. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt. Danach verschwindet das Paar aus der Liste. Die Liste wird ausgeblendet, wenn es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird niemals als dieselbe Person vorgeschlagen. Nur du kannst der Person eine Rolle zuweisen.

Ein Name allein reicht bei verschiedenen Domains nie aus, denn jeder kann denselben Namen angeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn etwas anderes sie verbindet, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand mit deinem Namen und einer Adresse, die nicht dir gehört, wird niemals vorgeschlagen. Füge deine anderen Adressen stattdessen unter „Einstellungen“ unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn nur ein Vorname bei verschiedenen Domains übereinstimmt, etwa „Sam“ und „Sam Lee“, werden sie nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting aus einem Chat übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird niemals mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles entfernt, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Versandfenster darauf hin. Du kannst trotzdem senden.

Eine Nachricht gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an die Adresse zugestellt wird.

## Berufsbezeichnung und Foto

Personen mit einer Firmenadresse erhalten eine Berufsbezeichnung, ein Foto, LinkedIn und eine Stadt. Die Informationen werden wie [Organisationsdetails](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain der Firma verwendet. Für Fotos erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Suche unter „Einstellungen“ im Bereich „Sicherheit“ deaktivieren: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Dieser Schalter deaktiviert außerdem das Auslesen von Websites vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite der Person auch ihren Infotext, seit wann sie ihre aktuelle Position innehat und ihre zwei vorherigen Positionen. Vorbereitungen verwenden diese Informationen ebenfalls. Den Infotext verwenden sie nur, wenn keine eigene Kurzbiografie vorhanden ist.

Deine Verbindungen werden durch Informationen ergänzt, die bereits gelesen wurden: Titel, Telefonnummer und Zeitzone aus Slack, Kurzbiografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn der Dienst selbst eines hinterlegt hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie Berufsbezeichnungen und Firmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos von Personen in WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung abgerufen: jeweils bis zu 50 Abfragen pro Tag und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Import von Facebook-Geburtstagen fügt das Profilbild einer Person ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag der Person übermittelt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und sind niemals Personen in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen mit ihrer jeweiligen Quelle. Ändere sie unter „Einstellungen“ im Bereich „Konto“. Um deinen eigenen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Worten, die die Rolle erkennen lassen, etwa einem Titel. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Dafür braucht es auch etwas von deiner Seite, zum Beispiel eigene Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite der Person oder mit **⋯** in der betreffenden Zeile unter **Letzte Änderungen** korrigieren. Die Machine lernt aus deinen Änderungen.

## Was deine Machine über eine Person weiß

Fakten über die Person findest du auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ stehen allgemeine Fakten. Mit **Hinzufügen** kannst du einen weiteren in deinen eigenen Worten hinzufügen. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über** die Person wird er wieder zu einem allgemeinen Fakt unter **Lernen**, **Fakten**.
- **Entfernen** löscht ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Informationen, die deine Machine über sie geändert oder gelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile enthält das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über** die Person oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. **Mehr anzeigen** zeigt die übrigen.

Bei Personen, deren Informationen deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie unter „Heute 4 Personen aktualisiert“ aufgeführt. Siehe [Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt erstellen.
