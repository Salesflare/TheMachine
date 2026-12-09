---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt stehst: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1844115a2493243c
---
Alle, mit denen du in Kontakt stehst, nach Nähe sortiert, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“, unterhalb der Liste. Mit **Als Person anzeigen** fügst du jemanden hinzu. Felder, Tags und Import funktionieren in allen drei Listen gleich, jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice oder der Eigenname eines Geschäfts) zählt für die Organisation, nicht als Person, auch nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt steht („Täglicher Austausch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird etwa als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Liegt er länger zurück, erscheint ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer, um anzurufen, oder auf eine E-Mail-Adresse, um zu schreiben. Mit **Kopieren** kannst du sie kopieren. Hier wird auch der **Geburtstag** angezeigt, inklusive Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein beruflicher oder privater Kontakt ist und zu deiner Familie oder deinem Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: weitere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (Versprechen in beide Richtungen, mit **Als erledigt markieren** und **Entfernen**) sowie ihren **Verlauf**.

Adressen und Chats werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa eine berufliche E-Mail-Adresse, die mit der privaten Adresse in CC steht. Dasselbe gilt, wenn jemand, mit dem du chattest, über den Link, den du dort geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn die Seite **Diese Seite konnte nicht geladen werden.** anzeigt, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen einige kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine schreibt sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt stehst, und prüft jede Zeile vorher. Normalerweise einmal täglich, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder einer zurückgenommenen Bitte.

Unklare Zeilen werden ausgelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten vom selben Tag werden mit Datum und Anzahl zusammengefasst und gemeinsam geöffnet.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Vorstellungen. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** gibst du die Zusammenfassung wieder an The Machine zurück.

Für Besprechungsvorbereitungen wird sie ebenfalls verwendet, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nicht.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, neueste Einträge zuerst: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Über die Filterchips oben kannst du jeweils eine Quelle anzeigen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Besprechungen stehen ganz oben unter **Demnächst**, die nächste zuerst. Mit **Alle anstehenden zeigen** siehst du die übrigen. Bei einer Besprechung wird jede Person einmal aufgeführt. Bei Besprechungen mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph des Teams erscheinen nur Inhalte, die deine Freigaberegeln erlauben. Über dem Verlauf kannst du auf einer Seite **Team** auswählen, um freigegebene Inhalte von Teammitgliedern zu sehen. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Inhalte.

### Über den Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn über den Verlauf, die Suche oder den Posteingang öffnest. Unten befindet sich das Eingabefeld. Eine Chat-Antwort geht an denselben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten. Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread. Unter der neuesten Nachricht findest du **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird im selben Thread verfasst, die Felder **An** und **Betreff** sind bereits ausgefüllt.

Ein langer E-Mail-Thread öffnet sich mit der neuesten Nachricht oben und zeigt die erste und letzte Nachricht. Klicke dazwischen auf **frühere Nachrichten**, um den Rest zu sehen.

Klicke auf das Foto oder den Namen in einem Chat, um die Person im Graph zu öffnen. Klicke auf die Zeile unter dem Namen oder unter dem Betreff einer E-Mail, um **Infos zur Unterhaltung** zu öffnen. Dort siehst du die zugehörigen Personen, Organisationen, Projekte und Aufgaben. Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zur Unterhaltung zurück. Auch der Name eines Absenders in einem E-Mail-Thread öffnet dessen Seite. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, um sie auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links stehen und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Tippe in das Feld am unteren Rand. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalttaste+Eingabetaste für eine neue Zeile. Auf einem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Feld tippst.

Auf einem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in einer Mail-App. Oben steht der Betreff, darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Über den Pfeil neben **An** kannst du Cc und Bcc anzeigen. Entferne Personen über das × neben ihrem Namen oder gib eine Adresse ein, um sie hinzuzufügen. Deine Signatur steht unter deinem Text. Die E-Mail, auf die du antwortest, wird darunter zitiert, wie in Mail-Apps üblich. Tippe auf **•••**, um sie anzuzeigen.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder in der Symbolleiste einer E-Mail. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Jede Datei wird über dem Feld mit einem × zum Entfernen angezeigt. WhatsApp erlaubt eine Datei pro Nachricht, und dein Text steht darunter. Bei einer E-Mail kannst du bis zu fünf Dateien anhängen.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die E-Mail an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread, und die ursprüngliche E-Mail samt Anhängen steht unter deinem Text. Entferne einen Anhang über das × daneben.

Tippe auf den Funkeln-Button (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Nichts wird gesendet, bevor du auf Senden tippst. Im Menü **⋮** oben rechts findest du **Öffnen in** der jeweiligen App (WhatsApp, Gmail und andere) sowie **Später senden**. Auch bei Nachrichten, auf die du nicht antworten kannst, findest du dort **Öffnen in**.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Er wird in der Aktivität wie jede gesendete Nachricht angezeigt. Kann die Nachricht nicht gesendet werden, wartet sie in einer Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Besprechungen, Benachrichtigungen und freigegebenen Nachrichten von Teammitgliedern gibt es diese Möglichkeit nicht.

## Beruflich und privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach dem Typ auf ihrer Seite sortiert. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die für dich Familie oder Freunde sind (etwa deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team erhält keine privaten Kontakte.

## Person hinzufügen

Über **Neue Person** oben in „Personen“ oder über **+** in der oberen Leiste auf einem Handy kannst du eine Person hinzufügen. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits jemanden Ähnlichen gibt, zeigt das Formular diese Person zuerst an. So kannst du stattdessen die vorhandene Seite öffnen. Mit **Hinzufügen** wird die neue Seite erstellt.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Ihre erste Nachricht wird mit ihr verknüpft.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite änderst du den Namen, Titel, die Organisation, den Ort, das LinkedIn-Profil, Telefonnummern und E-Mail-Adressen, die Beziehung zu dir sowie die Einstufung als beruflicher oder privater Kontakt. Im Feld **Notizen** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben bei Zusammenführungen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden und bei **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Ist der Name leer, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf und wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn es sich bei zwei Personen möglicherweise um dieselbe handelt, fragt ihre Seite, ob sie dieselbe Person sind. Oben in „Personen“ wird angezeigt, wie viele mögliche Duplikate es gibt. Mit **Prüfen** öffnest du sie unter **Gleiche Person?**. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. **Nicht dieselbe** hält sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die nur einer bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei zwei Domains nie aus, da jeder einen solchen Namen eingeben kann. Zwei Adressen mit unterschiedlichen Domains werden nur dann als mögliche Übereinstimmung vorgeschlagen, wenn etwas anderes sie verbindet, etwa dieselben Personen oder ein kleines Projekt. Bei nur einem Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ und [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden sie nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname bei einem aus einem Chat entstandenen Besprechungseintrag übereinstimmt oder die Adresse jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet keinen Link, um das herauszufinden.

Eine gemeinsam genutzte Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein beruflicher Kontakt außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als mögliche Übereinstimmung aufgeführt.

Mit **Alle zusammenführen** führst du alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach trennst du sie alle wieder.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** trennst du sie wieder.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯, wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie gespeichert hat: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch ausgetauscht wurden, sowie Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden zurückkommt, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Senden-Fenster darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn sie innerhalb einer Woche dreimal vorübergehend nicht zugestellt werden konnte. Der Hinweis wird entfernt, wenn die Person von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt werden kann.

## Berufsbezeichnung und Foto

Bei Personen mit einer Firmenadresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt nachgeschlagen, wie unter [Organisationsangaben](organization-data.md). Bei einer gehosteten Machine werden dafür nur ihr Name und die Domain des Unternehmens abgerufen. Für ein Foto erhält Gravatar einen Hash ihrer beruflichen Adresse, niemals die Adresse selbst. Deaktiviere die Funktion unter „Einstellungen“, im Bereich Sicherheit, mit **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor dem ersten Treffen](calendar.md#ready-for-your-meetings) deaktiviert.

Dieser Schalter deaktiviert außerdem das Lesen von Websites vor dem ersten Treffen und die Websuche (siehe [Bereit für deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn Informationen gefunden wurden, zeigt die Seite außerdem den Infotext der Person, den Beginn ihrer aktuellen Rolle und ihre beiden vorherigen Rollen an. Auch Besprechungsvorbereitungen verwenden diese Angaben. Den Infotext ziehen sie nur heran, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden mit bereits abgerufenen Informationen ergänzt: Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Berufsbezeichnungen aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kollegen in deiner Organisation und deinen Outlook-Kontakten sowie die Berufsbezeichnungen und Firmen deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Bilder werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats übertragen: jeweils bis zu 50 pro Tag, nur für Personen, die bereits in deinem Graph sind. Niemand erhält eine Benachrichtigung. Ein Import von Facebook-Geburtstagen fügt beim Speichern das Profilbild einer Person hinzu, wenn noch kein Foto vorhanden ist ([Routinen](routines.md)). Alle Bilder bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) eines Work Fleet wird eine kleine Kopie eines beruflichen Fotos zusammen mit dem freigegebenen Personeneintrag geteilt. Bilder aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Bilder, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliase, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Bei einem Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie in „Einstellungen“ unter „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Beziehung zu einer Person

Rollen, die deine Machine aus deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die die Rolle belegen, etwa einer Berufsbezeichnung. Wenn jemand sagt, dein Steuerberater oder Kunde zu sein, reicht das nicht aus. Dafür braucht es auch Informationen von deiner Seite, etwa eigene Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Ist etwas falsch, kannst du es mit **Bearbeiten** auf der Seite oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Informationen über eine Person findest du auf ihrer Seite unter **Bekannt über**. Unter „Lernen“ werden die allgemeinen Angaben gespeichert. Mit **Hinzufügen** kannst du weitere Informationen in deinen eigenen Worten festhalten. Jede Information hat ein Menü:

- Mit **Bearbeiten** änderst du sie direkt.
- Mit **Nicht über diese Person** machst du daraus wieder eine allgemeine Information unter **Lernen** und **Fakten**.
- Mit **Entfernen** löschst du sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Angaben, die deine Machine geändert oder gelernt hat: eine Rolle, der Arbeitsplatz, die Beziehung zwischen zwei Personen, eine Information oder eine Projektänderung. Bei jeder Zeile stehen Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Ist eine Angabe falsch, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seine vorherige Stelle zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint ein kleiner Punkt in der Personenliste. Oben in der Liste werden sie außerdem unter **Heute 4 Personen aktualisiert** aufgeführt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe zu dieser Person, Organisation oder diesem Projekt.
