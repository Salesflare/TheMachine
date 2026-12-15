---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8a3b40c9b8cc4b79
---
Alle, mit denen du in Kontakt bist, sortiert nach Nähe, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen niemanden hinzu, solange du nicht antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Shops) zählt für die Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Mit **‹ Posteingang** kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link erscheint auf Computer und Handy.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglicher Kontakt · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Liegt er länger zurück, wird ein Datum angezeigt. Bewege den Zeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer, um anzurufen, oder auf eine E-Mail-Adresse, um zu schreiben. Du kannst sie auch **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, einschließlich der Quelle (Google-Kontakte, Google Calendar, Facebook, deine Notizen oder du selbst): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Kontakt aus dem Bereich Arbeit oder Privat ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext verfassen. Auf dem Handy steht die Schaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Docs](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen du mit der Person sprichst. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, an denen sie beteiligt ist, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa wenn eine geschäftliche E-Mail-Adresse zusammen mit der persönlichen Adresse in CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du dort geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: Was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist. Außerdem prüft The Machine jede Zeile vorher. Normalerweise passiert das einmal am Tag. Wenn sich etwas in einer Angelegenheit mit der Person ändert, etwa eine neue Frist oder eine zurückgenommene Bitte, geschieht es innerhalb weniger Stunden.

Eine unklare Zeile wird ausgelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle: Nachrichten vom selben Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung selbst. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Die Zusammenfassung wird für Meeting-Vorbereitungen verwendet, aber nur mit den Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team kann sie nicht sehen.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen an. Bei einem Meeting wird angezeigt, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar. The Machine zeigt im Team Graph nur, was deine Freigabeeinstellungen erlauben. Auf einer Seite werden mit **Team** über dem Verlauf Inhalte hinzugefügt, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Deine Antwort geht im selben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten ein.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Die neueste Nachricht ist geöffnet. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort geht in diesem Thread ein, mit ausgefüllten Feldern **An** und **Betreff**.

Bei einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile reduziert. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt und lassen sich öffnen oder herunterladen.

Tippe im Chat- oder E-Mail-Kopfbereich auf den Namen, das Foto oder den freien Bereich, um **Infos zur Unterhaltung** zu öffnen. Du findest die Option auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Element, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnen sie sich als eigene Seite. Scrolle nach unten, um die späteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem die Unterhaltung stattfindet, die Nummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Zurück führt dich zur Unterhaltung und zu allen Infos, die du geöffnet hast.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, wenn verfügbar, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ werden zuerst die Personen aufgelistet, von denen Nachrichten eingegangen sind, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder die Initialen des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du im Eingabefeld schreiben, um eine Nachricht in der Unterhaltung zu posten, oder bei einer Nachricht **Im Thread antworten** auswählen. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

In der nebeneinander angezeigten Posteingangsansicht stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du die Option nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name vorliegt, werden im Posteingang, im Kopfbereich der Unterhaltung und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chat-Nachricht, auf einen Namen im E-Mail-Kopfbereich oder unter **Infos zur Unterhaltung** oder auf eine von The Machine erkannte @Erwähnung. Wenn ein Profil vorhanden ist, öffnet es sich im Graph. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Wenn kein Profil vorhanden ist, öffnet sich über den Namen ein Menü. Darin wird, sofern verfügbar, die Adresse oder Telefonnummer angezeigt. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Drücke die Eingabetaste oder die Leertaste, während der Name ausgewählt ist, um die erste Aktion aufzurufen. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe ins Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy öffnet sich eine Nachricht als eigene Seite. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dabei in deinem Text. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text, hinter **•••**.

Auf einem Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang kannst du zwischen Antworten, Allen antworten und Weiterleiten wechseln. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du das mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** führt der Zurück-Pfeil zum Thread. Dein Text bleibt als Entwurf am Ende der Unterhaltung erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, klicke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird die Kamera ausgeblendet, während du schreibst. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld angezeigt und lässt sich mit × entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. In einer E-Mail- oder Intercom-Antwort kannst du bis zu fünf Dateien anhängen. Außerdem muss die Antwort Text enthalten.

Klicke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × entfernst du einen Anhang.

Klicke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf Senden klickst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App öffnen (WhatsApp, Gmail und andere) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** öffnen.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Dadurch wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit Zurück zur selben Unterhaltung zurück und behältst deine Leseposition bei.

Nachdem du auf Senden geklickt hast, bleibt die Unterhaltung geöffnet und deine Nachricht wird sofort unten angezeigt. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand zu [stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, wenn du sie später öffnest, auch bevor die App selbst synchronisiert wurde.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. In der Aktivität wird er wie jede Nachricht angezeigt, die du sendest. Wenn sich **Später senden** oder eine Weiterleitung nicht einrichten lässt, bleibt sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (etwa deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in der Personenliste oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen sowie eine E-Mail-Adresse und eine Organisation ein, falls bekannt. Wenn es bereits eine ähnliche Person in deinem Graph gibt, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn noch keine Nachrichten vorhanden sind. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen ändern, ebenso die Rolle der Person für dich und die Zuordnung zu Arbeit oder Privat. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** lässt du alles unverändert.

Auf einem Computer wird ein langer Name in der Kopfzeile der Bearbeiten-Ansicht mit Auslassungspunkten gekürzt. Bewege den Zeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Neben den Telefonnummern- und E-Mail-Zeilen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link, sofern verfügbar, den öffentlichen Namen der Person. Andernfalls steht dort **LinkedIn-Profil**. Beide Links öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Angaben der Person erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen löschst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Bild zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Bild auswählen oder **Bild entfernen**. Bevor das Bild gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Ziehbewegung an, bis das ganze Bild hineinpasst. Große Handyfotos werden verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Bild sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben in der Personenliste steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** geöffnet. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald keine Paare mehr zu prüfen sind.

Eine Person mit einer Adresse, die einer bekannten Adresse nur ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, weil ihn jede Person verwenden kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es eine weitere Verbindung gibt, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, zum Beispiel dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie zum Zusammenführen vorgeschlagen. Füge deine anderen Adressen stattdessen unter Einstellungen, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur dann zum Zusammenführen vorgeschlagen, wenn die Telefonnummer oder das LinkedIn-Profil übereinstimmt.

Wenn nur ein Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder die Adresse zu einer Person gehört, die du bereits kanntest, aber nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet keinen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse, etwa info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden dir zur Prüfung vorgeschlagen.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine ihrer Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie gespeichert hat: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird daraus entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Diese Aktion kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an eine Person unzustellbar ist, wird ihre Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich der Sende-Dialog darauf hin. Du kannst die E-Mail trotzdem senden.

Eine Nachricht gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gibt. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie unter [Organisationsangaben](organization-data.md) beschrieben nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain der Firma abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, nie die Adresse selbst. Du kannst das unter **Einstellungen**, im Bereich Sicherheit, deaktivieren: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Auslesen der Website vor dem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn Angaben zur Person gefunden werden, zeigt ihre Seite auch den Infotext, seit wann sie ihre aktuelle Stelle innehat und ihre beiden vorherigen Positionen. Diese Angaben werden auch bei Vorbereitungen gelesen. Der Infotext wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden um Angaben ergänzt, die bereits in den verbundenen Diensten vorliegen: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google-Kontakten und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Zeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten hinzu, außerdem die Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über die WhatsApp-Synchronisierung und die Telegram-Chat-Verbindung abgerufen: jeweils bis zu 50 Abfragen pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich das tägliche Limit. Ein Facebook-Geburtstagsimport fügt das Profilfoto einer Person ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie von dir geänderte oder entfernte Fotos werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ sind deine Adressen samt ihrer Quelle aufgeführt. Du kannst sie unter **Einstellungen**, im Bereich Konto, ändern. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Rolle für andere

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der Seite einer Person unter **Für dich** angezeigt. Dabei werden nur die Wörter angezeigt, die die Rolle erkennen lassen, etwa eine Berufsbezeichnung. Wenn jemand sagt, die Person sei deine Buchhalterin oder dein Kunde, reicht das nicht aus. Es braucht auch Hinweise von dir, etwa aus deinen eigenen Nachrichten oder Meetings mit der Person. Deine Zustimmung ist nicht erforderlich. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite oder über **⋯** in der Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Fakten über die Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** werden die allgemeinen Fakten gespeichert. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Jeder Fakt hat ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- Mit **Nicht über diese Person** wird er wieder zu einem allgemeinen Fakt unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt oberhalb des Verlaufs einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Änderung am Projekt. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt wieder an seinen vorherigen Ort zu verschieben. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert**, gefolgt von ihren Namen. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
