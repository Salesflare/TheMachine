---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Kurzfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 15ac704c14c643a9
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Rundmails fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Eigenname eines Geschäfts) zählt für die jeweilige Organisation und nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglich im Gespräch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Länger zurückliegende Kontakte erscheinen als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder **Kopieren**, um sie zu kopieren. Auch der **Geburtstag** wird hier angezeigt, samt Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [Graph](graph.md#birthday).
- **Mit dir**: in welcher Beziehung die Person zu dir steht, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit ihrer eigenen Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf „**Erneut versuchen**“. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf „**Stimmt etwas nicht?**“.

## Kurzfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine schreibt die Kurzfassung um, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Jede Zeile wird vorher geprüft. Normalerweise passiert das einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person aber innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Bitte zurückgezogen wurde.

Unklare Zeilen werden ausgelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Kurzfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten von einem Tag werden mit Datum und Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit „**Bearbeiten**“ kannst du die Kurzfassung nach deinen Vorstellungen formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Kurzfassung wieder an The Machine zurück.

Vorbereitungen für Besprechungen verwenden die Kurzfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Die Filter oben zeigen jeweils eine Quelle an. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Besprechungen stehen ganz oben unter **Demnächst**, die nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen Besprechungen. Bei einer Besprechung wird angezeigt, wer dabei war, jede Person nur einmal. Besprechungen mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Der Graph deines Teams zeigt nur, was deine Freigabeeinstellungen erlauben. Mit **Team** über dem Verlauf werden auf einer Seite die Inhalte angezeigt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Im Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Das Eingabefeld steht unten. Eine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread mit der neuesten Nachricht oben. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, Empfänger, Cc und Datum aufzurufen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe auf den Namen, das Foto oder eine freie Stelle in der Kopfzeile eines Chats oder einer E-Mail, um **Infos zur Unterhaltung** zu öffnen. Du findest den Eintrag auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement kurz hervorgehoben, das du antippst.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf einem Handy öffnen sie sich auf einem eigenen Bildschirm. Scrolle nach unten, um die späteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ stehen die Beteiligten, ihre Nummer oder Adresse und der Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, zum Beispiel bei einem Slack-Kanal als #name. WhatsApp- und Telegram-Gruppen zeigen, sofern verfügbar, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die anderen Mitglieder, die der Dienst auflistet, nach Namen sortiert. Bei jeder Nachricht wird das Foto oder die Initialen des Absenders angezeigt.

Im Posteingang kannst du auf eine Zeile klicken oder tippen oder die Eingabetaste drücken, um sie genauso zu öffnen. Auf einem großen Bildschirm bleibt die Liste links stehen und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht der Grund unten.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du im Eingabefeld eine Nachricht an die Unterhaltung senden oder bei einer Nachricht **Im Thread antworten** wählen. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

In der geteilten Ansicht des Posteingangs sind der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich angeordnet. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie dann nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, stehen die **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, werden im Posteingang, in der Kopfzeile der Unterhaltung und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild über einer Chat-Nachricht, einen Namen in einer E-Mail-Kopfzeile oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, öffnet es sich im Graph. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klicken auf den Namen ein Menü. Darin stehen, sofern verfügbar, die Adresse oder Telefonnummer. Mit **Nachricht** öffnest du eine bestehende Unterhaltung zwischen zwei Personen desselben Kontos, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Falls die Unterhaltung nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf einem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf einem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann im Textfeld. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** werden Bcc und Betreff eingeblendet. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Auf einem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar und daneben wird dein Foto angezeigt. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort über dem gesamten Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text wird als Entwurf gespeichert. Über das Papierkorbsymbol kannst du ihn verwerfen. Ein paar Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf einem Handy oder nach **In eigenem Fenster öffnen** führt der Zurück-Pfeil zum Thread. Dein Text bleibt am Ende als Entwurf gespeichert. Um ihn zu verwerfen, wähle **Entwurf verwerfen** unter ⋮.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf einem Handy kannst du mit der danebenstehenden Kamera ein Foto aufnehmen. In einem Chat weicht sie während des Schreibens zur Seite. Dateien werden über WhatsApp und E-Mail gesendet. Andere Chats senden nur Text. Jede Datei wird über dem Feld mit einem × zum Entfernen angezeigt. WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. E-Mails können bis zu fünf Dateien enthalten.

Klicke unter einem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail und nicht im Thread gesendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit dem × kannst du einen Anhang entfernen.

Klicke auf das Glitzersymbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf „Senden“ klickst. Das Menü **⋮** oben rechts enthält **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und ähnliche) sowie **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster sind die **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs findest du im Menü **⋮** außerdem **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der du die Unterhaltung geöffnet hast.

Nachdem du auf „Senden“ geklickt hast, bleibt die Unterhaltung geöffnet und deine Nachricht erscheint sofort unten rechts. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um das [Senden zu stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Sendevorgang steht **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, wenn du sie später öffnest, auch wenn die App noch nicht synchronisiert ist.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später gespeichert. In der Aktivität wird er wie jede andere von dir gesendete Nachricht angezeigt. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, wird sie in einer Aufgabe gespeichert, von der aus du sie senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine eine Antwort senden kann. Bei Besprechungen, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die dich als Familie oder Freund bezeichnen (zum Beispiel Ehefrau oder Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht private Kontakte nie.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf einem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits jemanden gibt, der ähnlich ist, zeigt das Formular diese Person zuerst an. So kannst du stattdessen deren Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen sowie die Beziehung zu dir und die Einstufung als Arbeits- oder Privatkontakt ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen. Mit **Abbrechen** bleiben die bisherigen Angaben erhalten.

Deine Änderungen bleiben bestehen, auch wenn die Details erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor das Bild gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis an die gewünschte Stelle und passe den Zoom mit dem Regler, dem Mausrad oder einer Aufziehbewegung an, bis das ganze Bild hineinpasst. Große Handyfotos werden für dich verkleinert und richtig ausgerichtet. Mit **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie identisch sind. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie zusammen, einschließlich aller Nachrichten, Notizen, Rollen und Projekte. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Die Liste verschwindet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht über zwei Domains hinweg nie aus, weil ihn jeder eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn sie durch etwas anderes verbunden sind, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie als Übereinstimmung vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden sie nur bei gleicher Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit dem Namen aus einer über einen Chat erstellten Besprechung übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden dir zur Prüfung vorgelegt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird daraus entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Sendeformular darauf hin. Du kannst die E-Mail trotzdem senden.

Eine Nachricht gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn innerhalb einer Woche 3 vorübergehende Fehler auftreten. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail dorthin zugestellt wird.

## Jobtitel und Foto

Bei Personen mit einer Firmenadresse werden Jobtitel, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Dadurch wird auch die [Websuche vor dem ersten Treffen](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Lesen der Website vor dem ersten Treffen und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite außerdem den Infotext der Person, seit wann sie in ihrer aktuellen Rolle ist und ihre beiden vorherigen Rollen. Auch die Vorbereitungen nutzen diese Informationen. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Informationen ergänzt, die bereits abgerufen wurden: Jobtitel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto von LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines speichert. Bewege den Mauszeiger über die Zeile unter dem Namen, um zu sehen, woher die Information stammt.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden die Jobtitel und Unternehmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 Abfragen pro Tag und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilbild einer Person hinzu, wenn noch kein Foto vorhanden ist ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag der Person übermittelt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und sind nie eine Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## In welcher Beziehung sie zu dir stehen

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite unter **Für dich** angezeigt, zusammen mit den Wörtern, aus denen die Rolle hervorgeht, etwa einem Titel. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch etwas von deiner Seite, zum Beispiel deine eigenen Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite oder **⋯** in der jeweiligen Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Machine lernt aus deinen Änderungen.

## Was die Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** werden allgemeine Fakten gesammelt. Mit **Hinzufügen** kannst du in deinen eigenen Worten einen weiteren Fakt ergänzen. Zu jedem Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- **Entfernen** löscht ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, steht, was deine Machine über sie geändert oder gelernt hat: eine Rolle, wo jemand arbeitet, wie zwei Personen miteinander verbunden sind, ein Fakt oder eine Änderung an einem Projekt. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile nicht stimmt, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste steht außerdem **Heute wurden 4 Personen aktualisiert**. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
