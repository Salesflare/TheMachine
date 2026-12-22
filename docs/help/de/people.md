---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: cca8b60acbaf0325
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation und nicht als Person, auch nachdem du dorthin geschrieben hast.

Jemand wird aufgeführt, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und erscheint unter Personen, sobald der Name bekannt ist. Der Eigenname eines Dienstes (LinkedIn, Slack) wird nie als Personenname verwendet.

## Die Seite einer Person

Der Link oben führt zurück dorthin, von wo aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder **Personen**, wenn du sie aus der Personenliste geöffnet hast. Auf dem Computer und dem Handy ist das gleich.

Oben stehen das Foto, der Name, die Berufsbezeichnung, die Organisation und der Ort der Person sowie eine Zeile dazu, wie ihr in Kontakt steht („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird zum Beispiel als „Gerade eben“, „Vor 3 Stunden“, „Gestern“ oder „Vor 3 Tagen“ angezeigt. Ältere Kontakte werden mit einem Datum angezeigt. Fahre mit der Maus darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Hier wird auch der **Geburtstag** angezeigt, mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: die Beziehung zu dir, ob es sich um einen geschäftlichen oder privaten Kontakt handelt und zu welcher Family oder Fleet die Person gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext entwerfen. Auf dem Handy steht die Einladungs-Schaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, die die Person besitzt oder zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: weitere Orte, an denen du mit der Person schreibst. **Slack** öffnet die Person in Slack oder deinen neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, an denen sie beteiligt ist, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit ihrer privaten Adresse in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den von dir gesendeten Link einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal am Tag, innerhalb weniger Stunden, wenn sich etwas mit der Person ändert, zum Beispiel eine neue Frist oder eine zurückgezogene Bitte.

Vage Aussagen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl angezeigt und lassen sich zusammen öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Für Meeting-Vorbereitungen werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Filterchips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Mit **Team** über dem Verlauf kannst du die geteilten Inhalte deiner Teammitglieder hinzufügen. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Antworten im Verlauf

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten findest du das Eingabefeld. Deine Chat-Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, mit der neuesten Nachricht. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Die Antwort wird im Thread verfasst, die Felder **An** und **Betreff** sind bereits ausgefüllt.

In einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe in der Kopfzeile eines Chats oder einer E-Mail auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest die Infos auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du drückst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnen sie sich in einem eigenen Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Nummer oder Adresse und den Kanal, außerdem **Profil** und **Neue Aufgabe**. Darunter findest du die Aufgaben der Unterhaltung (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil führen zur jeweiligen Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Gruppe (ein Slack-Kanal wird als #name angezeigt). WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung werden zuerst die Personen aufgeführt, die geschrieben haben, neueste zuerst, danach die übrigen Mitglieder, die der Dienst angibt, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder das Initial der absendenden Person angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Schreib in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Feld, um in der Unterhaltung zu schreiben, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Deine Nachricht erscheint nach dem Drücken von **Senden** unten.

Bei deinen WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind der E-Mail-Thread und die Antwort in der Mitte des Unterhaltungsbereichs. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts eingeblendet. Du findest sie dann nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet wurde, stehen die **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, werden im Posteingang, in der Kopfzeile der Unterhaltung und in den **Infos zur Unterhaltung** die ganze Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild über einer Chatnachricht, auf einen Namen in einer E-Mail-Kopfzeile oder in den **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Geh zurück, um dort weiterzulesen, wo du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klick auf den Namen ein Menü, in dem, falls bekannt, die Adresse oder Nummer steht. Mit **Nachricht** öffnest du eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Kann die Unterhaltung nicht erreicht werden, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben siehst du das Foto oder die Initialen der Person mit dem App-Symbol, ihren Namen und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neuesten Nachrichten stehen unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Unten kannst du eine Nachricht eingeben. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um sie zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht in einem eigenen Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail unter **•••** erscheinen unter deinem Text.

Auf dem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar, dein Foto daneben. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang kannst du zwischen Antworten, Allen antworten und Weiterleiten wechseln. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im ganzen Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorbsymbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, führt der Zurück-Pfeil zurück zum Thread. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle **Entwurf verwerfen** unter ⋮.

Um eine Datei zu senden, drücke die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Tippen ausgeblendet. Dateien werden über WhatsApp, Intercom und E-Mail gesendet. Andere Chats können nur Text senden. Über dem Eingabefeld wird jede Datei mit einem × zum Entfernen angezeigt.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Eine E-Mail oder Intercom-Antwort kann bis zu fünf Dateien enthalten und benötigt Text.

Drücke unter dem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an eine andere Person zu senden. Sie wird als neue E-Mail und nicht im Thread gesendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit dem × entfernst du einen Anhang.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du ändern kannst. Nichts wird gesendet, bevor du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App öffnen (WhatsApp, Gmail und andere) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, stehen dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster sind die **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs enthält das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang liegt. Dadurch wird dort dieselbe Nachricht geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung und zu deiner Leseposition zurück.

Sobald du auf die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [anzuhalten](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Sendevorgang steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App sie synchronisiert.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, wird die gesendete Antwort für diese Aufgabe gezählt. Eine Erinnerungsnachricht verschiebt sie zurück zu **Wartet auf andere**. Wenn deine Machine prüfen muss, was durch die Antwort passiert ist, steht in der Aufgabe, dass die Antwort gesendet wurde und der Rest überprüft wird.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, wird dein Text für das nächste Mal gespeichert. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint unter „Aktivität“ wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange gestellt werden konnte, wartet sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** zeigen Personen nach dem Typ auf ihrer Seite an. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Family und Friends sowie Personen, die dir familiär oder freundschaftlich verbunden sind (eine Ehefrau, ein Vater), als privat eingestuft, egal von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben auf der Seite „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Gibt es bereits eine ähnliche Person in deinem Graph, wird sie zuerst im Formular angezeigt, damit du stattdessen ihre Seite öffnen kannst. **Hinzufügen** öffnet die neue Seite.

Eine Person, die du hinzufügst, bleibt bestehen, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Berufsbezeichnung, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie die Einstellung „Arbeit“ oder „Privat“ ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verwirfst du sie.

Auf dem Computer endet ein langer Name in der Kopfzeile beim Bearbeiten mit Auslassungspunkten, wenn er nicht hineinpasst. Fahre mit der Maus darüber oder sieh im Feld **Name** nach, um ihn vollständig zu lesen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei Telefon- und E-Mail-Zeilen bleibt Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** wird beim LinkedIn-Link, falls verfügbar, der öffentliche Handle der Person angezeigt. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen werden, und auch nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist das Namensfeld leer, wird der Name aus den Nachrichten wieder angezeigt.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis an die gewünschte Stelle und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden für dich verkleinert und richtig herum angezeigt. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie übereinstimmen. Oben auf der Seite „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. **Zusammenführen** verbindet sie samt Nachrichten, Notizen, Rollen und Projekten. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name allein reicht bei zwei Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es eine weitere Verbindung gibt, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem gleichen Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dasselbe Unternehmen, dieselbe Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht dir gehört, deinen Namen verwendet, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil zum Zusammenführen vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting aus einem Chat übereinstimmt oder die Adresse zu jemandem gehört, den du schon kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie werden als Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** werden sie sofort wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine ihrer Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen entfernt, die deine Machine über sie kennt: ihr Eintrag, ihre Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch ausgetauscht wurden, sowie Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, weder durch einen Import noch durch eine Geburtstagsaufgabe von Facebook mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Sendefenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn innerhalb einer Woche drei vorübergehende Fehler auftreten. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die Adresse weiterhin als unzustellbar gezählt. Der Bericht bleibt aus dem Posteingang und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person aus demselben Postfach an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird für eine Nachfassnachricht die funktionierende Adresse und ihr E-Mail-Thread verwendet. Auch wenn „Personen“ diese Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse zu verwenden ist](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Ort nachgeschlagen, ähnlich wie [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dabei nur ihr Name und die Firmendomain verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** deaktivieren.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch die Website-Abfrage vor einem ersten Meeting deaktiviert, ebenso wie die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zur Person findet, werden auf ihrer Seite außerdem der „Über“-Text, die Dauer in ihrer aktuellen Position und ihre beiden vorherigen Positionen angezeigt. Auch in Vorbereitungen werden diese Informationen verwendet. Der „Über“-Text wird nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden durch Informationen ergänzt, die andere Dienste bereits ausgelesen haben: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Fahre mit der Maus über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten hinzu, dazu die Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung übernommen: jeweils bis zu 50 Abfragen pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Import von Facebook-Geburtstagen fügt das Profilbild von Personen ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines beruflichen Fotos mit dem geteilten Eintrag einer Person angezeigt. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu jemandem in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Deine Beziehung zu anderen

Rollen, die deine Machine aus deinen Nachrichten erkennt, werden auf der jeweiligen Seite unter **Für dich** angezeigt, aber nur mit den Wörtern, die die Rolle erkennen lassen, zum Beispiel einer Berufsbezeichnung. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht. Dafür braucht es auch Informationen von deiner Seite, zum Beispiel eigene Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Falsch? Mit **Bearbeiten** auf der Seite oder über **⋯** in der Zeile unter **Letzte Änderungen** kannst du es korrigieren. Die Machine lernt aus deinen Änderungen.

## Was die Machine über jemanden weiß

Informationen über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** bleiben allgemeine Informationen. Mit **Hinzufügen** kannst du eine weitere Information in deinen eigenen Worten speichern. Zu jeder Information gibt es ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über diese Person** wird sie wieder zu einer allgemeinen Information unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird sie überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, werden die Änderungen und neu erkannten Informationen deiner Machine aufgeführt: eine Rolle, der Arbeitsplatz einer Person, die Beziehung zwischen zwei Personen, eine Information oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt ändern: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie unter **Heute aktualisierte Personen: 4** aufgeführt. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen. Bei einem Projekt übergibt **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
