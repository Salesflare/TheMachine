---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: eb342b5dd8aba342
---
Alle, mit denen du Kontakt hast, zuerst die engsten, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Mailings fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unter der Liste. Mit „Als Person anzeigen“ fügst du jemanden hinzu. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du dorthin schreibst.

Jemand wird aufgeführt, sobald sein Name auftaucht. Ein Chat, dessen Absender noch keinen Namen hat, bleibt im Posteingang und wird zu Personen hinzugefügt, sobald der Name erscheint. Der Name eines Dienstes wie LinkedIn oder Slack wird nie als Name der Person verwendet.

## Die Seite einer Person

Mit „‹ Posteingang“ kehrst du zu der Unterhaltung zurück, von der aus du die Seite geöffnet hast. Andernfalls führt „‹ Personen“ zur Personenliste. Derselbe Link erscheint auf dem Computer und dem Handy.

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr Kontakt habt („Täglicher Austausch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegendem Kontakt erscheint ein Datum. Bewege den Mauszeiger darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** steht hier, mit der Angabe, woher er stammt (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: was die Person für dich ist, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Network** (unter **Mit dir**): Wenn keine Machine gefunden wird, kannst du mit **Zu The Machine einladen** einen Entwurf für eine Einladung erstellen. Auf dem Handy steht die Einladen-Schaltfläche unter dem Status.
- **Dokumente**: Google Docs- und Word-Dateien, deren Inhaber die Person ist oder die sie zuletzt bearbeitet hat, neueste zuerst. Siehe [Dokumente](docs.md#on-people-and-projects).
- **Auch auf**: weitere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen die Person gehört, **Offen zwischen euch** (gegenseitige Versprechen mit **Als erledigt markieren** und **Entfernen**) sowie ihr **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, etwa eine geschäftliche E-Mail-Adresse, bei der die eigene Adresse der Person in CC steht. Dasselbe gilt, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, öffne **Hilfe** und dann **Fehler melden**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: Was entschieden, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich Kontakt hast. Jede Zeile wird vorher geprüft. Normalerweise geschieht das einmal am Tag, innerhalb weniger Stunden, wenn sich etwas mit der Person ändert, etwa eine neue Frist oder eine zurückgenommene Bitte.

Eine vage Aussage wird weggelassen. Wenn es nichts Konkretes zu sagen gibt, gibt es keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten von einem Tag teilen sich ein Datum mit ihrer Anzahl und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen Worten formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung zurück.

Vorbereitungen für Besprechungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person und Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen mit **In Intercom öffnen**, WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Bevorstehende Besprechungen stehen oben unter **Demnächst**, die nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einer Besprechung siehst du, wer dabei war, jede Person nur einmal. Besprechungen mit Notizen oder Transkript sind mit **Notizen** oder **Transkript** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph deines Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen erlauben. Über **Team** oberhalb des Verlaufs kannst du auf einer Seite Inhalte sehen, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, unabhängig davon, ob du ihn im Verlauf, in der Suche, im Posteingang oder über eine Aufgabe öffnest. Unten kannst du deine Nachricht eingeben. Eine Chat-Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread, die neueste Nachricht zuerst. Darunter findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet, **An** und **Betreff** sind bereits ausgefüllt.

Oben im E-Mail-Thread steht der Betreff groß. Jede Nachricht erscheint als Karte, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter dem Absender auf **an …**, um Absender, An, Cc und Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe in der Kopfzeile eines Chats oder einer E-Mail auf den Namen, das Foto oder einen freien Bereich, um **Infos zur Unterhaltung** zu öffnen. Du findest sie auch unter **Weitere Optionen** (⋮). Auf Touchscreens wird nur das Steuerelement, das du antippst, kurz hervorgehoben.

Im Posteingang auf einem breiten Bildschirm werden die Infos zur Unterhaltung neben der Unterhaltung geöffnet. Auf dem Handy öffnet sich dafür ein eigener Bildschirm. Scrolle nach unten, um die weiteren Abschnitte zu sehen.

Unter „Infos zur Unterhaltung“ siehst du, mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter stehen die Aufgaben der Unterhaltung (**Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien, Links, Personen und Organisationen mit ihren Domains.

Einträge mit einem Graph-Profil öffnen die jeweilige Seite. Mit „Zurück“ kehrst du zur Unterhaltung und zu allen geöffneten Infos zurück.

Bei einer Gruppe, einem Kanal oder einer E-Mail an mehrere Personen steht oben der Name der Gruppe oder des Kanals, bei einem Slack-Kanal zum Beispiel #name. WhatsApp- und Telegram-Gruppen zeigen, falls vorhanden, ihr eigenes Foto. Unter „Infos zur Unterhaltung“ stehen zuerst die Personen, von denen Nachrichten vorliegen, neueste zuerst, danach die übrigen vom Dienst aufgeführten Mitglieder, alphabetisch nach Namen. Bei jeder Nachricht siehst du das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Wenn du nicht antworten kannst, steht unten der Grund.

Tippe in einem [Slack-Kanal oder einer Gruppen-DM](slack.md#what-it-can-send) in das Eingabefeld, um etwas in der Unterhaltung zu posten, oder wähle bei einer Nachricht **Im Thread antworten**. Mit **×** schließt du die Thread-Antwort und kehrst zum Kanal zurück. Nach dem Tippen auf **Senden** erscheint deine Nachricht unten.

Bei deinen WhatsApp-Nachrichten werden [neben der Uhrzeit Häkchen angezeigt](whatsapp.md#what-it-reads), wenn ihr Status bekannt ist. Andere Apps zeigen diese Häkchen nicht.

Im geteilten Posteingang sind der E-Mail-Thread und die Antwort in der Mitte des Unterhaltungsbereichs angeordnet. Wenn genug Platz für drei Spalten ist, bleiben **Infos zur Unterhaltung** rechts sichtbar. Deshalb findest du sie nicht im Menü **⋮**. Bei einer Unterhaltung, die in einem eigenen Fenster geöffnet ist, gibt es **Infos zur Unterhaltung** weiterhin im Menü.

Wenn der Name nur aus dem Teil einer E-Mail-Adresse vor dem @ stammt, werden im Posteingang, in der Kopfzeile der Unterhaltung und unter **Infos zur Unterhaltung** die vollständige Adresse angezeigt. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Klicke auf den Namen oder das Bild eines Absenders über einer Chat-Nachricht, auf einen Namen in einer E-Mail-Kopfzeile oder unter **Infos zur Unterhaltung** oder auf eine @Erwähnung, die The Machine erkennt. Gibt es ein Profil, öffnet es sich im Graph. Geh zurück, um an der Stelle weiterzulesen, an der du aufgehört hast.

Gibt es kein Profil, öffnet sich über den Namen ein Menü mit der Adresse oder Telefonnummer, falls vorhanden. **Nachricht** öffnet eine bestehende Unterhaltung zwischen euch beiden über dasselbe Konto, auch wenn sie nicht in der aktuellen Posteingangsliste steht. Mit **Neue Aufgabe** erstellst du eine Aufgabe mit dem Namen der Person. Wenn du bei ausgewähltem Namen die Eingabetaste oder die Leertaste drückst, wird die erste Aktion ausgewählt. Mit Escape schließt du das Menü.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Falls sie nicht erreichbar ist, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, der Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Gib deine Nachricht unten in das Feld ein. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um sie zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy wird eine Nachricht als eigener Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Taste deines Handys, um zur Liste zurückzukehren, an der du sie geöffnet hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Über das Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehr als eine Adresse hast. Über den Pfeil neben **An** blendest du Bcc und den Betreff ein. Tippe auf einen Namen, um die zugehörige Adresse anzuzeigen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail findest du unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar, dein Foto steht daneben. Die Namen erscheinen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort über dem ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Esc schließt die Karte und speichert deinen Text als Entwurf. Über das Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kehrst du über den Zurück-Pfeil zum Thread zurück. Dein Text bleibt dabei am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer. Im WhatsApp- oder Intercom-Eingabefeld befindet sie sich im Feld, bei einer E-Mail-Antwort oben. Auf dem Handy kannst du über die Kamera daneben ein Foto aufnehmen. In einem Chat verschwindet sie beim Schreiben vorübergehend. Dateien lassen sich über WhatsApp, Intercom und E-Mail senden. Andere Chats können nur Text senden. Jede Datei wird über dem Eingabefeld angezeigt und lässt sich über × entfernen.

WhatsApp erlaubt eine Datei pro Nachricht. Dein Text steht darunter. Eine E-Mail oder Intercom-Antwort kann bis zu fünf Dateien enthalten und muss Text enthalten.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über × entfernst du einen Anhang.

Drücke auf den Funkelstern (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du ändern kannst. Nichts wird gesendet, bis du auf „Senden“ drückst. Im Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und andere) sowie **Später senden**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** öffnen.

Im Posteingang und in einem Unterhaltungsfenster sind **Infos zur Unterhaltung** mit einem eingekreisten i gekennzeichnet. Außerhalb des Posteingangs findest du im Menü **⋮** außerdem **Im Posteingang öffnen**, wenn die Unterhaltung in deinem Posteingang liegt. Damit wird dieselbe Nachricht dort geöffnet. Über die Zurück-Schaltfläche deines Browsers kehrst du zu der Seite zurück, von der aus du die Unterhaltung geöffnet hast.

Wenn du über diese Unterhaltung das Profil einer Person öffnest, kehrst du mit „Zurück“ zur selben Unterhaltung zurück und bleibst an deiner Leseposition.

Sobald du auf die Schaltfläche drückst, steht dort **Wird gesendet…**. Die Unterhaltung bleibt geöffnet und deine Nachricht erscheint unten. Wähle neben **Wartet auf Senden** die Option **Abbrechen**, um den Versand zu [stoppen](inbox.md#open-and-reply). Bei einem fehlgeschlagenen Versand steht **Nicht gesendet**. Drücke auf **Erneut versuchen**, um es noch einmal zu versuchen. Eine gesendete Antwort bleibt in der Unterhaltung, auch bevor die App selbst sie synchronisiert hat.

Wenn du die Unterhaltung über eine [Aufgabe](cards.md) öffnest, zählt die gesendete Antwort für diese Aufgabe. Eine Erinnerungsnachricht setzt den Status wieder auf **Wartet auf andere**. Wenn deine Machine prüfen muss, was die Antwort bewirkt hat, zeigt die Aufgabe, dass die Antwort gesendet wurde und geprüft wird, was noch offen ist.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Konnte eine Antwort nach dem Wechsel zu einer anderen Unterhaltung nicht gespeichert werden, weist dich ein Hinweis darauf hin, dass sie nicht gesendet wurde. Öffne die ursprüngliche Unterhaltung, um deinen Entwurf wiederzufinden.

Eine gesendete Antwort erscheint in der Aktivität wie jede andere Nachricht, die du sendest. Wenn **Später senden** oder eine Weiterleitung gespeichert, aber nicht in die Warteschlange aufgenommen werden konnte, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur dort angezeigt, wo The Machine die Antwort senden kann. Bei Besprechungen, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es die Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgelistet, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, für die du Familie oder Freund bist, etwa eine Ehefrau oder ein Vater, als Privat eingestuft, unabhängig davon, über welche Adresse sie schreiben. Dein Team erhält nie private Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du jemanden hinzufügen. Gib einen Namen und, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Gibt es bereits jemanden mit ähnlichen Angaben in deinem Graph, zeigt das Formular diese Person zuerst an, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** öffnest du die neue Seite.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Namen, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir und die Einstufung als Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. Mit **Abbrechen** verwirfst du sie.

Am Computer wird ein langer Name in der Kopfzeile beim Bearbeiten mit Auslassungspunkten gekürzt, wenn er nicht hineinpasst. Bewege den Mauszeiger darauf oder sieh im Feld **Name** nach, um den vollständigen Namen anzuzeigen.

Die Bearbeitungsfelder nutzen die gesamte Breite des Seiteninhalts. Neben den Telefon- und E-Mail-Zeilen ist Platz für eine Schaltfläche zum Entfernen.

Unter **Kontakt** zeigt der LinkedIn-Link den öffentlichen Handle der Person, falls vorhanden. Andernfalls steht dort **LinkedIn-Profil**. Beide öffnen das gespeicherte Profil.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden und wenn du Personen **Zusammenführen** oder **Rückgängig** machst. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten verwendet.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Bevor das Foto gespeichert wird, kannst du es zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste den Zoom an, bis das ganze Bild hineinpasst. Große Handyfotos werden verkleinert und automatisch richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Personen“ steht, wie viele mögliche Doppelungen es gibt. Mit **Prüfen** kannst du sie unter **Gleiche Person?** ansehen. **Zusammenführen** führt sie mit allen Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** hältst du sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann wird es aus der Liste entfernt. Die Liste verschwindet, wenn es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein gleicher Name allein reicht bei verschiedenen Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn es eine weitere Verbindung gibt, etwa gemeinsame Personen oder ein kleines Projekt. Bei einem übereinstimmenden Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen unter Einstellungen, [Deine Adressen](settings.md#your-addresses), deine anderen Adressen hinzu.

Wenn bei verschiedenen Domains nur der Vorname übereinstimmt, etwa bei „Sam“ und „Sam Lee“, wird die Person nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einer Besprechung übereinstimmt, die über einen Chat erstellt wurde, oder wenn die Adresse jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt außerhalb deiner Firma und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage aufgeführt.

Mit **Alle zusammenführen** führst du alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** trennst du sie direkt danach alle wieder.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** trennst du die Personen wieder.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen, die ihren Namen oder ihre Adresse enthält. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es ihre einzige Adresse, warnt dich das Versandfenster. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Status wird aufgehoben, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

Auch wenn ein Filter eine Zustellmeldung ausblendet, wird die Unzustellbarkeit erfasst. Die Meldung bleibt aus dem Posteingang heraus und erstellt weder eine Aufgabe noch eine Benachrichtigung.

Wenn du derselben Person über dasselbe Postfach an zwei Adressen geschrieben hast und eine davon unzustellbar ist, verwendet eine Nachfassnachricht die funktionierende Adresse und den zugehörigen E-Mail-Thread.
Auch wenn „Personen“ diese Adressen nicht miteinander verknüpft, [kann bei einer erneuten Sendung angezeigt werden, welche Adresse du verwenden sollst](follow-ups.md).

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt ähnlich wie [Organisationsangaben](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur ihr Name und die Firmendomain verwendet. Für ein Foto erhält Gravatar einen Hash ihrer geschäftlichen Adresse, nie die Adresse selbst. Du kannst das unter **Einstellungen** im Bereich „Sicherheit“ ausschalten: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Treffen](calendar.md#ready-for-your-meetings) ausgeschaltet.

Mit dieser Einstellung wird auch das Auslesen von Websites vor einem ersten Treffen sowie die Websuche ausgeschaltet (siehe [Bereit für deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn die Informationen gefunden werden, zeigt die Seite der Person auch ihren Infotext, seit wann sie ihre aktuelle Position innehat und ihre beiden vorherigen Positionen. Auch Vorbereitungen verwenden diese Informationen. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden durch Angaben ergänzt, die andere bereits gelesen haben: ein Titel, eine Telefonnummer und eine Zeitzone aus Slack, eine Biografie und ein Ort aus X, eine Überschrift und ein Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines speichert. Bewege den Mauszeiger über die Zeile unter dem Namen, um zu sehen, woher sie stammt.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie Berufsbezeichnungen und Firmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos von Personen werden über deine WhatsApp-Synchronisierung und deine Telegram-Chat-Verbindung abgerufen: jeweils bis zu 50 Abfragen pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Ein Import von Facebook-Geburtstagen fügt beim Speichern das Profilbild einer Person hinzu, die noch kein Foto hat ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem geteilten Eintrag einer Person gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer dir und nie einer Person in deinem Graph. Wenn du nach dir selbst suchst oder jemanden mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Bei einem Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ werden deine Adressen und ihre jeweilige Quelle aufgeführt. Du kannst sie unter **Einstellungen** im Bereich „Konto“ ändern. Um deine eigenen Kontaktdaten an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, an denen die Rolle zu erkennen ist, etwa einer Berufsbezeichnung. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht. Dafür braucht es auch Hinweise von deiner Seite, etwa deine eigenen Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite der Person oder **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Machine lernt aus deinen Änderungen.

## Was die Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Allgemeine Erkenntnisse bleiben unter „Lernen“. Mit **Hinzufügen** kannst du eine weitere Tatsache in deinen eigenen Worten speichern. Zu jedem Fakt gibt es ein Menü:

- Mit **Bearbeiten** änderst du den Fakt direkt.
- Mit **Nicht über diese Person** machst du daraus wieder eine allgemeine Erkenntnis unter **Lernen**, **Fakten**.
- Mit **Entfernen** löschst du ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Angaben, die deine Machine über sie geändert oder dazugelernt hat: eine Rolle, der Arbeitsort, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile enthält das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn etwas nicht stimmt, kannst du es über **⋯** in der Zeile direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste steht außerdem **Heute 4 Personen aktualisiert** mit ihren Namen. Siehe [The Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu. Bei einem Projekt übergibst du mit **Kümmere dich darum** das gesamte Projekt als Ziel, auf das deine Machine hinarbeitet (siehe [Ziele](dashboard.md)).
