---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie Infos dazu, wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4cfd598a41c54a87
---
Alle, mit denen du Kontakt hast, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der eigene Name eines Shops) zählt zu seiner Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Über **‹ Posteingang** kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt **‹ Personen** zur Personenliste. Derselbe Link erscheint am Computer und auf dem Handy.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr Kontakt habt („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine davon, um anzurufen oder zu schreiben, oder wähle **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, mit Angabe der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du über **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy findest du die Schaltfläche zum Einladen unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, die die Person besitzt oder zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. Über **Slack** wird die Person in Slack geöffnet oder der neueste Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa bei einer geschäftlichen E-Mail-Adresse mit der eigenen Adresse in CC. Oder wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, wähle unten auf der Seite **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was beschlossen, gefragt, geplant oder versprochen wurde, mit allen genannten Personen. The Machine schreibt sie neu, wenn es etwas Neues gibt, nur für Personen, mit denen du wirklich Kontakt hast, und prüft jede Zeile vorher. Normalerweise einmal täglich, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder wenn eine Bitte zurückgenommen wird.

Vage Aussagen werden ausgelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile verlinkt auf ihre Quelle. Nachrichten von einem Tag werden mit Datum und Anzahl zusammengefasst und gemeinsam geöffnet.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten formulieren. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Über **The Machine schreiben lassen** wird sie wieder von The Machine erstellt.

Meeting-Vorbereitungen verwenden diese Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle auswählen. Über **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting werden die Teilnehmenden angezeigt, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar: Im Graph deines Teams siehst du nur, was deine Freigabeeinstellungen erlauben. Über **Team** oberhalb des Verlaufs auf einer Seite werden freigegebene Inhalte von Teammitgliedern angezeigt. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe aufrufst. Unten kannst du deine Nachricht eingeben. Eine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht ganz oben. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im Thread gesendet, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Der Betreff eines E-Mail-Threads steht oben in großer Schrift. Jede Nachricht erscheint als Karte, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Von, An, Cc und das Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Kopfbereich eines Chats oder einer E-Mail auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest die Option auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Bedienelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy erscheinen sie auf einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Bereiche zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben (über **Erledigte anzeigen** siehst du abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Zurück bringt dich zur Unterhaltung und zu allen Infos, die du geöffnet hast.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name (ein Slack-Kanal wird als #name angezeigt). WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die anderen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Tippe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um in der Unterhaltung zu schreiben, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort über **×**, um zum Kanal zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten zeigen [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) den Status an, sofern er bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angeordneten Posteingang stehen der E-Mail-Thread und deine Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie dann nicht im Menü **⋮**. Eine Unterhaltung, die in einem eigenen Fenster geöffnet wurde, hat die **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, der Kopfbereich der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, einen Namen im E-Mail-Kopfbereich oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Wenn ein Profil vorhanden ist, wird es im Graph geöffnet. Kehre zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Wenn kein Profil vorhanden ist, öffnet sich beim Klick auf den Namen ein Menü. Darin stehen, falls verfügbar, die Adresse oder Telefonnummer. Über **Nachricht** öffnest du eine bestehende Einzelunterhaltung desselben Kontos, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Über **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Drücke die Eingabetaste oder die Leertaste auf dem Namen, um die erste Aktion auszuwählen. Mit Escape schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn die Unterhaltung nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Gib deine Nachricht unten in das Feld ein. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um sie zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du warst.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um seine Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter deinem Text hinter **•••**.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar und dein Foto wird daneben angezeigt. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**, wodurch die Antwort das ganze Fenster einnimmt.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorbsymbol verwirfst du ihn. Das kannst du einige Sekunden lang mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, bringt dich der Zurück-Pfeil zum Thread. Dein Text bleibt dabei als Entwurf am Ende erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, klicke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben zur Seite geschoben. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats können nur Text senden. Jede Datei erscheint über dem Eingabefeld und lässt sich über × entfernen. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text erscheint darunter. An eine E-Mail kannst du bis zu fünf Dateien anhängen.

Klicke unter einem E-Mail-Thread auf **Weiterleiten**, um ihn an jemand anderen zu senden. Er wird als neue E-Mail und nicht im Thread gesendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über × kannst du einen Anhang entfernen.

Klicke auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ klickst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** öffnen.

Im Posteingang und in einem Unterhaltungsfenster sind die **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** auch **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Dadurch wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du über Zurück zur selben Unterhaltung zurück und behältst deine Leseposition bei.

Nachdem du auf „Senden“ geklickt hast, bleibt die Unterhaltung geöffnet und deine Nachricht erscheint sofort unten rechts. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand zu [stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung sichtbar, wenn du sie später öffnest, auch bevor die App selbst sie synchronisiert hat.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. In der Aktivität erscheint er wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder das Weiterleiten nicht eingerichtet werden kann, wartet der Entwurf in einer Aufgabe, von der aus du ihn senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Für Meetings, Benachrichtigungen und freigegebene Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** listen Personen nach ihrem Typ auf, der auf ihrer Seite angezeigt wird. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (eine Ehefrau, ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht private Kontakte nie.

## Person hinzufügen

Über **Neue Person** oben in der Personenliste oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen sowie eine E-Mail-Adresse und Organisation ein, falls du diese Angaben hast. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt. So kannst du stattdessen ihr Profil öffnen. Über **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt gespeichert, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich sowie die Einstellung Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Über **Speichern** werden die Änderungen übernommen. **Abbrechen** verwirft sie.

Am Computer wird ein langer Name in der Kopfzeile der Bearbeitungsansicht mit Auslassungspunkten gekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu sehen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. In den Zeilen für Telefonnummern und E-Mail-Adressen bleibt Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** wird beim LinkedIn-Link der öffentliche Handle angezeigt, falls vorhanden. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden, sowie nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen löschst, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf: Wähle **Bild hochladen**, eines der gefundenen Fotos oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Foto hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Über **Speichern** wird das neue Foto überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in der Personenliste steht, wie viele mögliche Duplikate es gibt. Über **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Entscheidung wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Sobald nichts mehr zu prüfen ist, wird die Liste ausgeblendet.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da ihn jede Person verwenden kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es einen weiteren Bezug gibt, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr Übereinstimmungen: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht dir gehört, deinen Namen verwendet, wird nie zum Zusammenführen vorgeschlagen. Füge deine weiteren Adressen stattdessen unter „Einstellungen“ und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei verschiedenen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei übereinstimmender Telefonnummer oder übereinstimmendem LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting aus einem Chat übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse, etwa info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden zur Prüfung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Über **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine davon und wähle **⋯**, **Gleiche Person wie…** und dann die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Über **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben mit dieser Person bleiben bestehen, aber ihr Name wird daraus entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Diese Aktion kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird bei der Adresse **Unzustellbar** mit Datum angezeigt. Eine andere Adresse der Person wird an erster Stelle angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Versandfenster darauf hin. Du kannst die Nachricht trotzdem senden.

Eine Nachricht gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail dorthin gesendet werden kann.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie [Organisationsdetails](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur Name und Firmendomain abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Deaktiviere die Suche in den **Einstellungen** unter „Sicherheit“ mit **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert auch das Lesen von Websites vor einem ersten Meeting sowie die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen über die Person findet, werden auf ihrer Seite auch der Infotext, der Beginn ihrer aktuellen Tätigkeit und die beiden vorherigen Tätigkeiten angezeigt. Auch die Meeting-Vorbereitung verwendet diese Angaben. Der Infotext wird dabei nur verwendet, wenn kein eigener Lebenslauf vorhanden ist.

Deine Verbindungen werden durch bereits verfügbare Angaben ergänzt: ein Titel, eine Telefonnummer und eine Zeitzone aus Slack, eine Biografie und ein Ort aus X, eine Überschrift und ein Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden die Berufsbezeichnungen und Firmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: jeweils bis zu 50 Abfragen pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich das tägliche Limit. Ein Import von Facebook-Geburtstagen fügt beim Speichern das Profilbild einer Person hinzu, wenn noch kein Foto vorhanden ist ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem freigegebenen Personeneintrag geteilt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und sind nie eine Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie in den **Einstellungen** unter „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die auf die Rolle hinweisen, etwa einer Berufsbezeichnung. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Es braucht auch Hinweise von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Über **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Änderungen helfen der Machine, dazuzulernen.

## Was deine Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** stehen allgemeine Fakten. Über **Hinzufügen** kannst du einen weiteren Fakt in deinen eigenen Worten festhalten. Für jeden Fakt gibt es ein Menü:

- Über **Bearbeiten** kannst du ihn direkt ändern.
- Über **Nicht über diese Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen** und **Fakten**.
- Über **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jeder Zeile stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt bearbeiten: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Über **Mehr anzeigen** siehst du den Rest.

Bei einer Person, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden die Personen unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Über **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen.
