---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: ad77082c9f6afed6
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Verborgene Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Eigenname eines Shops) zählt zu seiner Organisation und nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Mit **‹ Posteingang** kehrst du zur Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link wird am Computer und auf dem Handy angezeigt.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglicher Austausch · zuletzt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegendem Kontakt steht dort ein Datum. Zeig darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf einen Eintrag, um anzurufen oder zu schreiben, oder **Kopieren**, um ihn zu kopieren. Auch der **Geburtstag** wird hier angezeigt, mit Angabe der Quelle (Google Kontakte, Google Calendar, Facebook, deine Notizen oder du): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: was die Person für dich ist, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext entwerfen. Auf dem Handy befindet sich die Einladen-Schaltfläche unter dem Status.
- **Auch auf**: die anderen Orte, an denen ihr miteinander kommuniziert. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen die Person gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie den **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa wenn eine geschäftliche E-Mail mit der eigenen Adresse in CC eingeht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine formuliert sie neu, wenn es etwas Neues gibt, nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal täglich, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder einer zurückgezogenen Anfrage.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle: Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl gruppiert und lassen sich zusammen öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung nach deinen Vorstellungen formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Die Vorbereitungen für Meetings verwenden sie, aber nur die Zeilen von der Seite der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, zuerst die frühesten. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting wird angezeigt, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind privat: Im Graph deines Teams ist nur sichtbar, was deine Freigabeeinstellungen erlauben. Auf einer Seite kannst du mit **Team** über dem Verlauf Inhalte anzeigen, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine eigenen Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Das Eingabefeld befindet sich unten. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht aufgeklappt. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff oben groß, darunter wird jede Nachricht als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind zu einer Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Kopf einer Chat- oder E-Mail-Unterhaltung auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy werden sie als eigener Bildschirm geöffnet. Scrolle nach unten, um die späteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal, außerdem **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben der Unterhaltung (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu allen geöffneten Infos zurück.

Bei Gruppen, Channels oder E-Mails an mehrere Personen steht oben der jeweilige Name, bei einem Slack-Channel zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, sofern vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung werden zuerst die Personen aufgeführt, die Nachrichten geschrieben haben, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst auflistet, alphabetisch nach Namen. Neben jeder Nachricht steht das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht der Grund unten.

Schreib in einem [Slack-Channel oder einer Gruppen-DM](slack.md#what-it-can-send) in das Feld, um eine Nachricht in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Channel zurückzukehren. Deine Nachricht erscheint unten, sobald du **Senden** drückst.

Bei WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angeordneten Posteingang befinden sich der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Ist genug Platz für drei Spalten, bleiben die **Infos zur Unterhaltung** rechts sichtbar. Deshalb werden sie nicht im Menü **⋮** angezeigt. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet wurde, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der einzige bekannte Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, der Unterhaltungskopf und die **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Foto eines Absenders über einer Chatnachricht, auf einen Namen im E-Mail-Kopf oder in den **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Mit „Zurück“ kannst du an der Stelle weiterlesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klicken auf den Namen ein Menü mit der Adresse oder Telefonnummer, falls vorhanden. **Nachricht** öffnet eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, der Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreib in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für einen Zeilenumbruch. Auf dem Handy erzeugt die Eingabetaste einen Zeilenumbruch. Die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben beim Laden von Fotos bei der neuesten Nachricht. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht als eigener Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder benutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor befindet sich dann im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um seine Adresse anzuzeigen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du hinter **•••** unter deinem Text.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort im ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text wird als Entwurf gespeichert. Über das Papierkorbsymbol verwirfst du ihn. Danach kannst du einige Sekunden lang **Rückgängig** wählen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf gespeichert. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Im Chat wird sie beim Tippen ausgeblendet. Dateien werden über WhatsApp und E-Mail gesendet. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld mit einem × zum Entfernen angezeigt. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text wird darunter eingefügt. Bei einer E-Mail kannst du bis zu fünf Dateien anhängen.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit dem × kannst du einen Anhang entfernen.

Drücke auf den Glitzer (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bis du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** der App **öffnen**.

Im Posteingang und in einem Unterhaltungsfenster sind die **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn die Unterhaltung dort vorhanden ist. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Nach dem Senden bleibt die Unterhaltung geöffnet und deine Nachricht erscheint sofort unten rechts. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um [den Versand zu stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu probieren. Eine gesendete Antwort bleibt in der Unterhaltung sichtbar, wenn du sie später öffnest, auch wenn die App selbst noch nicht synchronisiert wurde.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, wird dein Text für das nächste Mal gespeichert. In der Aktivität wird er wie jede andere gesendete Nachricht angezeigt. Wenn **Später senden** oder eine Weiterleitung nicht eingerichtet werden kann, wartet sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Meetings, Benachrichtigungen und geteilte Nachrichten von Teammitgliedern haben diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** führen Personen nach ihrem Typ auf, der auf ihrer Seite angezeigt wird. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls sind deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (eine Ehefrau, ein Vater), privat, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben auf der Personenliste oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Gibt es in deinem Graph bereits eine ähnliche Person, wird sie zuerst im Formular angezeigt. Du kannst stattdessen deren Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen sowie die Beziehung zu dir und die Zuordnung zu Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben bei Zusammenführungen erhalten. Mit **Speichern** übernimmst du die Änderungen, mit **Abbrechen** verwirfst du sie.

Am Computer endet ein langer Name in der Kopfzeile beim Bearbeiten mit Auslassungspunkten, wenn er nicht ganz hineinpasst. Zeig darauf oder sieh im Feld **Name** nach, um ihn vollständig anzuzeigen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei Telefonnummern und E-Mail-Adressen bleibt Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link, falls verfügbar, den öffentlichen Nutzernamen der Person. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden und bei **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein für die Person gefundenes Foto oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Zieh es, um es im Kreis zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Ziehbewegung an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben auf der Personenliste wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** geöffnet. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz beim Personenpaar angezeigt. Danach verschwindet es aus der Liste. Die Liste verschwindet, sobald es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, etwa acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da ihn jeder eingeben kann. Zwei Adressen mit verschiedenen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn es eine weitere Verbindung gibt, etwa gemeinsame Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) muss mehr übereinstimmen: die Firma, Telefonnummer oder das LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie als mögliche Übereinstimmung vorgeschlagen. Füge stattdessen deine weiteren Adressen unter Einstellungen, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn bei verschiedenen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei übereinstimmender Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting übereinstimmt, das über einen Chat erstellt wurde, oder wenn die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste gleichzeitig zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie gespeichert hat: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe für Facebook-Geburtstage mit ihrem Namen oder ihrer Adresse. Dieser Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Versandfenster darauf hin. Du kannst die Nachricht trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn innerhalb einer Woche drei vorübergehende Fehler auftreten. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an diese Adresse zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie [Organisationsdetails](organization-data.md) nachgeschlagen. Auf einer gehosteten Machine werden dabei nur ihr Name und die Domain des Unternehmens abgefragt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Deaktiviere die Funktion in den **Einstellungen** unter „Sicherheit“: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Dieser Schalter deaktiviert ebenfalls das Auslesen der Website vor dem ersten Meeting und die Websuche (siehe [Vorbereitung auf deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn beim Nachschlagen Informationen gefunden werden, zeigt die Seite der Person auch den Infotext sowie an, seit wann sie ihre aktuelle Rolle innehat, und ihre beiden vorherigen Rollen. Die Vorbereitungen berücksichtigen diese Angaben ebenfalls. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden durch bereits gelesene Informationen ergänzt: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn Salesflare selbst ein Bild gespeichert hat. Zeig auf die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deinem Unternehmen und von deinen Outlook-Kontakten sowie Berufsbezeichnungen und Unternehmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Verbindung zu Telegram-Chats abgerufen: bis zu 50 Abfragen pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird beim Speichern das Profilfoto einer Person ohne Foto hinzugefügt ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem freigegebenen Eintrag einer Person geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Du kannst sie in den **Einstellungen** unter „Konto“ ändern. Um deinen Kontakt an einen Kollegen oder Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die auf die Rolle hinweisen, etwa eine Berufsbezeichnung. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa eigene Nachrichten oder Meetings mit der Person. Deine Bestätigung ist nicht erforderlich. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. Die Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Informationen über die Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ stehen allgemeine Informationen. Mit **Hinzufügen** kannst du in deinen eigenen Worten weitere Informationen festhalten. Jede Information hat ein Menü:

- **Bearbeiten** ändert sie direkt.
- Mit **Nicht über** diese Person wird sie wieder zu einer allgemeinen Information unter **Lernen**, **Fakten**.
- **Entfernen** löscht sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts eingeklappt, stehen Informationen, die deine Machine geändert oder neu gelernt hat: eine Rolle, der Arbeitsort, die Beziehung zwischen zwei Personen, eine Tatsache oder eine Projektänderung. Jede Zeile zeigt Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über** diese Person oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, wird in der Personenliste ein kleiner Punkt angezeigt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** mit den Namen der Personen. Siehe [Der Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu diesem Eintrag.
