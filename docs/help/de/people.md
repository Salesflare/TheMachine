---
title: Personen
area: graph
summary: Alle, mit denen du in Kontakt bist: ihre Seite, Zusammenfassung und ihr Verlauf sowie die Möglichkeiten, Personen hinzuzufügen, zu bearbeiten, zusammenzuführen oder zu löschen.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4345240fa1c6e114
---
Alle, mit denen du in Kontakt bist, zuerst die engsten, aus deinen Nachrichten und Meetings. Newsletter, Belege und andere Rundmails fügen niemanden hinzu, bis du antwortest. Sie stehen unter „Ausgeblendete Absender“ unterhalb der Liste. Mit „Als Person anzeigen“ wird jemand zur Liste hinzugefügt. Felder, Tags und Import funktionieren in allen drei Listen gleich. Jede Liste hat eigene Filter: siehe [The Graph](graph.md).

Ein gemeinsames Postfach (info@, Kundenservice, der Name eines Geschäfts) zählt für die Organisation, nicht als Person, auch wenn du dorthin schreibst.

## Die Seite einer Person

Oben stehen Foto, Name, Titel, Organisation und Ort sowie eine Zeile dazu, wie ihr in Kontakt seid („Täglicher Austausch · letzter Kontakt gestern · nächstes Meeting Di., 27. Okt.“). Der letzte Kontakt wird als „gerade eben“, „vor 3 Stunden“, „gestern“ oder „vor 3 Tagen“ angezeigt, ältere Kontakte als Datum. Bewege den Mauszeiger darauf, um das genaue Datum zu sehen. Darunter findest du:

- **Kontakt**: Telefonnummern und E-Mail-Adressen. Tippe auf eine, um anzurufen oder zu schreiben, oder **Kopieren**. Auch der **Geburtstag** wird hier angezeigt, zusammen mit der Quelle (Google Kontakte, Google Kalender, Facebook, deine Notizen oder du): siehe [The Graph](graph.md#birthday).
- **Mit dir**: welche Rolle die Person für dich hat, ob sie ein Arbeits- oder Privatkontakt ist und zu deiner Familie oder Fleet gehört, sowie **In Fleet ansehen**.
- **Auch auf**: die anderen Orte, an denen ihr miteinander sprecht. **Slack** öffnet die Person in Slack oder euren neuesten Slack-Thread.
- **Personen** und **Projekte**, zu denen sie gehört, **Offen zwischen euch** (gegenseitige Versprechen mit **Als erledigt markieren** und **Entfernen**) sowie ihren **Verlauf**.

Adressen und Chats einer Person werden automatisch zusammengeführt, wenn klar ist, dass sie zu derselben Person gehören, zum Beispiel eine geschäftliche E-Mail-Adresse, die mit der eigenen Adresse in CC steht. Das passiert auch, wenn jemand, mit dem du chattest, über den Link, den du der Person dort geschickt hast, einen Anruf bucht und die Firma oder der Nachname übereinstimmt.

Wenn auf einer Seite **Diese Seite konnte nicht geladen werden.** steht, tippe auf **Erneut versuchen**. Wenn die Meldung weiterhin angezeigt wird, tippe unten auf der Seite auf **Stimmt etwas nicht?**.

## Zusammenfassung

Oben auf der Seite einer Person stehen ein paar kurze Zeilen dazu, was entschieden, erfragt, geplant oder versprochen wurde, mit allen genannten Personen. The Machine formuliert sie neu, wenn es etwas Neues gibt, aber nur für Personen, mit denen du wirklich in Kontakt bist, und prüft jede Zeile vorher. Normalerweise geschieht das einmal täglich, bei Änderungen an einer Angelegenheit mit der Person, etwa einer neuen Frist oder einer zurückgenommenen Bitte, innerhalb weniger Stunden.

Vage Aussagen werden ausgelassen. Wenn es nichts Konkretes zu sagen gibt, erscheint keine Zusammenfassung. Jede Zeile führt zu ihrer Quelle: Nachrichten von einem Tag werden mit Datum und Anzahl zusammengefasst und lassen sich gemeinsam öffnen.

Mit **Bearbeiten** kannst du die Zusammenfassung in deinen eigenen Worten schreiben. Gibt es Neuigkeiten, zeigt The Machine eine **Vorgeschlagene Aktualisierung** mit **Übernehmen** und **Meine behalten** an. Mit **The Machine schreiben lassen** übergibst du die Zusammenfassung wieder an The Machine.

Für Meeting-Vorbereitungen werden nur die Zeilen aus dem Bereich der jeweiligen Aufgabe verwendet, also Arbeit oder Privat. Die Zusammenfassung bleibt auf deiner Machine. Dein Team sieht sie nie.

## Verlauf

Jede Personen- und Organisationsseite hat einen Verlauf, sortiert mit den neuesten Einträgen zuerst: E-Mails, Meetings mit ihren Zoom-Zusammenfassungen, Intercom-Unterhaltungen mit **In Intercom öffnen**, Chats über WhatsApp, Telegram, Slack, LinkedIn und X, Aufgaben, Versprechen und Projektänderungen. Über die Chips oben kannst du jeweils eine Quelle auswählen. Mit **Mehr anzeigen** werden ältere Einträge geladen.

Anstehende Meetings stehen oben unter **Demnächst**, das nächste zuerst. **Alle anstehenden zeigen** zeigt die übrigen. Bei einem Meeting wird jede teilnehmende Person einmal aufgeführt. Bei Meetings mit Notizen oder Transkript steht **Notizen** oder **Transkript**. Klicke darauf, um sie zu lesen.

Deine Verläufe gehören dir: Im Graph deines Teams werden nur Inhalte angezeigt, die deine Freigabeeinstellungen zulassen. Über **Team** oberhalb des Verlaufs kannst du auf einer Seite Inhalte sehen, die Teammitglieder geteilt haben. Bei jedem Eintrag steht, von wem er stammt. **Meine** zeigt nur deine eigenen Inhalte.

## Arbeit und Privat

Auf den Tabs **Arbeit** und **Privat** werden Personen nach ihrem Typ aufgeführt, der auch auf ihrer Seite steht. Deine eigene Auswahl unter **Bearbeiten** hat Vorrang. Ansonsten werden deine Familie und Freunde sowie Personen, die mit dir verwandt oder befreundet sind (etwa deine Frau oder dein Vater), als privat eingestuft, unabhängig davon, von welcher Adresse aus sie schreiben. Dein Team sieht keine privaten Kontakte.

## Person hinzufügen

Tippe oben in „Personen“ auf **Neue Person** oder auf dem Handy in der oberen Leiste auf **+**. Gib einen Namen sowie, falls vorhanden, eine E-Mail-Adresse und Organisation ein. Wenn es in deinem Graph bereits eine ähnliche Person gibt, wird sie im Formular zuerst angezeigt, damit du stattdessen ihre Seite öffnen kannst. Mit **Hinzufügen** wird die neue Seite geöffnet.

Eine hinzugefügte Person bleibt erhalten, auch wenn es noch keine Nachrichten gibt. Die erste Nachricht wird ihr zugeordnet.

## Person bearbeiten

Mit **Bearbeiten** oben auf der Seite kannst du Name, Titel, Organisation, Ort, LinkedIn, Telefonnummern und E-Mail-Adressen, die Rolle der Person für dich sowie die Angabe Arbeit oder Privat ändern. Das Feld **Notizen** ist für alles gedacht, woran du dich erinnern möchtest. Notizen bleiben beim Zusammenführen erhalten. Mit **Speichern** werden die Änderungen übernommen, mit **Abbrechen** verworfen.

Deine Änderungen bleiben erhalten, auch wenn die Angaben der Person erneut abgerufen werden oder du sie mit **Zusammenführen** und **Rückgängig** bearbeitest. Leere ein Feld, um wieder den abgerufenen Wert zu verwenden. Wenn du den Namen leerst, wird der Name aus den Nachrichten wiederhergestellt.

Um das Foto zu ändern, klicke darauf: **Bild hochladen**, ein gefundenes Foto auswählen oder **Bild entfernen**. Das Foto bleibt auf deiner Machine.

## Zwei Personen zusammenführen

Wenn zwei Personen möglicherweise dieselbe sind, fragt ihre Seite, ob es sich um dieselbe Person handelt. In „Personen“ werden sie unter **Gleiche Person?** aufgeführt. Mit **Zusammenführen** werden sie samt Nachrichten, Notizen, Rollen und Projekten zusammengeführt. Mit **Nicht dieselbe** bleiben sie dauerhaft getrennt. Deine Antwort wird kurz beim Paar angezeigt, danach verschwindet es aus der Liste. Die Liste verschwindet, sobald es keine offenen Fragen mehr gibt.

Eine Person mit einer Adresse, die nur einer dir bekannten Adresse ähnelt, etwa acme-corp.example und acmecorp.example, wird nie als dieselbe Person vorgeschlagen. Nur du kannst ihr eine Rolle zuweisen.

Ein Name allein reicht bei unterschiedlichen Domains nie aus, denn jeder kann einen Namen eingeben. Zwei Adressen mit unterschiedlichen Domains werden nur dann als dieselbe Person vorgeschlagen, wenn noch etwas anderes für eine Verbindung spricht, zum Beispiel dieselben Personen oder ein kleines gemeinsames Projekt. Bei nur einem Vornamen („Sam“ und „Sam Lee“) braucht es mehr: dieselbe Firma, Telefonnummer oder dasselbe LinkedIn-Profil.

Jemand, der an einer fremden Adresse deinen Namen verwendet, wird nie vorgeschlagen. Füge stattdessen deine anderen Adressen unter „Einstellungen“ > [Deine Adressen](settings.md#your-addresses) hinzu.

Wenn bei verschiedenen Domains nur der Vorname übereinstimmt, etwa bei „Sam“ und „Sam Lee“, werden die Personen nur bei gleicher Telefonnummer oder gleichem LinkedIn-Profil vorgeschlagen.

Wenn nur der Vorname zu einem Meeting passt, das über einen Chat erstellt wurde, oder die Adresse zu jemandem gehört, den du bereits kanntest, und nur die Person im Chat sagt, dass sie ihr gehört, wirst du gefragt. The Machine öffnet nie einen Link, um das herauszufinden.

Eine gemeinsame Adresse, etwa info@ oder eine Mailingliste, wird nie mit den Personen zusammengeführt, die darüber schreiben. Ein Arbeitskontakt von außerhalb deiner Firma und ein privater Chat, bei denen nur ein Name übereinstimmt, werden nicht automatisch zusammengeführt. Sie werden als Frage aufgeführt.

Mit **Alle zusammenführen** werden alle Paare in der Liste auf einmal zusammengeführt, außer denen, die du mit **Nicht dieselbe** markiert hast. Mit **Rückgängig** direkt danach werden sie alle wieder getrennt.

Um zwei Personen selbst zusammenzuführen, öffne eine der Seiten und wähle dann **⋯**, **Gleiche Person wie…** und die andere Person aus. Auf der Seite einer zusammengeführten Person steht unter **Zusammengeführt aus**, warum sie zusammengeführt wurde. Mit **Rückgängig** kannst du sie wieder trennen.

## Person endgültig löschen

Öffne auf der Seite das Menü ⋯ und wähle **Endgültig löschen…** und dann **Löschen**. Dadurch werden die Person und alles entfernt, was deine Machine über sie weiß: der Eintrag, Adressen, abgerufene Angaben, Nachrichten, die nur zwischen euch ausgetauscht wurden, und Notizen über sie.

Aufgaben mit dieser Person bleiben erhalten, aber ihr Name wird daraus entfernt. Die Person wird nicht erneut hinzugefügt, auch nicht durch einen Import oder eine Aufgabe zu Facebook-Geburtstagen mit ihrem Namen oder ihrer Adresse. Das lässt sich nicht rückgängig machen.

## Unzustellbar

Wenn eine E-Mail an jemanden nicht zugestellt werden kann, wird die Adresse mit **Unzustellbar** und dem Datum angezeigt. Eine andere Adresse der Person wird nach vorne gesetzt. Neue Entwürfe werden nie an diese Adresse gesendet, wenn eine andere bekannt ist. Ist es die einzige Adresse, warnt dich der Senden-Dialog. Du kannst die E-Mail trotzdem senden.

Eine E-Mail gilt als unzustellbar, wenn der Mailserver meldet, dass es die Adresse nicht gibt, oder wenn sie innerhalb einer Woche dreimal vorübergehend nicht zugestellt werden kann. Der Hinweis wird entfernt, wenn die Person wieder von dieser Adresse aus schreibt oder eine E-Mail an diese Adresse zugestellt wird.

## Beruf und Foto

Bei Personen mit einer Firmenadresse werden Beruf, Foto, LinkedIn-Profil und Stadt wie unter [Organisationsangaben](organization-data.md) beschrieben abgerufen. Bei einer gehosteten Machine werden dafür nur Name und Firmendomain übermittelt. Für ein Foto erhält Gravatar einen Hash der geschäftlichen E-Mail-Adresse, niemals die Adresse selbst. Du kannst das unter **Einstellungen** im Bereich „Sicherheit“ mit **Arbeitskontakte nachschlagen** deaktivieren.

Damit wird auch die [Websuche vor einem ersten Meeting](calendar.md#ready-for-your-meetings) deaktiviert.

Mit dieser Einstellung wird auch das Auslesen von Websites vor einem ersten Meeting sowie die Websuche deaktiviert. Siehe [Bereit für deine Meetings](calendar.md#ready-for-your-meetings).

Wenn Angaben gefunden wurden, zeigt die Seite der Person auch den Infotext, seit wann sie ihre aktuelle Rolle hat und welche zwei Rollen sie davor hatte. Diese Angaben werden auch für Vorbereitungen genutzt. Der Infotext wird nur verwendet, wenn die Person keine eigene Bio hat.

Deine Verbindungen werden durch bereits vorhandene Angaben ergänzt: ein Titel, eine Telefonnummer und eine Zeitzone aus Slack, eine Bio und ein Ort aus X, eine Überschrift und ein Foto aus LinkedIn, Berufstitel aus Google Kontakte und Salesflare sowie ein Kontaktfoto aus Salesflare, wenn dort eines gespeichert ist. Bewege den Mauszeiger auf die Zeile unter dem Namen, um die Quelle zu sehen.

Outlook ergänzt Fotos von Kolleginnen und Kollegen in deiner Organisation sowie von deinen Outlook-Kontakten. Außerdem werden Berufstitel und Firmen deiner Kontakte hinzugefügt ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

WhatsApp- und Telegram-Fotos werden über deine WhatsApp-Synchronisierung und die Verbindung zu deinen Telegram-Chats übernommen: bis zu 50 pro Tag und Dienst, nur für Personen, die bereits in deinem Graph sind. An diese Personen wird nichts gesendet. Beim Import von Facebook-Geburtstagen wird das Profilfoto einer Person ohne Foto hinzugefügt, wenn du es speicherst ([Routinen](routines.md)). Alles bleibt auf deiner Machine.

Im [Team Graph](team-graph.md) einer Work Fleet wird eine kleine Kopie eines Arbeitsfotos zusammen mit dem geteilten Personeneintrag weitergegeben. Fotos aus Google Kontakte, WhatsApp, Telegram oder Facebook sowie Fotos, die du geändert oder entfernt hast, werden nie weitergegeben.

## Über dich

Deine eigenen Adressen und Telefonnummern, auch Alias-Adressen, gehören immer dir und sind nie eine Person in deinem Graph. Wenn du nach dir selbst suchst oder eine Person mit einer deiner Adressen hinzufügst, wird **Über dich** geöffnet. Beim Import wird deine eigene Zeile übersprungen.

Unter „Über dich“ stehen deine Adressen samt Quelle. Ändere sie unter **Einstellungen** im Bereich „Konto“. Um deinen eigenen Kontakt an ein Teammitglied oder einen Freund zu senden, wähle **Meinen Kontakt teilen**. Siehe [Einen Kontakt teilen](share-contact.md).

## Welche Rolle die Person für dich hat

Rollen, die deine Machine in deinen Nachrichten erkennt, stehen auf der Seite der Person unter **Für dich**, zusammen mit den Wörtern, die auf die jeweilige Rolle hinweisen, etwa einem Titel. Wenn jemand sagt, die Person sei deine Buchhalterin oder dein Kunde, reicht das nicht aus. Dafür braucht es auch Hinweise von deiner Seite, etwa eigene Nachrichten oder Meetings mit der Person. Deine Bestätigung ist nicht erforderlich. Stimmt etwas nicht? Mit **Bearbeiten** auf der Seite der Person oder **⋯** in der entsprechenden Zeile unter **Letzte Änderungen** kannst du es korrigieren. Die Machine lernt aus deinen Änderungen.

## Was die Machine über eine Person weiß

Fakten über eine Person stehen auf ihrer Seite unter **Bekannt über**. Allgemeine Erkenntnisse findest du unter „Lernen“. Mit **Hinzufügen** kannst du eine weitere Tatsache in deinen eigenen Worten festhalten. Jede Tatsache hat ein Menü:

- **Bearbeiten** ändert sie direkt.
- Mit **Nicht über diese Person** wird sie wieder zu einer allgemeinen Tatsache unter **Lernen** > **Fakten**.
- **Entfernen** löscht sie überall.

## Letzte Änderungen

Unter **Letzte Änderungen**, eingeklappt direkt über dem Verlauf einer Person, Organisation oder eines Projekts, stehen die Angaben, die deine Machine geändert oder gelernt hat: eine Rolle, wo jemand arbeitet, wie zwei Personen miteinander verbunden sind, eine Tatsache oder eine Projektänderung. Jede Zeile enthält Datum und Quelle. Tippe auf die Quelle, um die Nachricht zu lesen.

Wenn eine Angabe falsch ist, kannst du sie über **⋯** direkt korrigieren: **Bearbeiten**, **Entfernen**, **Nicht über diese Person** oder **Rückgängig**, um ein Projekt an seinen vorherigen Ort zurückzusetzen. Drei Zeilen werden angezeigt. Über **Mehr anzeigen** findest du den Rest.

Bei Personen, deren Angaben deine Machine heute aktualisiert hat, erscheint in der Personenliste ein kleiner Punkt. Oben in der Liste werden sie mit „Heute 4 Personen aktualisiert“ aufgeführt. Siehe [The Graph](graph.md).

## Aufgabe zu einer Person

Mit **Neue Aufgabe** im Menü **⋯** einer Person, Organisation oder eines Projekts kannst du eine Aufgabe dazu erstellen.
