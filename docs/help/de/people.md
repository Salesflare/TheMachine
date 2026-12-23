---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2780d2176bc1fe20
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundschreiben fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt zu der zugehörigen Organisation, nicht als Person, auch wenn du dorthin schreibst.

Jemand wird angezeigt, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und erscheint unter Personen, sobald der Name bekannt ist. Der Name eines Dienstes (LinkedIn, Slack) wird nie als Name der Person verwendet.

## Die Seite einer Person

Der Link oben führt zurück zu der Stelle, von der aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder **Personen** aus der Personenliste. Auf Computer und Handy ist es derselbe Link.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, bei länger zurückliegendem Kontakt als Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine davon, um anzurufen oder zu schreiben, oder **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, samt Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy steht die Einladungsschaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: weitere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, an denen sie beteiligt ist, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine berufliche E-Mail-Adresse, bei der die eigene Adresse in CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und Firma oder Nachname übereinstimmen.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was beschlossen, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine schreibt sie neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich in Kontakt bist. Außerdem prüft sie jede Zeile. Normalerweise passiert das einmal am Tag, bei Änderungen an einer Angelegenheit mit dieser Person, etwa einer neuen Frist oder einer zurückgezogenen Anfrage, innerhalb weniger Stunden.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zur Quelle zurück: Nachrichten von einem Tag teilen sich ein Datum mit der Anzahl der Nachrichten und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung selbst formulieren. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** überlässt du ihr die Zusammenfassung wieder.

Für Meeting-Vorbereitungen werden nur die Zeilen aus dem jeweiligen Aufgabenbereich (Arbeit oder Privat) verwendet. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das früheste zuerst. Mit **Alle anstehenden zeigen** siehst du alle weiteren. Bei einem Meeting werden alle Teilnehmenden angezeigt, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind nur für dich sichtbar: Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Wenn du auf einer Seite über dem Verlauf **Team** auswählst, werden auch von Teammitgliedern geteilte Einträge angezeigt. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich direkt als Chat, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe geöffnet hast. Das Eingabefeld steht unten. Eine Chat-Antwort geht im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten ein.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Die neueste Nachricht ist geöffnet. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Die Antwort wird im selben Thread gesendet, mit ausgefüllten Feldern **An** und **Betreff**.

Bei einem E-Mail-Thread steht der Betreff oben groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind zu einer Zeile eingeklappt. Tippe darauf, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe auf den Namen, das Foto oder den freien Bereich in der Kopfzeile eines Chats oder einer E-Mail, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnen sie sich als eigene Ansicht. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben der Unterhaltung (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu allen geöffneten Infos zurück.

Bei Gruppen, Kanälen und E-Mails an mehrere Personen steht oben der jeweilige Name (ein Slack-Kanal als #name). WhatsApp- und Telegram-Gruppen zeigen, sofern verfügbar, ihr eigenes Foto. In den Infos zur Unterhaltung stehen zuerst die Personen, von denen Nachrichten zu sehen sind, neueste zuerst. Danach folgen die übrigen vom Dienst aufgeführten Mitglieder, nach Namen sortiert. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, während die Zeile ausgewählt ist, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links stehen und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Nachdem du **Senden** gedrückt hast, erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten zeigen [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) den Status an, sofern er bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im geteilten Posteingang nebeneinander stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar. Du findest sie dann nicht im Menü **⋮**. Eine in einem eigenen Fenster geöffnete Unterhaltung hat **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil vor dem @ in einer E-Mail-Adresse als Name bekannt ist, zeigen der Posteingang, die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Foto über einer Chat-Nachricht, auf einen Namen in einer E-Mail-Kopfzeile oder in **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klicken auf den Namen ein Menü, in dem, falls verfügbar, die Adresse oder Telefonnummer steht. **Nachricht** öffnet eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** wird eine Aufgabe mit dem Namen der Person erstellt. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm aus, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke zum Senden die Eingabetaste oder die runde Sendeschaltfläche. Mit Umschalt+Eingabetaste fügst du eine neue Zeile ein. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht als eigene Ansicht geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dabei im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** blendest du Bcc und den Betreff ein. Tippe auf einen Namen, um seine Adresse zu sehen, oder auf ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im ganzen Fenster angezeigt wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorbsymbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** führt der Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle **Entwurf verwerfen** unter ⋮.

Um eine Datei zu senden, drücke auf die Büroklammer: im Eingabefeld von WhatsApp oder Intercom oder oben in einer E-Mail-Antwort. Auf dem Handy nimmt die Kamera daneben ein Foto auf. In einem Chat wird sie beim Tippen ausgeblendet. Dateien können über WhatsApp, Intercom und E-Mail gesendet werden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Feld angezeigt und lässt sich mit × entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter angezeigt. Eine E-Mail- oder Intercom-Antwort kann bis zu fünf Dateien enthalten und muss auch Text enthalten.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × entfernst du einen Anhang.

Drücke auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Es wird nichts gesendet, bis du auf Senden drückst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und ähnliche) sowie **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, gibt es dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** durch ein eingekreistes i gekennzeichnet. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn sich die Unterhaltung in deinem Posteingang befindet. Damit wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung und deiner Leseposition zurück.

Sobald du die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [abzubrechen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Sendeversuch steht **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung sichtbar, auch bevor die App selbst sie synchronisiert hat.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Eine Erinnerungsnachricht setzt sie zurück auf **Wartet auf andere**. Wenn deine Machine prüfen muss, was die Antwort bewirkt hat, zeigt die Aufgabe an, dass die Antwort gesendet wurde und geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, weist eine Meldung darauf hin, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint unter „Aktivität“ wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange gestellt werden konnte, bleibt sie in einer Aufgabe, damit du sie von dort aus senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Meetings, Benachrichtigungen und von Teammitgliedern geteilte Nachrichten haben diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** listen Personen nach dem Typ auf, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (etwa eine Ehefrau oder ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben auf der Seite „Personen“ oder **+** in der oberen Leiste auf dem Handy fügst du jemanden hinzu. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und eine Organisation ein. Gibt es bereits jemanden Ähnlichen in deinem Graph, wird diese Person zuerst im Formular angezeigt, damit du stattdessen ihre Seite öffnen kannst. **Hinzufügen** öffnet die neue Seite.

Eine hinzugefügte Person bleibt auch dann erhalten, wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen ändern, ebenso die Beziehung zu dir und die Einstellung „Arbeit“ oder „Privat“. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** verwirfst du sie.

Am Computer wird ein langer Name in der Kopfzeile der Bearbeitungsansicht mit Auslassungspunkten abgeschnitten, wenn er nicht ganz hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu lesen.

Die Bearbeitungsfelder nutzen die ganze Breite des Seiteninhalts. Neben den Telefon- und E-Mail-Zeilen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** wird der öffentliche LinkedIn-Name angezeigt, sofern verfügbar. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten eingetragen.

Um das Bild zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Bild auswählen oder **Bild entfernen**. Bevor das Bild gespeichert wird, kannst du es zuschneiden. Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Fotos vom Handy werden automatisch verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Bild überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben auf der Personenliste steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name allein reicht bei unterschiedlichen Domains nie aus, weil jede Person einen solchen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn noch etwas anderes sie verbindet, etwa gemeinsame Personen oder ein kleines Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer fremden Adresse deinen Namen verwendet, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ hinzu, [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden sie nur dann vorgeschlagen, wenn auch Telefonnummer oder LinkedIn-Profil übereinstimmen.

Wenn nur der Vorname bei einem Meeting aus einem Chat übereinstimmt oder die Adresse jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder ein Mailinglisten-Konto wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein beruflicher Kontakt außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden zur Prüfung angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder alle trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine davon und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯, wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse dieser Person steht dann an erster Stelle. Neue Entwürfe werden nicht an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendeformular. Du kannst die Nachricht trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person erneut von dieser Adresse schreibt oder eine E-Mail an diese Adresse zugestellt wird.

Auch wenn ein Filter eine Zustellbenachrichtigung ausblendet, wird die Adresse weiterhin als unzustellbar gewertet. Die Benachrichtigung erscheint nicht im Posteingang und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person von demselben Postfach aus an zwei Adressen geschrieben hast und eine davon unzustellbar ist, verwendet eine Nachfassnachricht die funktionierende Adresse und den zugehörigen E-Mail-Thread. Auch wenn Personen diese Adressen nicht verknüpft, [kann bei einem erneuten Sendeversuch angezeigt werden, welche Adresse du verwenden sollst](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer geschäftlichen Adresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, ähnlich wie [Organisationsdaten](organization-data.md). Bei einer gehosteten Machine werden dafür nur der Name und die Domain des Unternehmens verwendet. Für Fotos erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** ausschalten.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) ausgeschaltet.

Diese Einstellung schaltet außerdem das Auslesen der Website vor einem ersten Meeting und die Websuche aus (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche die Angaben findet, zeigt die Seite auch den Infotext, seit wann die Person ihre aktuelle Rolle hat und welche zwei Rollen sie davor hatte. Auch die Vorbereitungen verwenden diese Angaben. Der Infotext wird dabei nur genutzt, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden um Angaben ergänzt, die bereits in anderen Quellen vorhanden sind: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um zu sehen, woher die Angabe stammt.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deinem Unternehmen und von deinen Outlook-Kontakten sowie Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Bilder von Personen werden über die WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats abgerufen: pro Dienst bis zu 50 Abfragen am Tag und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Facebook-Geburtstagsimport ergänzt beim Speichern das Profilbild einer Person, die noch kein Foto hat ([Routinen](routines.md)). Die Bilder bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Personeneintrag gespeichert. Bilder aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie von dir geänderte oder entfernte Bilder werden nie geteilt.

## Über dich

Deine eigenen Adressen und Nummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deine Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Deine Beziehung zu einer Person

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**. Angezeigt werden nur die Wörter, die die Rolle erkennen lassen, etwa eine Berufsbezeichnung. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa eigene Nachrichten oder Meetings mit der Person. Deine Bestätigung ist nicht nötig. Stimmt etwas nicht, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ bleiben allgemeine Erkenntnisse erhalten. Mit **Hinzufügen** kannst du in deinen eigenen Worten eine weitere hinzufügen. Jede Tatsache hat ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über diese Person** wird sie wieder zu einer allgemeinen Tatsache unter **Lernen**, **Fakten**.
- **Entfernen** löscht sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz, eine Beziehung zwischen zwei Personen, eine Tatsache oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Angezeigt werden drei Zeilen. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie mit **Heute 4 Personen aktualisiert** aufgeführt. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu. Bei einem Projekt übergibt **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
