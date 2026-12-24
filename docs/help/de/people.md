---
title: Menschen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: ff089df6609de7a5
---
Alle, mit denen du Kontakt hast, zuerst die Personen, mit denen du am meisten zu tun hast. Die Liste basiert auf deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person. Das gilt auch, wenn du dorthin schreibst.

Jemand wird aufgeführt, sobald sein Name bekannt ist. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und erscheint unter Menschen, sobald der Name bekannt ist. Der Name eines Dienstes wie LinkedIn oder Slack wird nie als Name der Person verwendet.

## Die Seite einer Person

Der Link oben führt zurück zu der Stelle, von der aus du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder **Menschen**, wenn du die Seite aus der Menschenliste geöffnet hast. Das ist auf Computer und Handy gleich.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei älteren Kontakten steht dort ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder wähle **Kopieren**. Hier steht auch der **Geburtstag**, einschließlich der Quelle (Google-Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [Graph](graph.md#birthday).
- **Mit dir**: was die Person für dich ist, ob sie ein geschäftlicher oder privater Kontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Einladungstext erstellen. Auf dem Handy steht die Einladungsschaltfläche unter dem Status.
- **Dokumente**: Dateien und Links, die ihr euch geschickt habt, sowie Dokumente und Notizen, die der Person gehören oder sie betreffen, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Menschen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören. Zum Beispiel eine geschäftliche E-Mail-Adresse, bei der die eigene Adresse der Person in CC steht. Oder wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit allen Beteiligten. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich Kontakt hast, und prüft jede Zeile vorher. Normalerweise geschieht das einmal täglich. Wenn sich etwas Wichtiges mit der Person ändert, etwa eine neue Frist oder eine zurückgenommene Bitte, geschieht es innerhalb weniger Stunden.

Unklare Aussagen lässt The Machine weg. Wenn es nichts Konkretes zu sagen gibt, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten eines Tages werden mit einem gemeinsamen Datum und ihrer Anzahl gruppiert und lassen sich zusammen öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen Worten formulieren. Wenn es Neuigkeiten gibt, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Bei Meeting-Vorbereitungen werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting werden die Teilnehmenden angezeigt, jede Person einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe sind privat: Im Graph deines Teams werden nur Inhalte angezeigt, die laut deinen Freigabeeinstellungen geteilt werden dürfen. Wenn du auf einer Seite über dem Verlauf **Team** auswählst, siehst du zusätzlich, was Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine eigenen Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst. Du kannst ihn aus dem Verlauf, der Suche, dem Posteingang oder einer Aufgabe öffnen. Unten befindet sich das Eingabefeld. Eine Chatantwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Die neueste Nachricht ist geöffnet, darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread gesendet, und **An** und **Betreff** sind bereits ausgefüllt.

In einem E-Mail-Thread steht der Betreff groß oben, und jede Nachricht erscheint als Karte. Die neueste Nachricht steht oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **Weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **An …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe in der Kopfzeile eines Chats oder einer E-Mail auf den Namen, das Foto oder den freien Bereich, um **Infos zur Unterhaltung** zu öffnen. Du findest die Option auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, auf das du tippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm öffnen sich die Infos zur Unterhaltung neben der Unterhaltung. Auf dem Handy werden sie auf einem eigenen Bildschirm angezeigt. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die zugehörige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu den geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der jeweilige Name, zum Beispiel ein Slack-Kanal als #name. WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst aufführt, alphabetisch nach Namen. Neben jeder Nachricht siehst du das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung wird daneben geöffnet. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten eine Erklärung.

Schreibe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Schließe die Thread-Antwort mit **×**, um zum Kanal zurückzukehren. Deine Nachricht erscheint unten, nachdem du **Senden** gedrückt hast.

Bei deinen WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

In der nebeneinander angezeigten Ansicht des Posteingangs stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn nur der Teil einer E-Mail-Adresse vor dem @ als Name bekannt ist, zeigen der Posteingang, die Kopfzeile der Unterhaltung und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein im Graph bekannter Name wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, auf einen Namen in einer E-Mail-Kopfzeile oder in **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Mit „Zurück“ kannst du dort weiterlesen, wo du aufgehört hast.

Gibt es kein Profil, öffnet sich beim Klicken auf den Namen ein Menü mit der Adresse oder Telefonnummer, falls vorhanden. **Nachricht** öffnet eine bestehende Unterhaltung nur mit dieser Person über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. **Neue Aufgabe** erstellt eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Drücke Escape, um das Menü zu schließen.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm aus. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe unten in das Eingabefeld. Drücke die Eingabetaste oder die runde Schaltfläche zum Senden, um die Nachricht zu senden, oder Umschalt+Eingabetaste, um eine neue Zeile einzufügen. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dabei im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, und neben der Antwort steht dein Foto. Die Namen werden als einzelne Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu bearbeiten.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du außerdem **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Letzteres öffnet die Antwort im gesamten Fenster.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol kannst du ihn verwerfen. Das lässt sich einige Sekunden lang mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach Auswahl von **In eigenem Fenster öffnen** bleiben der Betreff und die ersten Wörter der E-Mail, auf die du antwortest, über deinem Text stehen. Tippe darauf, um die gesamte E-Mail zu lesen. Mit dem Zurück-Pfeil kehrst du zum Thread zurück. Dein Text bleibt dabei am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im Eingabefeld von WhatsApp oder Intercom oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie beim Schreiben ausgeblendet. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Mit × kannst du sie entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text erscheint darunter. Für eine E-Mail- oder Intercom-Antwort kannst du bis zu fünf Dateien anhängen, musst aber auch Text eingeben.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Mit × kannst du einen Anhang entfernen.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Gesendet wird erst, wenn du auf Senden drückst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Im Posteingang und in einem Unterhaltungsfenster ist **Infos zur Unterhaltung** mit einem eingekreisten i markiert. Außerhalb des Posteingangs bietet das Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung dort liegt. Dadurch wird dieselbe Nachricht dort geöffnet. Mit der Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, führt „Zurück“ zur selben Unterhaltung und behält deine Leseposition bei.

Sobald du auf die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet, und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang zu [stoppen](inbox.md#open-and-reply). Wenn das Senden fehlschlägt, steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App selbst sie synchronisiert hat.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Eine Erinnerungsnachricht setzt sie wieder auf **Wartet auf andere**. Wenn deine Machine auswerten muss, was die Antwort bewirkt hat, zeigt die Aufgabe an, dass die Antwort gesendet wurde und noch geprüft wird, was offen ist.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Wenn eine Antwort nach einem Wechsel der Unterhaltung nicht gespeichert werden konnte, erscheint ein Hinweis, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn eine Nachricht mit **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange aufgenommen werden konnte, wartet sie in einer Aufgabe, damit du sie von dort senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Bei Meetings, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** listen Personen nach ihrem Typ auf, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht private Kontakte nicht.

## Person hinzufügen

Mit **Neue Person** oben in „Menschen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und eine Organisation ein. Gibt es in deinem Graph bereits eine Person wie diese, wird sie zuerst im Formular angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, ihre Beziehung zu dir sowie die Einstellung „Arbeit“ oder „Privat“ ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** verwirft sie.

Am Computer wird ein langer Name in der Kopfzeile der Bearbeitungsansicht mit Auslassungspunkten abgekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darüber oder sieh im Feld **Name** nach, um den vollständigen Namen zu sehen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Bei den Telefon- und E-Mail-Zeilen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link den öffentlichen Nutzernamen an, falls bekannt. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Personendaten erneut nachgeschlagen werden, sowie nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf. Du kannst **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Vor dem Speichern kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Menschen“ steht, wie viele mögliche Dubletten es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn nichts mehr zu prüfen ist.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht über zwei Domains hinweg nie aus, da ihn jede Person eingeben kann. Zwei Adressen auf unterschiedlichen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es eine weitere Verbindung gibt, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, zum Beispiel dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen unter einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen unter Einstellungen unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder wenn die Adresse zu einer bereits bekannten Person gehört und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden zur Prüfung vorgeschlagen.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du als **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach alle wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und anschließend die andere Person. Auf der Seite einer zusammengeführten Person stehen unter **Zusammengeführt aus** die Gründe dafür. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie gespeichert hat: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen sie beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch nicht erneut hinzugefügt, etwa durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird neben der Adresse **Unzustellbar** mit dem Datum angezeigt. Eine andere Adresse dieser Person wird dann zuerst angezeigt. Neue Entwürfe werden nie an die unzustellbare Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich der Sende-Dialog darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gibt. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter eine Zustellbenachrichtigung ausblendet, wird die Unzustellbarkeit erfasst. Die Benachrichtigung bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person von demselben Postfach aus an zwei Adressen geschrieben hast und eine davon unzustellbar ist, verwendet eine Nachfassnachricht die funktionierende Adresse und den zugehörigen E-Mail-Thread. Auch wenn „Menschen“ diese Adressen nicht verknüpft, [kann beim erneuten Senden angezeigt werden, welche Adresse du verwenden sollst](follow-ups.md).

## Beruf und Foto

Bei Personen mit einer Firmenadresse werden Beruf, Foto, LinkedIn und Stadt wie [Organisationsdaten](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst das in **Einstellungen** unter „Sicherheit“ ausschalten: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Dieser Schalter deaktiviert auch das Auslesen von Websites vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zu einer Person findet, zeigt ihre Seite auch den Infotext, seit wann sie ihre aktuelle Rolle innehat und welche zwei Rollen sie davor hatte. Auch Meeting-Vorbereitungen verwenden diese Informationen. Den Infotext verwenden sie nur, wenn kein eigener Lebenslauf vorhanden ist.

Deine Verbindungen werden durch Informationen ergänzt, die andere bereits ausgelesen haben: ein Titel, eine Telefonnummer und eine Zeitzone aus Slack, ein Lebenslauf und ein Ort aus X, eine Überschrift und ein Foto aus LinkedIn, Berufstitel aus Google-Kontakten und Salesflare sowie das Bild eines Kontakts aus Salesflare, wenn es dort gespeichert ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden Berufstitel und Firmen deiner Kontakte hinzugefügt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung geladen: bis zu 50 Nachschlagevorgänge pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Facebook-Geburtstagsimport fügt das Profilbild einer Person ohne Foto hinzu, wenn du es speicherst ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

In einem [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google-Kontakten, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Alias-Adressen, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen und ihre jeweilige Quelle aufgeführt. Ändere sie in **Einstellungen** unter „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Worten, die die Rolle anzeigen, etwa einem Titel. Dass jemand sagt, er sei dein Buchhalter oder Kunde, reicht nicht aus. Dafür braucht es auch Belege von deiner Seite, zum Beispiel deine Nachrichten oder Meetings mit der Person. Deine Bestätigung wird nicht abgewartet. Wenn etwas nicht stimmt, kannst du es mit **Bearbeiten** auf der Seite der Person oder mit **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

Auch die Suche und der Chat finden Personen anhand ihrer Rolle. Frage zum Beispiel: „Was wollte mein Buchhalter haben?“ Wenn noch niemand diese Rolle hat, fragt die Suche, wer gemeint ist. Deine Auswahl wird hier gespeichert. Siehe [Eine Frage stellen](keyboard.md#ask-a-question).

## Was The Machine über jemanden weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du in eigenen Worten weitere Fakten ergänzen. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- Mit **Nicht über die Person** wird der Fakt wieder zu einer allgemeinen Erkenntnis unter **Lernen** und **Fakten**.
- **Entfernen** löscht den Fakt überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. **Mehr anzeigen** zeigt den Rest.

Bei Personen, deren Informationen deine Machine heute aktualisiert hat, erscheint in der Menschenliste ein kleiner Punkt. Oben in der Liste werden sie unter **Heute aktualisierte Personen: 4** aufgeführt. Siehe [Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen. Bei einem Projekt übergibt **Kümmere dich darum** das gesamte Projekt als Ziel an deine Machine, auf das sie hinarbeitet (siehe [Ziele](dashboard.md)).
