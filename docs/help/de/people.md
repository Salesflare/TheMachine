---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie wie du Personen hinzufügst, bearbeitest, zusammenführst oder löschst.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 04e7f82c1b2878d1
---
Alle, mit denen du Kontakt hast, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Mailings fügen erst dann jemanden hinzu, wenn du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit **Als Person anzeigen** wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du ihm schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegendem Kontakt steht dort ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: was die Person für dich ist, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: andere Orte, an denen ihr miteinander sprecht. **Slack** öffnet das Profil in Slack oder den neuesten Slack-Thread mit der Person.
- **Personen** und **Projekte**, zu denen die Person gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) sowie den **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu einer Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse und die eigene Adresse in CC. Das passiert auch, wenn jemand, mit dem du chattest, über den von dir gesendeten Link einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wird die Meldung weiterhin angezeigt, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, erbeten, geplant oder versprochen wurde, mit allen Namen. The Machine aktualisiert die Zusammenfassung, wenn es Neuigkeiten gibt, nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal am Tag, bei Änderungen an einer Angelegenheit mit der Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder wenn eine Bitte zurückgezogen wird.

Unklare Zeilen werden weggelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile verlinkt auf ihre Quelle. Nachrichten vom selben Tag haben ein gemeinsames Datum mit ihrer Anzahl und lassen sich zusammen öffnen.

Mit **Bearbeiten** formulierst du die Zusammenfassung nach deinen Vorstellungen. Bei Neuigkeiten zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** überlässt du The Machine die Zusammenfassung wieder.

Meeting-Vorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem Bereich der jeweiligen Aufgabe (Arbeit oder Privat). Sie bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, neueste Einträge zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben wird jeweils eine Quelle angezeigt. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen ganz oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** werden die übrigen angezeigt. Bei einem Meeting siehst du, wer dabei war, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Über dem Verlauf auf einer Seite zeigt **Team** zusätzlich, was Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat selbst, egal ob du ihn über den Verlauf, die Suche, den Posteingang oder eine Aufgabe öffnest. Unten befindet sich das Eingabefeld. Eine Chat-Antwort geht in denselben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten.

Eine E-Mail, auf die du antworten kannst, öffnet sich als Thread, die neueste Nachricht zuerst. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread gesendet. **An** und **Betreff** sind bereits ausgefüllt.

Oben im E-Mail-Thread steht der Betreff groß. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und die letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Von, An, Cc und das Datum anzuzeigen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe wie in WhatsApp oben auf einen Chat oder eine E-Mail, um **Infos zur Unterhaltung** zu öffnen: mit wem du schreibst, die Telefonnummer oder Adresse und den Kanal sowie **Profil** und **Neue Aufgabe**. Darunter findest du die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), Fotos, Dateien und Links aus den Nachrichten, Personen und alle Organisationen, die der Graph für sie kennt, samt Domains.

Jeder Eintrag öffnet seine eigene Seite. Mit „Zurück“ kehrst du zu den Infos zur Unterhaltung zurück und danach zur Unterhaltung selbst. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, öffnet sich ebenfalls dessen Seite. Personen, die der Graph noch nicht kennt, werden ohne Link angezeigt.

Bei Gruppen, Kanälen oder E-Mails an mehrere Personen steht oben der jeweilige Name (ein Slack-Kanal als #name). WhatsApp- und Telegram-Gruppen zeigen, sofern vorhanden, ihr eigenes Foto. In den Infos zur Unterhaltung stehen zuerst die Personen, von denen Nachrichten eingegangen sind, neueste zuerst. Danach folgen die übrigen Mitglieder, die der Dienst auflistet, alphabetisch nach Namen. Bei jeder Nachricht wird das Foto oder das Initial des Absenders angezeigt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Eine Unterhaltung, auf die du von hier aus nicht antworten kannst, öffnet sich ebenfalls zum Lesen. Unten steht der Grund, zum Beispiel dein eigener Beitrag in einem Slack-Kanal, da Antworten von hier aus nur an eine Person gehen.

Wenn der einzige Name aus dem Teil einer E-Mail-Adresse vor dem @ stammt, zeigen der Posteingang, der Unterhaltungsheader und **Infos zur Unterhaltung** die vollständige Adresse. Ein Anzeigename aus der Quelle oder ein bekannter Name aus dem Graph wird weiterhin als Name angezeigt.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Wenn die Unterhaltung nicht erreicht werden kann, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur wird erst geöffnet, wenn du auf das Feld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, tippe auf **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder verwende die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der Stelle, an der du sie verlassen hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Tippe auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht bereits im Textfeld. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** werden Bcc und Betreff angezeigt. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das × daneben, um den Namen zu entfernen. Deine Signatur und die zitierte E-Mail stehen unter deinem Text hinter **•••**.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber und daneben wird dein Foto angezeigt. Die Namen stehen in einer Zeile. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Außerdem findest du dort **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Damit wird die Antwort über dem ganzen Fenster geöffnet.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol verwirfst du ihn. Einige Sekunden lang kannst du die Aktion mit **Rückgängig** zurücknehmen.

Auf dem Handy oder nachdem du **In eigenem Fenster öffnen** gewählt hast, kehrst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, tippe auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. In einem Chat wird sie ausgeblendet, während du schreibst. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Feld mit einem × zum Entfernen angezeigt. Über WhatsApp kannst du eine Datei pro Nachricht senden. Dein Text wird darunter eingefügt. Bei einer E-Mail sind bis zu fünf Dateien möglich.

Tippe unter dem E-Mail-Thread auf **Weiterleiten**, um die Nachricht an jemand anderen zu senden. Sie wird als neue E-Mail gesendet, nicht im Thread, und die E-Mail samt Anhängen steht unter deinem Text. Tippe zum Entfernen eines Anhangs auf das ×.

Tippe auf das Funkel-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Gesendet wird erst, wenn du auf Senden tippst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **Öffnen in** der jeweiligen App (WhatsApp, Gmail und ähnliche) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **Öffnen in**.

Nach dem Senden bleibt die Unterhaltung geöffnet. Deine Nachricht erscheint sofort unten rechts mit „Wird gesendet …“, bis sie abgeschickt ist. Wenn das nicht klappt, steht dort **Nicht gesendet**. Tippe auf **Erneut versuchen**, um die Nachricht noch einmal zu senden. Wenn du die Unterhaltung später öffnest, ist die Nachricht dort bereits zu sehen, bevor die App selbst synchronisiert wurde.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Wie jede gesendete Nachricht wird er in „Aktivität“ angezeigt. Wenn sich **Später senden** oder eine Weiterleitung nicht einrichten lässt, bleibt sie als Aufgabe erhalten, damit du sie von dort aus senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine eine Antwort senden kann. Meetings, Benachrichtigungen und geteilte Nachrichten von Teammitgliedern bieten diese Option nicht.

## Arbeit und Privat

Die Tabs **Arbeit** und **Privat** zeigen Personen nach ihrem Typ an, der auf ihrer Seite steht. Deine eigene Auswahl (**Bearbeiten**) hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die für dich zur Familie oder zu deinen Freunden gehören (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team erhält keine privaten Kontakte.

## Eine Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy fügst du eine Person hinzu. Gib einen Namen und, falls bekannt, eine E-Mail-Adresse und Organisation an. Wenn es im Graph bereits jemanden gibt, auf den das zutrifft, wird diese Person im Formular zuerst angezeigt. So kannst du stattdessen die vorhandene Person öffnen. Mit **Hinzufügen** wird die neue Seite erstellt.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Eine Person bearbeiten

Mit **Bearbeiten** oben auf der Seite änderst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, was die Person für dich ist und ob es ein Arbeits- oder Privatkontakt ist. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** verwirft sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen werden, und ebenso nach **Zusammenführen** und **Rückgängig**. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wieder angezeigt.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto der Person oder **Bild entfernen**. Vor dem Speichern kannst du den Bildausschnitt anpassen: Ziehe das Bild im Kreis, um es zu verschieben, und ändere den Zoom mit dem Regler, dem Mausrad oder einer Pinch-Geste, bis das ganze Bild hineinpasst. Große Handyfotos werden automatisch verkleinert und richtig herum ausgerichtet. Mit **Speichern** wird das neue Foto sofort überall angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, fragt ihre Seite danach. Oben in „Personen“ wird angezeigt, wie viele mögliche doppelte Einträge es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie mit all ihren Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Auswahl wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Wenn es nichts mehr zu prüfen gibt, wird die Liste ausgeblendet.

Jemand mit einer Adresse, die einer bekannten Adresse nur ähnelt, etwa acme-corp.example statt acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da jede Person denselben Namen eingeben kann. Zwei Adressen mit verschiedenen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn es eine weitere Verbindung gibt, etwa dieselben Personen oder ein kleines gemeinsames Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie zum Zusammenführen vorgeschlagen. Füge stattdessen deine anderen Adressen in den Einstellungen unter [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa bei „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname bei einem Meeting übereinstimmt, das aus einem Chat erstellt wurde, oder wenn die Adresse zu jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage angezeigt.

Mit **Alle zusammenführen** führst du alle Paare in der Liste auf einmal zusammen, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** kannst du sie direkt danach wieder trennen.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten. Wähle dann **⋯**, **Gleiche Person wie…** und anschließend die andere Person. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum die Personen zusammengeführt wurden. Mit **Rückgängig** kannst du sie wieder trennen.

## Eine Person endgültig löschen

Öffne auf der Seite der Person das Menü ⋯, wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie gespeichert hat: der Eintrag, Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über die Person.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person steht an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, weist dich das Sendeformular darauf hin. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder wenn sie innerhalb einer Woche dreimal vorübergehend nicht zugestellt werden konnte. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an diese Adresse zugestellt wird.

## Beruf und Foto

Bei Personen mit einer Firmenadresse werden Beruf, Foto, LinkedIn-Profil und Stadt wie bei [Organisationsdetails](organization-data.md) nachgeschlagen. Auf einer gehosteten Machine erhält die Suche nur den Namen und die Firmendomain. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Du kannst die Suche unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** deaktivieren.

Damit wird auch die [Websuche vor dem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch das Auslesen der Website vor dem ersten Meeting und die Websuche deaktiviert (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen über die Person findet, zeigt ihre Seite außerdem den Infotext, an dem die Person seit wann in ihrer aktuellen Rolle ist und ihre zwei vorherigen Rollen. Auch Vorbereitungen verwenden diese Informationen. Den Infotext nutzen sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden um Angaben ergänzt, die andere Dienste bereits gelesen haben: Titel, Telefonnummer und Zeitzone aus Slack, Biografie und Ort aus X, Überschrift und Foto aus LinkedIn, Beruf aus Google Kontakte und Salesflare sowie das Kontaktfoto aus Salesflare, sofern Salesflare selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt die Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem kommen Beruf und Firma deiner Kontakte hinzu ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos von Personen in WhatsApp und Telegram werden über die WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats geladen: jeweils bis zu 50 Abfragen pro Tag, nur für Personen, die bereits in deinem Graph sind. WhatsApp-Gruppen teilen sich dieses Tageslimit. Beim Import von Facebook-Geburtstagen wird beim Speichern das Profilbild von Personen ohne Foto hinzugefügt ([Routinen](routines.md)). Die Fotos bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie des Arbeitsfotos mit einem geteilten Personeneintrag gespeichert. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und sind nie eine andere Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und ihre jeweilige Quelle. Ändere sie in **Einstellungen** unter „Konto“. Um deinen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der jeweiligen Seite unter **Für dich**, zusammen mit den Wörtern, die auf die Rolle hinweisen, etwa einem Titel. Wenn jemand sagt, die Person sei deine Buchhalterin oder dein Kunde, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa deine eigenen Nachrichten oder Meetings mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite der Person oder **⋯** neben der Zeile unter **Letzte Änderungen** kannst du es korrigieren. Deine Machine lernt aus deinen Änderungen.

## Was über eine Person bekannt ist

Fakten über die Person stehen auf ihrer Seite unter **Über die Person bekannt**. Unter „Lernen“ stehen allgemeine Erkenntnisse. Mit **Hinzufügen** kannst du eine weitere in deinen eigenen Worten festhalten. Jede Tatsache hat ein Menü:

- Mit **Bearbeiten** kannst du sie direkt ändern.
- Mit **Nicht über die Person** wird daraus wieder eine allgemeine Tatsache unter **Lernen**, **Fakten**.
- Mit **Entfernen** wird sie überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Informationen, die deine Machine geändert oder neu erkannt hat: eine Rolle, der Arbeitsort, die Verbindung zwischen zwei Personen, eine Tatsache oder eine Projektänderung. Jede Zeile zeigt das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Angabe falsch ist, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über die Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Wenn deine Machine heute Informationen zu jemandem aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden die Personen unter **Heute aktualisierte Personen: 4** genannt. Siehe [Graph](graph.md).

## Eine Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts erstellst du eine Aufgabe dazu.
