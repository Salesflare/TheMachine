---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie alles zum Hinzufügen, Bearbeiten, Zusammenführen oder Löschen einer Person.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 9a7c78db11d04632
---
Alle, mit denen du in Kontakt bist, nach Nähe sortiert, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“ am Ende der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt zu seiner Organisation und nicht als Person, auch nachdem du ihm geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid ("Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt."). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegenden Kontakten steht das Datum dort. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf einen Eintrag, um anzurufen oder zu schreiben, oder auf **Kopieren**. Auch der **Geburtstag** steht hier, einschließlich seiner Quelle (Google contacts, Google Calendar, Facebook, deine Notizen oder du): siehe [Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, mit **In Fleet ansehen**.
- **Auch auf**: weitere Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Chat.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen, mit **Als erledigt markieren** und **Entfernen**) und ihr **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, etwa eine geschäftliche E-Mail-Adresse mit ihrer eigenen Adresse in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du ihm geschickt hast, einen Anruf bucht und Firmenname oder Nachname übereinstimmen.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin erscheint, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Ein paar kurze Zeilen oben auf der Seite einer Person: was besprochen, gefragt, geplant oder versprochen wurde, mit allen Namen. The Machine formuliert die Zusammenfassung neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise einmal am Tag, bei Änderungen an einer Angelegenheit mit dieser Person innerhalb weniger Stunden, etwa bei einer neuen Frist oder wenn eine Anfrage zurückgenommen wird.

Vage Aussagen werden ausgelassen. Gibt es nichts Konkretes zu sagen, wird keine Zusammenfassung angezeigt. Jede Zeile verweist auf ihre Quelle: Nachrichten vom selben Tag werden unter einem gemeinsamen Datum mit ihrer Anzahl zusammengefasst und gemeinsam geöffnet.

Mit **Bearbeiten** kannst du die Zusammenfassung nach deinen Vorstellungen formulieren. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten**. Mit **The Machine schreiben lassen** wird die Zusammenfassung wieder von The Machine erstellt.

Bei der Vorbereitung auf Meetings werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Seite einer Person oder Organisation hat einen Verlauf, mit dem Neuesten zuerst: E-Mails, Meetings und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **In Intercom öffnen**), Chats aus WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Mit den Chips oben kannst du jeweils eine Quelle anzeigen. **Mehr anzeigen** lädt ältere Einträge.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. Mit **Alle anstehenden zeigen** siehst du die übrigen. Bei einem Meeting werden die Teilnehmenden angezeigt, jede Person nur einmal. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um den Inhalt zu lesen.

Deine Verläufe gehören dir. Im Graph des Teams wird nur angezeigt, was deine Freigabeeinstellungen erlauben. Wenn du auf einer Seite über dem Verlauf **Team** auswählst, kommen von Teammitgliedern freigegebene Inhalte hinzu. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine Einträge.

### Aus dem Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, öffnet sich als Chat direkt aus dem Verlauf, der Suche, dem Posteingang oder einer Aufgabe. Das Eingabefeld steht unten. Deine Antwort wird im selben Chat auf LinkedIn, WhatsApp, Slack und ähnlichen Diensten gesendet.

Eine E-Mail, auf die du antworten kannst, öffnet sich im zugehörigen Thread, wobei die neueste Nachricht geöffnet ist. Darunter stehen **Antworten**, **Allen antworten** und **Weiterleiten**. Deine Antwort wird in diesem Thread verfasst, mit ausgefüllten Feldern **An** und **Betreff**.

In einem E-Mail-Thread steht der Betreff groß oben. Jede Nachricht wird als Karte angezeigt, die neueste oben auf dem Bildschirm. Ältere Nachrichten sind auf eine Zeile eingeklappt. Tippe auf eine, um sie zu öffnen. Ungelesene Nachrichten bleiben geöffnet. Bei langen Threads werden die erste und letzte Nachricht angezeigt. Klicke auf **weitere Nachrichten**, um den Rest zu sehen. Tippe unter einem Absender auf **an …**, um Absender, An, Cc und Datum zu sehen. Anhänge erscheinen als Karten, die du öffnen oder herunterladen kannst.

Tippe oben in einem Chat oder einer E-Mail wie in WhatsApp auf **Infos zur Unterhaltung**, um zu sehen, mit wem du schreibst, welche Nummer oder Adresse die Person hat und über welchen Kanal ihr kommuniziert. Außerdem findest du dort **Profil** und **Neue Aufgabe**. Darunter stehen die zugehörigen Aufgaben (mit **Erledigte anzeigen** für abgeschlossene Aufgaben), die in Nachrichten enthaltenen Fotos, Dateien und Links, die Personen sowie alle Organisationen, die der Graph mit ihnen verknüpft, einschließlich ihrer Domains.

Jeder Eintrag öffnet eine eigene Seite. Mit „Zurück“ kommst du zu den Infos zur Unterhaltung zurück, wo du aufgehört hast, und von dort wieder zur Unterhaltung. Wenn du in einem E-Mail-Thread auf den Namen eines Absenders klickst, öffnet sich ebenfalls dessen Seite. Personen, die dem Graph noch nicht bekannt sind, werden ohne Link angezeigt.

Bei Gruppen, Channels und E-Mails an mehrere Personen wird oben die Gruppe mit ihrem eigenen Namen angezeigt (ein Slack-Channel als #name), nicht der Name oder das Foto der zuletzt schreibenden Person. Bei einer Telegram-Gruppe wird dort ihr eigenes Foto angezeigt. In den Infos stehen zuerst alle Personen, die in der Gruppe geschrieben haben, mit der neuesten zuerst, danach die übrigen Mitglieder aus WhatsApp, Telegram oder Slack, alphabetisch nach Namen. Jede Nachricht zeigt das Foto oder die Initialen des Absenders.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke bei ausgewählter Zeile die Eingabetaste, um die Unterhaltung auf dieselbe Weise zu öffnen. Auf einem breiten Bildschirm bleibt die Liste links stehen und die Unterhaltung öffnet sich daneben. Mit den Pfeiltasten nach oben und unten wechselst du zwischen Unterhaltungen. Auch Unterhaltungen, auf die du hier nicht antworten kannst, lassen sich zum Lesen öffnen. Unten steht dann der Grund, zum Beispiel dein eigener Beitrag in einem Slack-Channel, da Antworten von hier aus nur an eine Person gehen.

Wenn der Name nur aus dem Teil einer E-Mail-Adresse vor dem @ besteht, zeigen Posteingang, Unterhaltungskopf und **Infos zur Unterhaltung** die vollständige Adresse an. Ein Anzeigename aus der Quelle oder ein bekannter Name im Graph wird weiterhin als Name angezeigt.

Wenn deine Machine langsam ist oder neu startet, wird der Name der Unterhaltung sofort mit „Wird geladen …“ angezeigt. Ist sie nicht erreichbar, erscheint **Erneut versuchen**.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem App-Symbol, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm. Die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Schreibe in das Feld unten. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um die Nachricht zu senden, oder Umschalttaste+Eingabetaste für einen Zeilenumbruch. Auf dem Handy fügt die Eingabetaste einen Zeilenumbruch ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Chats bleiben bei der neuesten Nachricht, während Fotos geladen werden. Wenn du ältere Nachrichten liest und eine neue eintrifft, wähle **Neue Nachrichten**, um nach unten zu springen.

Auf dem Handy öffnet sich eine Nachricht auf einem eigenen Bildschirm. Tippe oben links auf den Zurück-Pfeil oder benutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in Gmail. Drücke auf **Antworten**, **Allen antworten** oder **Weiterleiten**, um zu schreiben. Der Cursor steht dann in deinem Text. Mit dem Symbol vor den Namen wechselst du zwischen den drei Optionen. Wähle **Von**, wenn du mehrere Adressen hast. Über den Pfeil neben **An** kannst du Bcc und den Betreff einblenden. Tippe auf einen Namen, um die Adresse zu sehen, oder auf das ×, um ihn zu entfernen. Deine Signatur und die zitierte E-Mail findest du hinter **•••** unter deinem Text.

Am Computer öffnet sich die Antwort als Karte unter der letzten Nachricht. Der Thread bleibt darüber sichtbar und daneben steht dein Foto. Die Namen werden in einer Zeile angezeigt. Klicke darauf, um An, Cc und Bcc zu ändern.

Über das Menü am Anfang wechselst du zwischen Antworten, Allen antworten und Weiterleiten. Dort findest du auch **Betreff bearbeiten** und **In eigenem Fenster öffnen**. Letzteres öffnet die Antwort im ganzen Fenster.

Drücke Strg+Eingabetaste oder ⌘Eingabetaste, um zu senden. Mit Esc schließt du die Karte. Dein Text bleibt als Entwurf erhalten. Über das Papierkorb-Symbol verwirfst du ihn. Das kannst du einige Sekunden lang mit **Rückgängig** rückgängig machen.

Auf dem Handy oder nach **In eigenem Fenster öffnen** kommst du mit dem Zurück-Pfeil zum Thread zurück. Dein Text bleibt am Ende als Entwurf erhalten. Um ihn zu verwerfen, wähle unter ⋮ **Entwurf verwerfen**.

Um eine Datei zu senden, drücke auf die Büroklammer: im WhatsApp-Eingabefeld oder oben in einer E-Mail-Antwort. Auf dem Handy kannst du über das Kamerasymbol daneben ein Foto aufnehmen. In einem Chat wird die Büroklammer beim Schreiben zur Seite geschoben. Dateien lassen sich über WhatsApp und E-Mail senden. Andere Chats unterstützen nur Text. Jede Datei wird über dem Eingabefeld angezeigt und lässt sich über × entfernen. WhatsApp unterstützt eine Datei pro Nachricht. Dein Text wird darunter eingefügt. Bei E-Mails sind bis zu fünf Dateien möglich.

Drücke unter dem Thread einer E-Mail auf **Weiterleiten**, um sie an jemand anderen zu senden. Sie wird als neue E-Mail verschickt, nicht im Thread. Die E-Mail und ihre Anhänge stehen unter deinem Text. Über × kannst du einen Anhang entfernen.

Drücke auf das Funkeln-Symbol (**Entwurf für mich erstellen**), um einen Entwurf zu erstellen, den du bearbeiten kannst. Gesendet wird erst, wenn du auf Senden drückst. Über das Menü **⋮** oben rechts findest du **Infos zur Unterhaltung**, **In** der App öffnen (WhatsApp, Gmail und ähnliche Dienste) und **Später senden**. Bei Nachrichten, auf die du nicht antworten kannst, findest du dort ebenfalls **Infos zur Unterhaltung** und **In** öffnen.

Nachdem du auf Senden gedrückt hast, bleibt die Unterhaltung geöffnet und deine Nachricht wird sofort unten rechts angezeigt. Bis sie gesendet wurde, steht dort „Wird gesendet …“. Wenn sie nicht gesendet werden kann, steht dort **Nicht gesendet**. Drücke auf **Erneut versuchen**, um sie noch einmal zu senden. Wenn du die Unterhaltung später öffnest, ist die Nachricht noch da, bevor die App selbst sie synchronisiert.

Wenn du das Fenster schließt, ohne zu senden, bleibt dein Text für das nächste Mal erhalten. Wie jede Nachricht, die du sendest, erscheint er unter Aktivitäten. Wenn sich **Später senden** oder eine Weiterleitung nicht einrichten lässt, wartet sie in einer Aufgabe, von der aus du sie senden kannst.

**Antworten** wird nur dort angezeigt, wo The Machine deine Antwort senden kann. Bei Meetings, Benachrichtigungen und freigegebenen Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ sortiert, der auf ihrer Seite steht. Deine eigene Auswahl über **Bearbeiten** hat Vorrang. Andernfalls werden deine Familie und Freunde sowie Personen, die dich als Familie oder Freund sehen (etwa eine Ehefrau oder ein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Mit **Neue Person** oben in „Personen“ oder **+** in der oberen Leiste auf dem Handy kannst du eine Person hinzufügen. Gib einen Namen sowie, falls bekannt, eine E-Mail-Adresse und eine Organisation ein. Gibt es in deinem Graph bereits eine ähnliche Person, wird sie im Formular zuerst angezeigt. Du kannst dann stattdessen deren Seite öffnen. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Sobald sie dir zum ersten Mal schreibt, werden die Nachrichten ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern, E-Mail-Adressen, die Rolle der Person für dich und die Auswahl zwischen Arbeit und Privat ändern. Das Feld **Notizen** ist für alles, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **Speichern** übernimmst du die Änderungen. **Abbrechen** lässt alles unverändert.

Deine Änderungen bleiben erhalten, auch wenn die Angaben der Person erneut nachgeschlagen oder Personen über **Zusammenführen** und **Rückgängig** bearbeitet werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Wenn du den Namen leerst, wird wieder der Name aus den Nachrichten angezeigt.

Um das Foto zu ändern, klicke darauf. Wähle **Bild hochladen**, ein gefundenes Foto oder **Bild entfernen**. Vor dem Speichern kannst du das Bild zuschneiden: Ziehe es im Kreis, um es zu verschieben, und passe den Zoom mit dem Schieberegler, dem Mausrad oder einer Pinch-Geste an, bis das ganze Bild hineinpasst. Große Handyfotos werden für dich verkleinert und richtig ausgerichtet. Mit **Speichern** wird das neue Bild überall sofort angezeigt. Es bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise identisch sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Mit **Prüfen** werden sie unter **Gleiche Person?** angezeigt. **Zusammenführen** führt sie samt Nachrichten, Notizen, Rollen und Projekten zusammen. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Entscheidung wird kurz beim Paar angezeigt. Danach verschwindet es aus der Liste. Die Liste wird ausgeblendet, wenn es nichts mehr zu prüfen gibt.

Eine Person mit einer Adresse, die einer bekannten Adresse nur ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, da jede Person irgendeinen Namen verwenden kann. Zwei Adressen auf verschiedenen Domains werden nur dann als mögliche Übereinstimmung angezeigt, wenn es eine weitere Verbindung gibt, etwa gemeinsame Kontakte oder ein kleines Projekt. Bei einem einzelnen Vornamen („Sam“ und „Sam Lee“) ist mehr nötig: dasselbe Unternehmen, dieselbe Telefonnummer oder dasselbe LinkedIn-Profil.

Eine Person, die deinen Namen an einer Adresse verwendet, die nicht dir gehört, wird nie vorgeschlagen. Füge stattdessen unter Einstellungen deine anderen Adressen hinzu: [Deine Adressen](settings.md#your-addresses).

Wenn bei unterschiedlichen Domains nur der Vorname übereinstimmt, etwa „Sam“ und „Sam Lee“, werden die Personen nur bei derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einer Person aus einem über einen Chat erstellten Meeting übereinstimmt oder die Adresse zu jemandem gehört, den du bereits kanntest, aber nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein geschäftlicher Kontakt von außerhalb deines Unternehmens und ein privater Chat mit nur einem gemeinsamen Namen werden nicht automatisch zusammengeführt. Sie erscheinen als mögliche Übereinstimmung zur Prüfung.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach kannst du alle Zusammenführungen rückgängig machen.

Um zwei Personen selbst zusammenzuführen, öffne eine ihrer Seiten und wähle **⋯**, **Gleiche Person wie…** und dann die andere Person. Auf der Seite einer zusammengeführten Person stehen unter **Zusammengeführt aus** die Gründe. Mit **Rückgängig** kannst du die Personen wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…**, dann **Löschen**. Dabei werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, ihre Adressen, nachgeschlagene Angaben, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben erhalten, aber ihr Name wird entfernt. Sie wird auch durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse nicht erneut hinzugefügt. Der Vorgang lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an eine Person unzustellbar ist, wird ihre Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird zuerst angezeigt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich das Senden-Menü. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an sie zugestellt wird.

## Berufsbezeichnung und Foto

Bei Personen mit einer geschäftlichen Adresse werden Berufsbezeichnung, Foto, LinkedIn-Profil und Stadt wie [Organisationsdaten](organization-data.md) nachgeschlagen. Bei einer gehosteten Machine werden dafür nur Name und Unternehmensdomain abgerufen. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, nie die Adresse selbst. Du kannst die Funktion unter **Einstellungen** im Bereich Sicherheit deaktivieren: **Arbeitskontakte nachschlagen**.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert auch das Lesen der Website vor einem ersten Meeting und die Websuche (siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen zu einer Person findet, werden auf ihrer Seite auch der Infotext, der Beginn ihrer aktuellen Rolle und die beiden vorherigen Rollen angezeigt. Auch Vorbereitungen nutzen diese Angaben. Der Infotext wird dabei nur verwendet, wenn die Person keine eigene Biografie hat.

Deine Kontakte werden mit Informationen ergänzt, die die Dienste bereits gelesen haben: eine Berufsbezeichnung, Telefonnummer und Zeitzone aus Slack, eine Biografie und einen Ort aus X, eine Überschrift und ein Foto von LinkedIn, Berufsbezeichnungen aus Google contacts und Salesflare sowie das Kontaktfoto aus Salesflare, wenn der Dienst selbst eines gespeichert hat. Bewege den Mauszeiger über die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook fügt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten hinzu, außerdem Berufsbezeichnungen und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram kommen über deine WhatsApp-Synchronisierung und deine Verbindung zu Telegram-Chats. Pro Dienst werden bis zu 50 Fotos am Tag abgerufen, nur für Personen, die bereits in deinem Graph sind. Niemand wird darüber benachrichtigt. Ein Facebook-Geburtstagsimport fügt beim Speichern das Profilbild einer Person hinzu, wenn noch kein Foto vorhanden ist ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos zusammen mit dem freigegebenen Eintrag einer Person geteilt. Fotos aus Google contacts, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie geteilt.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, öffnet sich **Über dich**. Beim Import wird dein eigener Eintrag übersprungen.

Unter „Über dich“ stehen deine Adressen und jeweils ihre Quelle. Du kannst sie in **Einstellungen** unter Konto ändern. Um deinen Kontakt mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Deine Rolle für andere

Rollen, die deine Machine aus deinen Nachrichten erkennt, stehen auf der Seite einer Person unter **Für dich**. Angezeigt werden nur die Wörter, die auf die Rolle hinweisen, etwa eine Berufsbezeichnung. Wenn jemand sagt, dass er dein Buchhalter oder Kunde ist, reicht das nicht aus. Dafür braucht es auch etwas von deiner Seite, zum Beispiel deine Nachrichten oder Meetings mit der Person. Du musst die Rolle nicht bestätigen. Ist sie falsch, kannst du sie über **Bearbeiten** auf der Seite oder über **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** korrigieren. The Machine lernt aus deinen Änderungen.

## Was The Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Unter **Lernen** werden allgemeine Fakten gespeichert. Mit **Hinzufügen** kannst du in deinen eigenen Worten einen weiteren Fakt hinzufügen. Für jeden Fakt gibt es ein Menü:

- **Bearbeiten** ändert den Fakt direkt.
- **Nicht über diese Person** macht daraus wieder einen allgemeinen Fakt unter **Lernen**, **Fakten**.
- **Entfernen** löscht ihn überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen Änderungen und neue Erkenntnisse deiner Machine: eine Rolle, ein Arbeitsplatz, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Jede Zeile zeigt Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Zeile falsch ist, kannst du sie über **⋯** direkt korrigieren: mit **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Platz zurückzusetzen. Es werden drei Zeilen angezeigt. Mit **Mehr anzeigen** siehst du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, steht in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie unter **4 Personen heute aktualisiert** aufgeführt. Siehe [Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu ihr erstellen.
