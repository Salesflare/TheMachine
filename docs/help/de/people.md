---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie das Hinzufügen, Bearbeiten, Zusammenführen und Löschen von Personen.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/people/departures.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e73fb79d8a2d995
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unter der Liste: Über **Als Person anzeigen** kannst du jemanden hinzufügen. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Der Graph](graph.md).

Suche nach einem Namen oder beschreibe, wen du suchst, zum Beispiel *Anwälte in London*: siehe [Suche](graph.md#search).

Ein gemeinsamer Posteingang (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person. Das gilt auch, wenn du dorthin schreibst.

Jemand wird aufgeführt, sobald sein Name auftaucht. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und erscheint unter Personen, sobald der Name bekannt ist. Der Name eines Dienstes wie LinkedIn oder Slack wird nie als Personenname verwendet.

## Die Seite einer Person

Der Link oben führt zurück dorthin, wo du die Seite geöffnet hast: **Posteingang**, **Aufgaben** oder **Kalender**, oder über **Personen** zurück zur Personenliste. Auf Computer und Handy ist das gleich.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · zuletzt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Liegt der Kontakt länger zurück, erscheint ein Datum. Zeige darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine davon, um anzurufen oder eine Nachricht zu schreiben, oder wähle **Kopieren**. Bei mehr als drei Telefonnummern kannst du über **Alle anzeigen** die übrigen einblenden. Auch der **Geburtstag** wird hier angezeigt, zusammen mit seiner Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder von dir): siehe [Der Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu welcher Family oder Fleet sie gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du über **Zu The Machine einladen** einen Einladungsentwurf erstellen. Auf dem Handy steht die Einladen-Schaltfläche unter dem Status.
- **Dokumente**: Dateien und Links, die ihr euch geschickt habt, sowie Dokumente und Notizen, die der Person gehören oder sie betreffen, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Erledigt** und **Findet nicht statt**, sowie offene Aufgaben mit oder zu dieser Person. Bei einer zurückgestellten Aufgabe steht, wann sie wieder angezeigt wird) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse, die mit der persönlichen Adresse in CC steht. Das gilt auch, wenn jemand, mit dem du chattest, über den von dir gesendeten Link einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn eine Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen: was entschieden, gefragt, geplant oder versprochen wurde und wer dabei war. The Machine formuliert sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich Kontakt hast. Außerdem prüft The Machine jede Zeile vorher. Normalerweise geschieht das einmal am Tag. Ändert sich etwas an einer Angelegenheit mit dieser Person, etwa eine neue Frist oder eine zurückgezogene Anfrage, geschieht es innerhalb weniger Stunden.

Unklare Zeilen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile führt zu ihrer Quelle. Nachrichten vom selben Tag werden mit einem gemeinsamen Datum und ihrer Anzahl gruppiert und lassen sich zusammen öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung selbst formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Über **The Machine schreiben lassen** kannst du sie wieder von The Machine schreiben lassen.

Zur Vorbereitung auf Besprechungen werden nur die Zeilen von der Seite der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Über die Filter oben kannst du jeweils eine Quelle anzeigen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Besprechungen stehen oben unter **Demnächst**, die nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einer Besprechung siehst du, wer dabei war. Jede Person wird nur einmal aufgeführt. Gibt es Notizen oder ein Transkript, steht dort **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Team-Graph werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Über dem Verlauf kannst du auf einer Seite **Team** auswählen, um Inhalte zu sehen, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. Mit **Meine** siehst du nur deine eigenen Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Deine Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten.

Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet. Die neueste Nachricht ist geöffnet. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet. Die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein E-Mail-Thread zeigt den Betreff groß oben und jede Nachricht als Karte. Die neueste Nachricht steht oben auf dem Bildschirm. Ältere Nachrichten werden auf eine Zeile eingeklappt. Tippe auf eine Nachricht, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **Weitere Nachrichten**, um die übrigen zu sehen. Tippe unter dem Absender auf **An …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe im Chat- oder E-Mail-Kopfbereich auf den Namen, das Foto oder eine freie Stelle, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnen sie sich als eigener Bildschirm. Scrolle nach unten, um die späteren Abschnitte zu sehen.

In den Infos zur Unterhaltung siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben zur Unterhaltung (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Über „Zurück“ gelangst du zur Unterhaltung und zu den geöffneten Infos.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Gruppe oder des Kanals, zum Beispiel ein Slack-Kanal als #name. WhatsApp- und Telegram-Gruppen zeigen, falls verfügbar, ihr eigenes Foto. In den Infos zur Unterhaltung werden zuerst die Personen aufgeführt, von denen Nachrichten eingegangen sind, neueste zuerst. Danach folgen die übrigen vom Dienst aufgeführten Mitglieder, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder das Initial des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

In einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) schreibst du ins Feld, um etwas in der Unterhaltung zu posten, oder wählst bei einer Nachricht **Im Thread antworten**. Eine Antwort auf eine Thread-Antwort beginnt im selben Thread. Schließe die Thread-Antwort mit **×**, um zur Unterhaltung zurückzukehren. Nachdem du auf **Senden** geklickt hast, erscheint deine Nachricht unten oder im Thread.

Bei deinen WhatsApp-Nachrichten werden [Häkchen neben der Uhrzeit](whatsapp.md#what-it-reads) angezeigt, wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im nebeneinander angezeigten Posteingang stehen der E-Mail-Thread und die Antwort mittig im Unterhaltungsbereich. Wenn genug Platz für drei Spalten ist, bleiben die **Infos zur Unterhaltung** rechts sichtbar. Deshalb werden sie nicht im Menü **⋮** angezeigt. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, findest du **Infos zur Unterhaltung** weiterhin im Menü.

Wenn als Name nur der Teil der E-Mail-Adresse vor dem @ verfügbar ist, wird im Posteingang, im Kopfbereich der Unterhaltung und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chatnachricht, auf einen Namen im E-Mail-Kopfbereich oder in **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, wird es im Graph geöffnet. Gehe zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich über den Namen ein Menü mit der Adresse oder Telefonnummer, falls vorhanden. **Nachricht** öffnet eine bestehende Einzelunterhaltung über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. **Neue Aufgabe** erstellt eine Aufgabe mit dem Namen der Person. Drückst du bei ausgewähltem Namen die Eingabetaste oder die Leertaste, wird die erste Aktion ausgewählt. Mit Escape schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Kann sie nicht erreicht werden, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, darunter ihr Name und die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe unten ins Eingabefeld. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste, um eine neue Zeile einzufügen. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du gerade ältere Nachrichten liest und eine neue eingeht, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht als eigener Bildschirm geöffnet. Tippe auf den Zurück-Pfeil oben links oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Klicke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann im Textfeld. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff anzeigen. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text, hinter **•••**.

Alle Empfänger der E-Mail bleiben erhalten, egal wie viele es sind. Eine E-Mail kann an höchstens 500 Personen gehen. Bei mehr Empfängern weist The Machine dich beim Senden darauf hin, und die E-Mail wird nicht versendet.

Auf dem Computer wird die Antwort als Karte unter der letzten Nachricht geöffnet. Der Thread bleibt darüber sichtbar und daneben erscheint dein Foto. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort im ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um die Nachricht zu senden. Mit Escape schließt du die Karte. Dein Text wird als Entwurf gespeichert. Über das Papierkorb-Symbol kannst du ihn verwerfen. Danach kannst du einige Sekunden lang auf **Rückgängig** klicken.

Auf dem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, stehen der Betreff und die ersten Wörter der E-Mail, auf die du antwortest, über deinem Text. Tippe darauf, um die ganze E-Mail zu lesen. Über den Zurück-Pfeil kehrst du zum Thread zurück. Dein Text wird am Ende als Entwurf gespeichert. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, klicke auf die Büroklammer: im WhatsApp- oder Intercom-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat rückt sie beim Schreiben zur Seite. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt. Über × kannst du sie entfernen.

WhatsApp unterstützt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Bei einer E-Mail- oder Intercom-Antwort sind bis zu fünf Dateien möglich, außerdem muss sie Text enthalten.

Klicke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail versendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über × kannst du einen Anhang entfernen.

Klicke auf das Funkeln (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du ändern kannst. Er ersetzt deinen Text. Über **Rückgängig** stellst du den ursprünglichen Text wieder her. Gesendet wird erst, wenn du auf **Senden** klickst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In App öffnen** (WhatsApp, Gmail und ähnliche Apps) und **Später senden**. Wenn du auf eine Nachricht nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In App öffnen**.

Im Posteingang und in einem Unterhaltungsfenster sind **Infos zur Unterhaltung** mit einem i in einem Kreis gekennzeichnet. Außerhalb des Posteingangs findest du im Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung dort liegt. Damit wird dieselbe Nachricht im Posteingang geöffnet. Über die Zurück-Schaltfläche deines Browsers kehrst du zur Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du das Profil einer Person aus der Unterhaltung öffnest, kehrst du über „Zurück“ zur selben Unterhaltung und deiner Leseposition zurück.

Sobald du auf die Schaltfläche klickst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Vorgang [abzubrechen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht dort **Nicht gesendet**. Klicke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor sie mit der App selbst synchronisiert wird.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, wird die gesendete Antwort dieser Aufgabe zugeordnet. Eine Erinnerungsnachricht verschiebt die Aufgabe zurück zu **Wartet auf andere**. Muss deine Machine erst lesen, was die Antwort bewirkt hat, steht in der Aufgabe, dass die Antwort gesendet wurde und geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für später erhalten. Bei einer E-Mail werden auch die Personen, der Betreff und **Von** gespeichert, die du geändert hast. Konnte eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden, weist dich eine Meldung darauf hin, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wurde **Später senden** oder eine Weiterleitung gespeichert, konnte aber nicht zur Warteschlange hinzugefügt werden, wartet sie in einer Aufgabe darauf, dass du sie von dort sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Für Besprechungen, Benachrichtigungen und geteilte Nachrichten von Teammitgliedern ist die Option nicht verfügbar.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Andernfalls sind deine Family und Friends sowie Personen, die für dich zur Familie oder zu Freunden gehören (etwa deine Frau oder dein Vater), privat, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben auf der Personenliste oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation ein. Gibt es bereits eine ähnliche Person in deinem Graph, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Über **Hinzufügen** öffnest du die neue Seite.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Über **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn-Profil, Telefonnummern und E-Mail-Adressen sowie die Beziehung zu dir und die Auswahl zwischen Arbeit und Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Über **Speichern** werden die Änderungen übernommen. **Abbrechen** verwirft sie.

Auf einem Computer wird ein langer Name im Bearbeitungskopf mit Auslassungspunkten gekürzt. Zeige darauf oder prüfe das Feld **Name**, um den vollständigen Namen zu sehen.

Die Felder im Bearbeitungsmodus nutzen die gesamte Breite des Seiteninhalts. Unter **Bearbeiten** werden alle Telefonnummern auf der Seite angezeigt, jeweils mit ihrer Quelle. Wenn du eine entfernst, wird nur diese entfernt. Wenn du eine hinzufügst, bleiben die anderen unverändert.

Unter **Kontakt** wird, falls verfügbar, der öffentliche LinkedIn-Name angezeigt. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Details erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** zusammengeführt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Bei Details, für die du die Quelle anzeigen kannst, bleibt ein entfernter gefundener Wert ausgeblendet. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten verwendet.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Vor dem Speichern kannst du das Bild zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom über den Schieberegler, das Mausrad oder eine Pinch-Geste an, bis das ganze Bild zu sehen ist. Große Handyfotos werden für dich verkleinert und richtig ausgerichtet. Über **Speichern** wird das neue Bild sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt dich ihre Seite, ob es sich um dieselbe Person handelt. Oben auf der Personenliste steht, wie viele mögliche Doppeleinträge es gibt. Über **Prüfen** werden sie unter **Gleiche Person?** angezeigt. Über **Zusammenführen** werden sie mit allen Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Personenpaar angezeigt. Anschließend verschwindet es aus der Liste. Ist nichts mehr zu prüfen, wird die Liste ausgeblendet.

Eine Person mit einer Adresse, die einer bekannten Adresse nur ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht über zwei Domains hinweg nie aus, denn jeder kann denselben Namen eingeben. Zwei Adressen unter verschiedenen Domains werden nur dann als mögliche Übereinstimmung angezeigt, wenn noch etwas anderes sie verbindet, etwa dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein, etwa „Sam“ und „Sam Lee“, braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer Adresse, die nicht dir gehört, deinen Namen verwendet, wird nie als mögliche Übereinstimmung angezeigt. Füge stattdessen unter Einstellungen im Abschnitt [Deine Adressen](settings.md#your-addresses) deine anderen Adressen hinzu.

Stimmt bei unterschiedlichen Domains nur der Vorname überein, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Stimmt nur der Vorname mit einer Person aus einer über einen Chat gebuchten Besprechung überein oder gehört die Adresse jemandem, den du schon kanntest, während nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Stattdessen erscheinen sie als Frage.

Über **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denjenigen, die du mit **Nicht dieselbe** markiert hast. Über **Rückgängig** kannst du sie gleich danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine von ihnen und wähle dann **⋯** > **Gleiche Person wie…**. Wähle anschließend die andere Person aus. Auf der Seite der zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Über **Rückgängig** kannst du sie wieder trennen. Beide erhalten dann die Telefonnummern, Notizen und Details zurück, die du zuvor auf ihren Seiten eingetragen hattest.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles gelöscht, was deine Machine über sie weiß: der Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben mit Bezug zu dieser Person bleiben erhalten, aber ihr Name wird entfernt. Die Person wird auch nicht erneut hinzugefügt, weder durch einen Import noch durch eine Aufgabe für Facebook-Geburtstage mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden zurückkommt, wird die Adresse mit dem Vermerk **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst aufgeführt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Versandfenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn es innerhalb einer Woche drei vorübergehende Fehler gibt. Der Vermerk wird entfernt, sobald die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter einen Zustellbericht ausblendet, wird die Adresse weiterhin als unzustellbar behandelt. Der Bericht bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person über dasselbe Postfach an zwei Adressen geschrieben hast und eine davon unzustellbar ist, wird bei einer Nachfassnachricht die funktionierende Adresse und der zugehörige E-Mail-Thread verwendet.
Auch wenn Personen diese Adressen nicht verknüpft, [kann eine erneute E-Mail zeigen, welche Adresse du verwenden solltest](follow-ups.md).

## Organisation verlassen

Diese Funktion wird gerade getestet. Vielleicht ist sie bei dir noch nicht verfügbar. Wenn die automatische Antwort einer Person besagt, dass sie nicht mehr dort arbeitet, steht es auf ihrer Seite unter dem Namen: **Oak Ltd verlassen, letzter Arbeitstag 12. Dez.** Klicke darauf, um die Quelle zu sehen und die Antwort zu lesen oder **Nicht richtig** auszuwählen. Nennt die Antwort eine Person, an die du dich stattdessen wenden sollst, ist ihr Name daneben verlinkt.

Wenn du gerade eine E-Mail an diese Adresse senden möchtest, erscheint derselbe Hinweis: bei der Aufgabe, im Versandfenster über der E-Mail und in einer Antwort, wenn die Person seit dieser Nachricht dort aufgehört hat. Du kannst die E-Mail trotzdem senden. Ein neuer Entwurf geht an die neuere Adresse, sobald die Person von dort geschrieben hat. In einer bestehenden Unterhaltung bleibt die bisherige Adresse erhalten.

Ein Urlaub oder eine Abwesenheit zählt nicht und erstellt nie eine Aufgabe. Der Hinweis verschwindet, sobald die Person wieder von dieser Adresse schreibt.

## Jobtitel und Foto

Bei Personen mit einer geschäftlichen Adresse werden Jobtitel, Foto, LinkedIn-Profil und Ort nachgeschlagen, ähnlich wie [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur Name und Unternehmensdomain abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich Sicherheit über **Arbeitskontakte nachschlagen** ausschalten.

Mit dieser Einstellung werden außerdem das Auslesen der Website und die Websuche vor dem ersten Meeting deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche die Person findet, zeigt ihre Seite außerdem den Infotext, seit wann sie in ihrer aktuellen Rolle ist und ihre beiden vorherigen Rollen. Die Vorbereitung liest diese Angaben ebenfalls. Den Infotext verwendet sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden mit Informationen ergänzt, die sie bereits gelesen haben: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, wenn der Dienst selbst eins speichert. Zeige auf die Zeile unter dem Namen, um die Quelle zu sehen.

## Woher weißt du das?

Tippe auf ein Detail auf der Seite einer Person: den Namen, Titel, Ort, Geburtstag oder die Adresse. Bei einer Telefonnummer, E-Mail-Adresse oder einem Link tippst du auf die Bezeichnung davor. Auf dem Computer zeigt eine Linie darunter, dass du darauf klicken kannst. Eine Zeile zeigt, woher die Angabe stammt, wer sie sonst noch nennt und wie sie vorher lautete.

Unter **Alle Quellen** wird jeder Wert einmal mit der jeweiligen Quelle aufgeführt. Über **Lesen** öffnest du die Nachricht, aus der der Wert stammt. Widersprechen sich zwei Quellen und lässt sich der Widerspruch nicht auflösen, werden beide mit ihrer Quelle angezeigt. Tippe auf den richtigen Wert.

Über **Nicht richtig** wird ein Wert dauerhaft entfernt, auch wenn eine andere Quelle ihn erneut nennt. Ein neuer Wert kann weiterhin dazukommen, ein älterer Titel, eine Organisation oder ein Ort jedoch nicht. Tippe auf **Bearbeiten** und dann auf **Alle Quellen**, um solche Angaben zu sehen. Über **Rückgängig** oder indem du den Wert unter **Bearbeiten** selbst eingibst, kannst du ihn wiederherstellen. Das funktioniert auch auf der Seite einer Organisation.

Die Signatur unter den eigenen E-Mails einer Person ergänzt Titel, Telefonnummern, Website, LinkedIn-Profil und Adresse. The Machine liest bis zu 250 Signaturen pro Monat aus, beginnend mit den Personen, die du am besten kennst. Es zählt jeweils die neueste Signatur. Was du selbst eingetragen hast, hat immer Vorrang. Gemeinsame Angaben von Kolleginnen und Kollegen, etwa die Büroanschrift und die Hauptnummer, stehen auf der Seite ihrer Organisation.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden Jobtitel und Unternehmen deiner Kontakte ergänzt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos von Personen in WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Verbindung zu Telegram-Chats abgerufen: bis zu 50 Suchvorgänge pro Tag für jeden Dienst und nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird beim Speichern das Profilbild einer Person ohne Foto hinzugefügt ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit einem geteilten Personeneintrag gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, einschließlich Alias-Adressen, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ findest du deine Adressen und ihre jeweilige Quelle. Ändere sie unter **Einstellungen** im Bereich Konto. Um deine Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, erscheinen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die auf die Rolle hinweisen, etwa einer Berufsbezeichnung. Wenn jemand sagt, dass er dein Steuerberater oder Kunde ist, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, zum Beispiel eigene Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht, kannst du es über **Bearbeiten** auf der Seite der Person oder über **⋯** in der jeweiligen Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

Über die Suche und im Chat kannst du Personen auch anhand ihrer Rolle finden. Frag zum Beispiel: „Was wollte mein Steuerberater?“ Wenn noch niemand diese Rolle hat, fragt die Suche, wer gemeint ist. Deine Auswahl wird hier gespeichert. Siehe [Eine Frage stellen](keyboard.md#ask-a-question).

## Was deine Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** stehen allgemeine Fakten. Über **Hinzufügen** kannst du in eigenen Worten einen weiteren Fakt hinzufügen. Jeder Fakt hat ein Menü:

- Über **Bearbeiten** kannst du ihn direkt ändern.
- Über **Nicht über die Person** wird daraus wieder ein allgemeiner Fakt unter **Lernen**, **Fakten**.
- Über **Entfernen** wird er überall gelöscht.

Was du korrigierst, bleibt korrigiert. Unter jedem Fakt steht, woher er stammt. Klicke auf **Aus deinen Notizen**, um ihn zu ändern.

Diese Sortierung wird gerade getestet. Vielleicht ist sie bei dir noch nicht verfügbar. Gesundheit und Ernährung stehen an erster Stelle. Für Hinweise dazu, wie du die Person anschreibst, gibt es eine eigene kleine Gruppe: **Wenn du ihnen schreibst**. Wenn zwei Fakten nicht gleichzeitig stimmen können, steht der zweite unter dem ersten. Wähle **Den ersten behalten**, **Diesen verwenden** oder **Beides stimmt**.

Eine Bankkontonummer steht unter **Kontakt** als **Bank**. Angezeigt werden nur die letzten Ziffern. Über **Kopieren** kopierst du die vollständige Nummer. Eine falsche Nummer kannst du über **⋯** und **Entfernen** löschen.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der jeweiligen Zeile korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Über **Mehr anzeigen** findest du die übrigen.

Bei Personen, die deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie unter **Heute aktualisierte Personen: 4** aufgeführt. Siehe [Der Graph](graph.md).

## Aufgabe zu einer Person

Über **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen. Bei einem Projekt übergibt **Kümmere dich darum** das ganze Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
