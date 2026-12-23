---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und Chronik sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: machine/graph/core.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e92da05bf24038f
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsamer Posteingang (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person. Das gilt auch, wenn du ihm schreibst.

Jemand wird aufgelistet, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und erscheint unter Personen, sobald der Name bekannt ist. Der Eigenname eines Dienstes (LinkedIn, Slack) wird nie als Name verwendet.

## Die Seite einer Person

Der Link oben führt zurück zu der Stelle, von der aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder **Personen** aus der Personenliste. Auf dem Computer und dem Handy ist es derselbe Link.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Ältere Kontakte werden mit Datum angezeigt. Zeige darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: die Beziehung zu dir, ob es ein geschäftlicher oder privater Kontakt ist und zu welcher Family oder Fleet die Person gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext entwerfen. Auf dem Handy steht die Einladen-Schaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, die der Person gehören oder die sie zuletzt bearbeitet hat, nach Aktualität sortiert. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen mit **Als erledigt markieren** und **Entfernen**) sowie ihre **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine berufliche E-Mail-Adresse mit der eigenen Adresse der Person in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn eine Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was beschlossen, gefragt, geplant oder versprochen wurde, mit allen Beteiligten. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal täglich, bei Änderungen an einer Angelegenheit innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Bitte zurückgenommen wird.

Vage Zeilen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten desselben Tages teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung nach deinen Vorstellungen formulieren. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine ab.

Meeting-Vorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem passenden Bereich der Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Chronik

Jede Personen- und Organisationsseite hat eine Chronik, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle auswählen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das früheste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting wird angezeigt, wer dabei war, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Chroniken gehören dir. Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Wenn du in einer Seite über der Chronik **Team** auswählst, werden auch die geteilten Inhalte deiner Teammitglieder angezeigt. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine eigenen Einträge.

### Aus der Chronik antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt aus der Chronik, der Suche, dem Posteingang oder einer Aufgabe als Chat geöffnet. Unten befindet sich das Eingabefeld. Deine Antwort wird an denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet, wobei die neueste Nachricht geöffnet ist. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Die Antwort wird im selben Thread gesendet, und die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein E-Mail-Thread zeigt den Betreff groß oben und jede Nachricht als Karte, die neueste oben auf dem Bildschirm. Ältere Nachrichten werden zu einer Zeile zusammengeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge werden als Karten angezeigt, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopf auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem großen Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy werden sie als eigene Seite geöffnet. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Die Infos zur Unterhaltung zeigen, mit wem du schreibst, die Nummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Gruppe, des Kanals oder der E-Mail (ein Slack-Kanal als #name). WhatsApp- und Telegram-Gruppen zeigen, sofern verfügbar, ihr eigenes Foto. In den Infos zur Unterhaltung werden zuerst die Personen aufgeführt, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder die Initialen des Absenders angezeigt.

Klicke im Posteingang auf eine Zeile, tippe darauf oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem großen Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht der Grund unten.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Deine Nachricht erscheint unten, nachdem du **Senden** gedrückt hast.

Bei deinen WhatsApp-Nachrichten werden [neben der Uhrzeit Häkchen angezeigt](whatsapp.md#what-it-reads), wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang sind der E-Mail-Thread und die Antwort in der Mitte des Unterhaltungsbereichs. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar und sind deshalb nicht im Menü **⋮** zu finden. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet wurde, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, werden im Posteingang, im Unterhaltungs-Kopf und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chat-Nachricht, auf einen Namen im E-Mail-Kopf oder in den **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klicken auf den Namen ein Menü, das, sofern verfügbar, die Adresse oder Nummer enthält. **Nachricht** öffnet eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. **Neue Aufgabe** erstellt eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm, neueste Nachrichten unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht als eigene Seite geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion des Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann im Textfeld. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Absender**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um seine Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter deinem Text hinter **•••**.

Am Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber und dein Foto wird daneben angezeigt. Die Namen erscheinen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort gibt es auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**, womit die Antwort im gesamten Fenster geöffnet wird.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Esc schließt du die Karte und speicherst deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** führt der Zurück-Pfeil zurück zum Thread. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats senden nur Text. Jede Datei wird über dem Eingabefeld angezeigt und lässt sich über × entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Eine E-Mail- oder Intercom-Antwort kann bis zu fünf Dateien enthalten und muss Text enthalten.

Drücke unter einem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail und nicht im Thread gesendet. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über × kannst du einen Anhang entfernen.

Drücke auf das Glitzersymbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Gesendet wird erst, wenn du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der jeweiligen App **öffnen** (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster sind die **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang ist. Damit wird dieselbe Nachricht dort geöffnet. Über die Zurück-Schaltfläche des Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung zurück und deine Leseposition bleibt erhalten.

Sobald du auf die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand zu [stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App sie synchronisiert hat.

Wenn du die Unterhaltung aus einer [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Eine Erinnerungsnachricht setzt den Status wieder auf **Wartet auf andere**. Wenn deine Machine lesen muss, was die Antwort bewirkt hat, zeigt die Aufgabe an, dass die Antwort gesendet wurde und geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden konnte, wird eine Meldung angezeigt, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort wird wie jede deiner Nachrichten unter „Aktivität“ angezeigt. Wenn **Später senden** oder eine Weiterleitung gespeichert wurde, aber nicht in die Warteschlange aufgenommen werden konnte, wartet sie in einer Aufgabe darauf, dass du sie von dort sendest.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Meetings, Benachrichtigungen und geteilte Nachrichten von Teammitgliedern haben diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich zur Familie oder zu Freunden gehören (eine Ehefrau, ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben auf der Personenseite oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Gibt es bereits jemanden in deinem Graph, der dazu passt, wird die Person zuerst im Formular angezeigt. So kannst du stattdessen die vorhandene Person öffnen. Über **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn noch keine Nachrichten vorliegen. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Standort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie die Einstufung als geschäftlicher oder privater Kontakt ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben bei Zusammenführungen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** verwirft sie.

Am Computer wird ein langer Name im Bearbeitungskopf mit Auslassungspunkten abgeschnitten, wenn er nicht hineinpasst. Zeige darauf oder sieh im Feld **Name** nach, um den vollständigen Namen zu sehen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Neben den Telefon- und E-Mail-Zeilen ist Platz für eine Entfernen-Schaltfläche.

Unter **Kontakt** zeigt der LinkedIn-Link, falls verfügbar, den öffentlichen Benutzernamen der Person. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details der Person erneut nachgeschlagen werden und wenn du **Zusammenführen** oder **Rückgängig** verwendest. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten verwendet.

Um das Foto zu ändern, klicke darauf. Du kannst **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Bevor du es speicherst, kannst du es zuschneiden: Ziehe es, um es im Kreis zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Fingerbewegung an, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise ein und dieselbe sind, wirst du auf ihrer Seite gefragt, ob es dieselbe Person ist. Oben auf der Personenliste wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** öffnen. **Zusammenführen** führt sie und alle ihre Nachrichten, Notizen, Rollen und Projekte zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz für das Paar angezeigt. Danach wird es aus der Liste entfernt. Die Liste verschwindet, wenn keine offenen Fragen mehr da sind.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei verschiedenen Domains nie aus, da jeder einen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn noch etwas anderes sie verbindet, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht deine ist, deinen eigenen Namen verwendet, wird nie vorgeschlagen. Füge deine anderen Adressen stattdessen unter „Einstellungen“, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden sie nur bei gleicher Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder wenn die Adresse zu jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als offene Frage angezeigt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du alle sofort wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Personen und wähle **⋯**, **Gleiche Person wie…** und dann die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯, wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird daraus entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Dieser Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit dem Datum als **Unzustellbar** angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere Adresse bekannt ist. Ist es die einzige Adresse, warnt dich das Versandfenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Status wird gelöscht, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die Adresse weiterhin als unzustellbar erfasst. Der Bericht bleibt aus dem Posteingang und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person vom selben Postfach aus an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird für eine Antwort die funktionierende Adresse und deren E-Mail-Thread verwendet. Auch wenn Personen diese Adressen nicht verknüpft, [kann eine erneute Nachricht anzeigen, welche Adresse du verwenden solltest](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt abgerufen, ähnlich wie [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur der Name und die Firmendomain abgerufen. Für Fotos erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Deaktiviere diese Funktion unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit diesem Schalter wird auch das Lesen der Website vor einem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Informationen gefunden wurden, zeigt die Seite der Person auch den Über-mich-Text, seit wann die Person ihre aktuelle Rolle innehat und ihre beiden vorherigen Rollen. Auch Vorbereitungen verwenden diese Informationen. Der Über-mich-Text wird nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch bereits gelesene Informationen ergänzt: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn Salesflare selbst eines gespeichert hat. Zeige auf die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie die Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen kommen über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung. Pro Dienst sind bis zu 50 Abfragen am Tag möglich, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich das tägliche Limit. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilbild einer Person hinzu, wenn sie noch keines hat ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines beruflichen Fotos mit einem geteilten Personeneintrag übertragen. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie übertragen.

## Über dich

Deine eigenen Adressen und Nummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen und ihre jeweilige Quelle aufgeführt. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Deine Beziehung zu einer Person

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite der Person unter **Für dich** angezeigt. Dabei werden nur die Wörter angezeigt, die die Rolle erkennen lassen, etwa eine Berufsbezeichnung. Wenn jemand sagt, er sei dein Steuerberater oder Kunde, reicht das nicht aus. Dafür braucht es auch Belege von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Es wird nicht auf deine Bestätigung gewartet. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite der Person oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Informationen über die Person stehen auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du eine weitere Information in deinen eigenen Worten ergänzen. Jede Information hat ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über sie** machst du daraus wieder eine allgemeine Information unter **Lernen**, **Fakten**.
- Mit **Entfernen** löschst du sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über der Chronik einer Person, Organisation oder eines Projekts, stehen Informationen, die deine Machine geändert oder neu erkannt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, eine Tatsache oder eine Projektänderung. Jede Zeile enthält das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über sie** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Wenn deine Machine heute Informationen zu jemandem aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste wird außerdem **Heute 4 Personen aktualisiert** angezeigt. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu. Bei einem Projekt übergibt **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
