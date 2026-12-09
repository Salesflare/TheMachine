---
title: Personen
area: graph
summary: Alle, mit denen du Kontakt hast: ihre Seite, Zusammenfassung und ihr Verlauf sowie das Hinzufügen, Bearbeiten, Zusammenführen oder Löschen von Personen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b01faf8b8c158399
---
Alle, mit denen du Kontakt hast, sortiert nach Nähe, aus deinen Nachrichten und Besprechungen. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Verborgene Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand hinzugefügt. Felder, Tags und Importe funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsamer Posteingang (info@, Kundenservice, der Name eines Geschäfts) zählt für die zugehörige Organisation, nicht als Person. Das gilt auch, nachdem du dorthin geschrieben hast.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie du mit der Person in Kontakt bist („Täglich im Austausch · letzter Kontakt gestern · nächstes Treffen Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt. Bei länger zurückliegenden Kontakten steht dort ein Datum. Bewege den Mauszeiger darüber, um das genaue Datum zu sehen. Darunter findest du:

- **„Kontakt“**: Telefonnummern und E-Mail-Adressen. Tippe auf eine Nummer oder Adresse, um anzurufen oder zu schreiben, oder auf **„Kopieren“**, um sie zu kopieren. Hier wird auch der **„Geburtstag“** angezeigt, einschließlich der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du selbst): siehe [The Graph](graph.md#birthday).
- **„Mit dir“**: was die Person für dich ist, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Family oder Fleet gehört, mit **„In Fleet ansehen“**.
- **„Auch auf“**: die anderen Orte, an denen du mit der Person sprichst. Über **„Slack“** öffnest du ihr Profil in Slack oder den neuesten Slack-Thread mit ihr.
- **Personen** und **Projekte**, zu denen sie gehört, **„Offen zwischen euch“** (gegenseitige Versprechen, mit **„Als erledigt markieren“** und **„Entfernen“**) und ihr **„Verlauf“**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse mit der eigenen Adresse in CC. Das gilt auch, wenn jemand, mit dem du chattest, über den Link, den du geschickt hast, einen Anruf bucht und der Firmenname oder Nachname übereinstimmt.

Wenn auf einer Seite **„Diese Seite konnte nicht geladen werden.“** steht, tippe auf **„Erneut versuchen“**. Falls die Meldung weiterhin erscheint, tippe unten auf der Seite auf **„Stimmt etwas nicht?“**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was besprochen, gefragt, geplant oder versprochen wurde, mit den Namen aller Beteiligten. The Machine schreibt die Zusammenfassung neu, wenn es etwas Neues gibt, und zwar nur für Personen, mit denen du wirklich Kontakt hast. Jede Zeile wird vorher geprüft. Normalerweise passiert das einmal am Tag, bei Änderungen an einer Angelegenheit innerhalb weniger Stunden, zum Beispiel bei einer neuen Frist oder wenn eine Anfrage zurückgenommen wird.

Unklare Zeilen werden ausgelassen. Gibt es nichts Konkretes zu sagen, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten von einem Tag werden mit einem gemeinsamen Datum und ihrer Anzahl angezeigt und lassen sich zusammen öffnen.

Mit **„Bearbeiten“** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Gibt es Neuigkeiten, zeigt The Machine eine **„Vorgeschlagene Aktualisierung“** mit **„Übernehmen“** und **„Meine behalten“**. Mit **„The Machine schreiben lassen“** gibst du die Zusammenfassung wieder an The Machine ab.

Besprechungsvorbereitungen verwenden die Zusammenfassung, aber nur die Zeilen aus dem jeweiligen Aufgabenbereich (Arbeit oder Privat). Sie bleibt auf deiner Machine und ist für dein Team nicht sichtbar.

## Verlauf

Die Seite jeder Person und Organisation hat einen Verlauf, der mit dem Neuesten beginnt: E-Mails, Besprechungen und ihre Zoom-Zusammenfassungen, Intercom-Unterhaltungen (mit **„In Intercom öffnen“**), WhatsApp-, Telegram-, Slack-, LinkedIn- und X-Chats, Aufgaben, Versprechen und Projektänderungen. Mit den Filtern oben wird jeweils eine Quelle angezeigt. **„Mehr anzeigen“** lädt ältere Einträge.

Anstehende Besprechungen stehen oben unter **„Demnächst“**, die nächste zuerst. Mit **„Alle anstehenden zeigen“** werden auch die übrigen angezeigt. Bei einer Besprechung siehst du, wer dabei war, jede Person nur einmal. Besprechungen mit Notizen oder Transkript sind mit **„Notizen“** oder **„Transkript“** gekennzeichnet. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir. Im Graph deines Teams ist nur sichtbar, was deine Freigabeeinstellungen erlauben. Über **„Team“** oberhalb des Verlaufs einer Seite werden geteilte Einträge von Teammitgliedern angezeigt. Bei jedem Eintrag steht, von wem er stammt. **„Meine“** zeigt nur deine Einträge.

### Im Verlauf antworten

Klicke auf eine Nachricht, um sie zu lesen. Ein Chat, auf den du antworten kannst, wird direkt als Chat geöffnet, egal ob du ihn im Verlauf, in der Suche oder im Posteingang aufrufst. Unten kannst du deine Nachricht eingeben. Eine Chatantwort geht in denselben Chat auf LinkedIn, WhatsApp, Slack und anderen Diensten. Eine E-Mail, auf die du antworten kannst, wird als Thread geöffnet. Unter der neuesten Nachricht findest du **„Antworten“** und **„Allen antworten“**. Deine Antwort wird in diesem Thread verfasst, und **„An“** sowie **„Betreff“** sind bereits ausgefüllt.

Klicke oder tippe im Posteingang auf eine Zeile oder drücke die Eingabetaste, während sie ausgewählt ist, um sie auf dieselbe Weise zu öffnen.

Ein Chat sieht aus wie in einer Chat-App. Oben stehen das Foto oder die Initialen der Person mit dem Symbol der App, ihr Name und darunter die App. Die Unterhaltung füllt den Bildschirm, die neueste Nachricht steht unten. Scrolle nach oben, um ältere Nachrichten zu sehen. Unten kannst du deine Nachricht eingeben. Drücke die Eingabetaste oder die runde Senden-Schaltfläche, um sie zu senden, oder Umschalt+Eingabetaste für eine neue Zeile. Auf dem Handy fügt die Eingabetaste eine neue Zeile ein. Die Tastatur öffnet sich erst, wenn du auf das Eingabefeld tippst.

Auf dem Handy wird eine Nachricht auf einem eigenen Bildschirm geöffnet. Tippe oben links auf den Zurück-Pfeil oder nutze die Zurück-Funktion deines Handys, um zur Liste zurückzukehren, an der du aufgehört hast.

Eine E-Mail-Antwort sieht aus wie in einer Mail-App. Oben steht der Betreff, darunter der Thread, damit du ihn lesen kannst. Tippe darunter auf **„Antworten“** oder **„Allen antworten“**, um zu schreiben. Über den Pfeil neben **„An“** kannst du Cc und Bcc hinzufügen. Entferne Personen mit dem × oder gib eine Adresse ein, um sie hinzuzufügen. Deine Signatur steht unter deinem Text. Die beantwortete E-Mail wird darunter zitiert, wie in Mail-Apps üblich. Tippe auf **„•••“**, um sie einzublenden.

Tippe auf das Funkeln (**„Entwurf für mich erstellen“**), um einen Entwurf zu erhalten, den du bearbeiten kannst. Es wird nichts gesendet, bevor du auf „Senden“ tippst. Im Menü **„⋮“** oben rechts findest du **„Öffnen in“**, um die Nachricht in der jeweiligen App zu öffnen (WhatsApp, Gmail und ähnliche Apps), sowie **„Später senden“**. Bei einer Nachricht, auf die du nicht antworten kannst, findest du dort ebenfalls **„Öffnen in“**.

Wenn du das Fenster schließt, ohne die Nachricht zu senden, bleibt dein Text für das nächste Mal erhalten. Er wird in der Aktivität wie jede von dir gesendete Nachricht angezeigt. Kann die Nachricht nicht gesendet werden, wartet sie als Aufgabe darauf, dass du sie von dort aus sendest.

**Antworten** wird nur angezeigt, wenn The Machine die Antwort senden kann. Bei Besprechungen, Benachrichtigungen und geteilten Nachrichten von Teammitgliedern gibt es diese Option nicht.

## Arbeit und Privat

In den Tabs **„Arbeit“** und **„Privat“** sind Personen nach ihrem Typ sortiert, der auf ihrer Seite angezeigt wird. Deine eigene Auswahl über **„Bearbeiten“** hat Vorrang. Andernfalls werden deine Family und Friends sowie Personen, die für dich Familie oder Freunde sind (zum Beispiel deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Tippe oben in „Personen“ auf **„Neue Person“** oder auf dem Handy in der oberen Leiste auf **„+“**. Gib einen Namen und, wenn vorhanden, eine E-Mail-Adresse und Organisation ein. Gibt es in deinem Graph bereits eine ähnliche Person, wird sie im Formular zuerst angezeigt. So kannst du stattdessen die bestehende Person öffnen. Mit **„Hinzufügen“** wird die neue Seite geöffnet.

Eine Person, die du hinzufügst, bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird mit ihr verknüpft.

## Person bearbeiten

Mit **„Bearbeiten“** oben auf der Seite kannst du den Namen, Titel, die Organisation, den Ort, LinkedIn, Telefonnummern und E-Mail-Adressen ändern, ebenso wie die Beziehung zu dir und die Angabe „Arbeit“ oder „Privat“. Im Feld **„Notizen“** kannst du alles festhalten, woran du dich erinnern möchtest. Notizen bleiben auch nach dem Zusammenführen erhalten. Mit **„Speichern“** werden deine Änderungen übernommen, mit **„Abbrechen“** verwirfst du sie.

Deine Änderungen bleiben erhalten, auch wenn die Angaben erneut nachgeschlagen oder Personen über **„Zusammenführen“** und **„Rückgängig“** zusammengeführt oder getrennt werden. Leere ein Feld, um wieder den nachgeschlagenen Wert zu verwenden. Bei einem leeren Namen wird wieder der Name aus den Nachrichten eingetragen.

Klicke auf das Foto, um es zu ändern: **„Bild hochladen“**, ein gefundenes Foto auswählen oder **„Bild entfernen“**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe Person sind, wirst du auf ihrer Seite gefragt, ob sie dieselbe Person sind. Oben in „Personen“ steht, wie viele mögliche Duplikate es gibt. Über **„Prüfen“** werden sie unter **„Gleiche Person?“** geöffnet. Mit **„Zusammenführen“** werden sie zusammengeführt, einschließlich aller Nachrichten, Notizen, Rollen und Projekte. **„Nicht dieselbe“** hält sie dauerhaft getrennt. Deine Antwort wird kurz für das Paar angezeigt, dann verschwindet es aus der Liste. Die Liste wird ausgeblendet, sobald es keine offenen Fragen mehr gibt.

Jemand mit einer Adresse, die nur einer bekannten Adresse ähnelt, zum Beispiel acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst dieser Person eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit verschiedenen Domains werden nur dann zum Zusammenführen vorgeschlagen, wenn noch etwas anderes sie verbindet, zum Beispiel dieselben Personen oder ein kleines Projekt. Bei einem Vornamen allein („Sam“ und „Sam Lee“) braucht es mehr, etwa dasselbe Unternehmen, dieselbe Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der deinen Namen verwendet, aber eine andere Adresse hat, wird dir nie vorgeschlagen. Füge stattdessen deine weiteren Adressen unter „Einstellungen“, [Deine Adressen](settings.md#your-addresses), hinzu.

Wenn nur der Vorname bei unterschiedlichen Domains übereinstimmt, zum Beispiel „Sam“ und „Sam Lee“, werden die Personen nur mit derselben Telefonnummer oder demselben LinkedIn-Profil vorgeschlagen.

Wenn nur ein Vorname mit einer Besprechung übereinstimmt, die über einen Chat erstellt wurde, oder die Adresse zu einer Person gehört, die du bereits kanntest, und nur die Person im Chat sagt, dass die Adresse ihr gehört, wirst du gefragt. The Machine öffnet niemals einen Link, um das herauszufinden.

Eine gemeinsame Adresse wie info@ oder eine Mailingliste wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deines Unternehmens und ein privater Chat, bei denen nur der Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als offene Frage angezeigt.

Mit **„Alle zusammenführen“** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **„Nicht dieselbe“** markiert hast. Mit **„Rückgängig“** direkt danach werden sie wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der beiden Seiten, dann **„⋯“**, **„Gleiche Person wie…“** und wähle die andere Person aus. Auf der Seite der zusammengeführten Person wird unter **„Zusammengeführt aus“** angezeigt, warum sie zusammengeführt wurde. Mit **„Rückgängig“** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite der Person das Menü „⋯“ und wähle **„Endgültig löschen…“**, dann **„Löschen“**. Dadurch werden die Person und alle Informationen gelöscht, die deine Machine über sie kennt: ihr Eintrag, Adressen, nachgeschlagene Details, Nachrichten, die nur zwischen euch beiden ausgetauscht wurden, und Notizen über sie.

Aufgaben, an denen die Person beteiligt ist, bleiben bestehen, aber ihr Name wird entfernt. Sie wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Facebook-Geburtstagsaufgabe mit ihrem Namen oder ihrer Adresse. Dieser Vorgang kann nicht rückgängig gemacht werden.

## Unzustellbar

Wenn eine E-Mail an jemanden unzustellbar ist, wird die Adresse mit **„Unzustellbar“** und dem Datum angezeigt. Eine andere Adresse der Person steht dann an erster Stelle. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich die Senden-Ansicht. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass die Adresse nicht existiert, oder nach drei vorübergehenden Fehlern innerhalb einer Woche. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse schreibt oder eine E-Mail an sie zugestellt wird.

## Jobtitel und Foto

Personen mit einer Firmenadresse erhalten einen nachgeschlagenen Jobtitel, ein Foto, LinkedIn und einen Ort, wie unter [Organisationsdetails](organization-data.md). Bei einer gehosteten Machine werden dafür nur der Name und die Domain des Unternehmens abgefragt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen Adresse, niemals die Adresse selbst. Deaktiviere die Funktion unter **„Einstellungen“**, im Bereich „Sicherheit“: **Arbeitskontakte nachschlagen**.

Dadurch wird auch die [Websuche vor einem ersten Treffen](calendar.md#ready-for-your-meetings) deaktiviert.

Diese Einstellung deaktiviert außerdem das Auslesen der Website vor einem ersten Treffen und die Websuche (siehe [Bereit für deine Besprechungen](calendar.md#ready-for-your-meetings)).

Wenn die Suche Informationen findet, zeigt die Seite der Person auch den Infotext, seit wann sie ihre aktuelle Position hat und ihre beiden vorherigen Positionen. Auch Vorbereitungen verwenden diese Informationen. Den Infotext verwenden sie nur, wenn die Person keine eigene Biografie hat.

Deine Verbindungen werden um Informationen ergänzt, die bereits an anderen Orten verfügbar sind: einen Titel, eine Telefonnummer und eine Zeitzone aus Slack, einen Infotext und Ort aus X, eine Überschrift und ein Foto von LinkedIn, Jobtitel aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn dort eines hinterlegt ist. Bewege den Mauszeiger über die Zeile unter dem Namen, um zu sehen, woher die Information stammt.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation und von deinen Outlook-Kontakten sowie Jobtitel und Unternehmen deiner Kontakte ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Fotos aus WhatsApp und Telegram werden über deine WhatsApp-Synchronisierung und deine Telegram-Chats-Verbindung abgerufen: bis zu 50 pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. Ihnen wird nichts gesendet. Ein Facebook-Geburtstagsimport fügt das Profilbild einer Person ohne Foto hinzu, wenn du sie speicherst ([Routinen](routines.md)). Alle Informationen bleiben auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines geschäftlichen Fotos mit dem geteilten Eintrag einer Person übertragen. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie übertragen.

## Über dich

Deine eigenen Adressen und Nummern, auch Aliasse, gehören immer zu dir und nie zu einer Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ werden deine Adressen samt Quelle angezeigt. Ändere sie unter **„Einstellungen“** im Bereich „Konto“. Um deine Kontaktdaten mit einem Teammitglied oder Freund zu teilen, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Was die Person für dich ist

Rollen, die deine Machine in deinen Nachrichten erkennt, werden auf der Seite der Person unter **„Für dich“** angezeigt. Dazu gehören nur die Wörter, die auf die Rolle hinweisen, etwa ein Titel. Wenn jemand sagt, die Person sei deine Buchhalterin oder dein Kunde, reicht das nicht aus. Dafür braucht es auch Informationen von deiner Seite, etwa eigene Nachrichten oder Besprechungen mit der Person. Du musst nichts bestätigen. Stimmt etwas nicht? Mit **„Bearbeiten“** auf der Seite oder über **„⋯“** neben dem Eintrag unter **„Letzte Änderungen“** kannst du es korrigieren. Deine Änderungen helfen beim Lernen.

## Was über eine Person bekannt ist

Fakten über eine Person stehen auf ihrer Seite unter **„Über sie bekannt“**. Allgemeine Erkenntnisse stehen unter „Lernen“. Mit **Hinzufügen** kannst du weitere Informationen in deinen eigenen Worten festhalten. Zu jedem Fakt gibt es ein Menü:

- Mit **Bearbeiten** kannst du ihn direkt ändern.
- **„Nicht über sie“** macht daraus wieder einen allgemeinen Fakt unter **„Lernen“**, **„Fakten“**.
- Mit **Entfernen** wird er überall gelöscht.

## Letzte Änderungen

Unter **Letzte Änderungen**, direkt oberhalb des Verlaufs einer Person, Organisation oder eines Projekts, werden Änderungen und neue Erkenntnisse deiner Machine angezeigt: eine Rolle, der Arbeitsort, die Beziehung zwischen zwei Personen, ein Fakt oder eine Projektänderung. Bei jedem Eintrag stehen das Datum und die Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn ein Eintrag falsch ist, kannst du ihn über **„⋯“** direkt korrigieren: **„Bearbeiten“**, **„Entfernen“**, **„Nicht über sie“** oder **„Rückgängig“**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Einträge werden angezeigt. Mit **„Mehr anzeigen“** siehst du die übrigen.

Eine Person, deren Informationen deine Machine heute aktualisiert hat, ist in der Personenliste mit einem kleinen Punkt markiert. Oben in der Liste steht **„Heute 4 Personen aktualisiert“**. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **„Neue Aufgabe“** im Menü **„⋯“** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe zu ihr erstellen.
