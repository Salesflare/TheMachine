---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: aaae2a1752631a1b
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat aber eigene Filter: siehe [Graph](graph.md).

Ein gemeinsam genutzter Posteingang (info@, Kundenservice, der Eigenname eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du ihm schreibst.

Jemand wird aufgeführt, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und wird zu Personen hinzugefügt, sobald der Name bekannt ist. Der Eigenname eines Dienstes (LinkedIn, Slack) wird nie als Name verwendet.

## Die Seite einer Person

Mit **‹ Posteingang** kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link erscheint auf Computer und Handy.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt steht („Täglich im Gespräch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegenden Kontakten als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder **Kopieren**. Hier steht auch der **Geburtstag**, einschließlich der Quelle (Google contacts, Google Calendar, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** eine Einladung entwerfen. Auf dem Handy befindet sich die Einladen-Schaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa eine Arbeitsadresse mit der eigenen Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn **Diese Seite konnte nicht geladen werden.** angezeigt wird, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was beschlossen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt sie neu, wenn es etwas Neues gibt, nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal am Tag, innerhalb weniger Stunden, wenn sich etwas mit der Person ändert, etwa eine neue Frist oder eine zurückgenommene Bitte.

Vage Aussagen werden weggelassen. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag werden mit Datum und Anzahl zusammengefasst und gemeinsam geöffnet.

Mit **Bearbeiten** formulierst du die Zusammenfassung selbst. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung zurück.

Vorbereitungen für Meetings verwenden sie, aber nur die Zeilen aus dem Bereich dieser Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting siehst du, wer dabei war, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar. Der Graph des Teams zeigt nur, was deine Freigabeeinstellungen erlauben. Auf einer Seite blendet **Team** über dem Verlauf Inhalte ein, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Eine Chat-Antwort geht in denselben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, die neueste Nachricht zuerst. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Die Antwort geht in diesen Thread. **An** und **Betreff** sind bereits ausgefüllt.

Bei einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads siehst du die erste und letzte Nachricht. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe auf den Namen, das Foto oder eine freie Stelle im Chat- oder E-Mail-Kopf, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnen sie sich auf einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, bei einem Slack-Kanal etwa #name. WhatsApp- und Telegram-Gruppen zeigen, wenn verfügbar, ihr eigenes Foto. In den Infos zur Unterhaltung stehen zuerst die Personen, von denen Nachrichten gefunden wurden, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen ihres Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie genauso zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) kannst du im Eingabefeld schreiben, um etwas in der Unterhaltung zu posten, oder bei einer Nachricht **Im Thread antworten** auswählen. Mit **×** schließt du die Thread-Antwort und kehrst zum Kanal zurück. Nach dem Klick auf **Senden** erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten erscheinen [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads), wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind E-Mail-Thread und Antwort mittig im Unterhaltungsbereich. Wenn Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, gibt es **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, zeigen der Posteingang, der Unterhaltungskopf und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chat-Nachricht, auf einen Namen im E-Mail-Kopf oder in **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Mit „Zurück“ kannst du an der Stelle weiterlesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klick auf den Namen ein Menü. Darin wird, falls verfügbar, die Adresse oder Telefonnummer angezeigt. Mit **Nachricht** öffnest du eine bestehende Unterhaltung zwischen euch beiden über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Mit der Eingabetaste oder der Leertaste auf dem Namen springst du zur ersten Aktion. Mit Escape schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Ist sie nicht erreichbar, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person und das App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm aus. Die neuesten Nachrichten stehen unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, tippe auf **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail befinden sich unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Im Menü am Anfang kannst du zwischen Antworten, Allen antworten und Weiterleiten wechseln. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort über dem ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du ihn mit **Rückgängig** wiederherstellen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Klicke auf die Büroklammer, um eine Datei zu senden: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Feld angezeigt und lässt sich mit × entfernen.

WhatsApp unterstützt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Bei einer E-Mail- oder Intercom-Antwort kannst du bis zu fünf Dateien anhängen, aber du musst auch Text eingeben.

Klicke unter einem E-Mail-Thread auf **Weiterleiten**, um ihn an jemand anderen zu senden. Er wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × kannst du einen Anhang entfernen.

Klicke auf den Funkelstern (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf „Senden“ klickst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und andere) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs findest du im Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang ist. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung und deiner Leseposition zurück.

Sobald du auf die Schaltfläche klickst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [abzubrechen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht dort **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu senden. Eine gesendete Antwort bleibt in der Unterhaltung sichtbar, auch bevor die App selbst sie synchronisiert hat.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, wird die gesendete Antwort für diese Aufgabe gezählt. Eine Erinnerungsnachricht verschiebt sie zurück zu **Wartet auf andere**. Wenn deine Machine auswerten muss, was durch die Antwort passiert ist, zeigt die Aufgabe an, dass die Antwort gesendet wurde und dass geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für später erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, weist dich eine Meldung darauf hin, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint unter Aktivität wie jede Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht zum Senden vorgemerkt werden konnte, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich zur Familie oder zu Freunden gehören (etwa eine Ehefrau oder ein Vater), als privat eingestuft, egal, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in der Personenliste oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits jemanden gibt, der infrage kommt, wird diese Person zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich sowie die Einstufung als Arbeits- oder Privatkontakt ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** verwirfst du sie.

Am Computer wird ein langer Name in der Kopfzeile beim Bearbeiten mit Auslassungspunkten gekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um ihn vollständig zu lesen.

Die Bearbeitungsfelder nutzen die ganze Breite des Seiteninhalts. Für die Zeilen mit Telefonnummern und E-Mail-Adressen bleibt Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link, falls verfügbar, den öffentlichen Handle der Person. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden, und ebenso beim **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wieder eingetragen.

Um das Foto zu ändern, klicke darauf: Wähle **Bild hochladen**, eines der gefundenen Fotos oder **Bild entfernen**. Vor dem Speichern kannst du das Foto zuschneiden. Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in der Personenliste steht, wie viele mögliche Dubletten es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. Mit **Zusammenführen** werden sie zusammengeführt, einschließlich aller Nachrichten, Notizen, Rollen und Projekte. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz beim Personenpaar angezeigt. Danach wird es aus der Liste entfernt. Die Liste verschwindet, sobald es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jeder kann einen beliebigen Namen eingeben. Zwei Adressen bei unterschiedlichen Domains werden nur dann zusammengeführt, wenn es eine weitere Verbindung gibt, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es weitere Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer fremden Adresse deinen Namen verwendet, wird nie als dieselbe Person vorgeschlagen. Füge stattdessen deine anderen Adressen unter Einstellungen und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei gleicher Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname bei einem Meeting übereinstimmt, das über einen Chat erstellt wurde, oder wenn die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als offene Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯, wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, etwa durch einen Import oder eine Aufgabe für Facebook-Geburtstage, in der ihr Name oder ihre Adresse steht. Der Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden nicht zugestellt werden kann, wird bei der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendeformular. Du kannst trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach 3 vorübergehenden Fehlern innerhalb einer Woche. Der Vermerk wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die E-Mail weiterhin als unzustellbar gezählt. Der Bericht bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person von demselben Postfach aus an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird für eine Nachfassnachricht die funktionierende Adresse und ihr E-Mail-Thread verwendet. Auch wenn Personen die Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse du verwenden sollst](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn und Stadt wie [Organisationsdetails](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Firmendomain verwendet. Für ein Foto erhält Gravatar einen Hash der Arbeitsadresse, niemals die Adresse selbst. Du kannst das unter **Einstellungen** im Bereich Sicherheit mit **Arbeitskontakte nachschlagen** deaktivieren.

Dadurch wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird außerdem das Lesen der Website vor dem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche die Person findet, zeigt ihre Seite auch ihren Infotext, an, seit wann sie ihre aktuelle Rolle innehat und welche zwei Rollen sie davor hatte. Auch die Vorbereitungen lesen diese Informationen. Der Infotext wird aber nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Informationen ergänzt, die die jeweiligen Dienste bereits gelesen haben: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google contacts und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Die WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung geladen. Pro Dienst sind bis zu 50 Abfragen pro Tag möglich, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Import von Facebook-Geburtstagen fügt beim Speichern das Profilbild einer Person ohne Foto hinzu ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos mit dem geteilten Eintrag einer Person angezeigt. Fotos aus Google contacts, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, einschließlich Alias-Adressen, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweiligen Quellen. Ändere sie in den **Einstellungen** unter Konto. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die die Rolle erkennen lassen, etwa eine Berufsbezeichnung. Dass jemand sagt, die Person sei deine Steuerberaterin oder Kundin, reicht nicht aus. Dazu braucht es auch etwas von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Es muss nicht erst deine Bestätigung abgewartet werden. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite oder **⋯** in der Zeile unter **Letzte Änderungen** kannst du es korrigieren. Die Machine lernt aus deinen Änderungen.

## Was die Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter Lernen werden allgemeine Fakten gesammelt. Mit **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- Mit **Bearbeiten** änderst du den Fakt direkt.
- Mit **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen** und **Fakten**.
- Mit **Entfernen** löschst du ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, werden Änderungen und neue Erkenntnisse deiner Machine aufgeführt: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der Zeile direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seine vorherige Stelle zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei einer Person, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden die Personen mit **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
