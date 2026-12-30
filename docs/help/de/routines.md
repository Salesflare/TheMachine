---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag deine offenen Deals zusammenfassen. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/routines/spam_auto.py, machine/app/mail_cleanup.py, machine/routines/inbox_cleanup.py, machine/app/inbox_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-inbox-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: fa6e650f133e1c9e
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Lauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie danach regelmäßig, mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus, und mit **Abbrechen** verwirfst du sie.

## Im Chat danach fragen

Frag einfach im Chat einer Aufgabe, in deinem Chat mit The Machine oder in [Talk](talk-live.md): „können wir das jede Woche wiederholen?“, „behalte das im Auge“, „mach das jeden ersten Montag bis zum 15. Juni“. Die Routine wird sofort eingeschaltet, ohne Testlauf. Im Chat siehst du ihren Namen, ihren Rhythmus und den nächsten Lauf sowie **Öffnen** und **Ändern**.

Eine Routine, die du bei einer Aufgabe anforderst, baut auf dieser Aufgabe auf: Bei jedem Lauf liest sie das Ergebnis der Aufgabe und prüft, wem du schon geschrieben hast. So bekommt niemand dieselbe Nachricht zweimal. Die Aufgabe zeigt „Wird jeden Mittwoch wiederholt“, auch wenn sie erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Lauf Nachrichten geschrieben werden müssen, werden bis zu drei davon in einer Aufgabe gesammelt. Du kannst sie durchlesen und **Senden**. Es wird nichts automatisch verschickt. Ein Ergebnis ohne Nachricht erhältst du als Benachrichtigung. Findet ein Lauf nichts Neues, bleibt er still.

Frag auf dieselbe Weise danach: „Was machst du jede Woche für mich?“, „stell das auf 9 Uhr“, „pausiere die Routine“, „führ sie jetzt aus“, „hör auf, das zu wiederholen“. Wenn in einer Antwort steht, dass etwas geplant ist, stimmt das: The Machine gleicht die Antwort mit deinen Routinen ab, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Fang mit „immer wenn“ an und beschreibe danach, was passiert, dann ein Komma und was zu tun ist: „immer wenn ein Kunde einen Fehler meldet, GitHub auf vorhandene Meldungen prüfen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung ergänzen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in meine Tabelle eintragen“.

Der Testlauf ist ein **Anhand des Verlaufs testen**: Er listet Nachrichten der letzten 14 Tage auf, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft sie die neuesten paar Hundert Nachrichten und gibt an, wie weit sie damit zurückgekommen ist. Wenn deine Nachrichten erst später beginnen, zum Beispiel weil du ein Postfach gerade erst verbunden hast, zeigt sie, ab wann sie verfügbar sind. Mit **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte steht **Wann** und was passiert, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine dann tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis, was sie gelesen und was sie ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle ihn unter Lernen > Skills aus und tippe auf **Ausführen, wenn …**. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, außer du nennst einen Dienst („auf Slack“, „per Mail“) oder Besprechungen („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle bei acme.com“), wenn sie nur diese beobachten soll. Nenne ein Unternehmen, Work oder Personal, damit sie in diesem Bereich bleibt.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie läuft nie für importierte Verläufe, für Inhalte, die beim ersten Verbinden eines neuen Kontos eingehen, für deine eigenen Nachrichten oder für Inhalte, die The Machine erstellt hat, zum Beispiel den Entwurf einer Routine.

Jeder Lauf bleibt im Bereich der Nachrichten, durch die er ausgelöst wurde: Er liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Einfache Prüfungen kommen zuerst: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, zum Beispiel „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Paketen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in derselben Unterhaltung starten einen Lauf. Eine Unterhaltung, die bereits einen Lauf gestartet hat, startet 12 Stunden lang keinen weiteren. Eine Direktnachricht auf Slack zählt als eine Unterhaltung, ein Kanal wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, und das kleine Modell liest diese Antwort.

Wenn ein Lauf noch aussteht, werden neue Nachrichten aus derselben Unterhaltung mit einbezogen. Gehen gleichzeitig Nachrichten aus mehreren Unterhaltungen ein, erhält jede ihren eigenen Lauf, einen nach dem anderen.

Auf der Karte steht, wie viele Läufe sie pro Tag startet: bis zu 50, außer du wählst einen anderen Wert. Unter **Zeitpunkt ändern** findest du „Läufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sind alle Läufe des Tages aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort wieder gestartet.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungsbudget. Außerdem gilt das tägliche Nutzungsbudget jeder Routine: Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung mit „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** beginnt sie wieder bei den nächsten eingehenden Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von Routinen kannst du mit **Hinzufügen** eine fertige Routine einschalten. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat). Auf der Karte stehen ihre Formulierungen wie bei jeder Routine. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wird noch erprobt, deshalb ist die Funktion vielleicht noch nicht verfügbar: Auf einer neuen Machine können Geburtstage, Abos und Testphasen sowie Entdeckungen bereits eingeschaltet sein. Jede davon wird automatisch eingeschaltet, sobald es etwas dafür gibt: einen Geburtstag, den sie kennt, Abbuchungen in älteren Mails oder etwas zum Nachschlagen und eine KI, die im Web suchen kann.

Auf der Karte einer automatisch eingeschalteten Routine steht **The Machine hat das für dich eingeschaltet**. Bei der ersten Aufgabe gibt es die Option **Ausschalten**. Eine Routine, die du schon einmal hattest, pausiert oder beendet hast, wird nie von selbst wieder eingeschaltet.

Wenn GitHub oder Stripe verbunden ist, beginnt die Liste mit Beispielen für Routinen, die bei einem Ereignis laufen:

- „Immer wenn ein Check auf main in GitHub fehlschlägt, sag mir, was kaputtgegangen ist und warum“
- „Immer wenn eine Stripe-Zahlung fehlschlägt, einen freundlichen Entwurf für eine Mail an den Kunden schreiben“

Mit **Hinzufügen** wird zuerst der Test anhand des Verlaufs angezeigt. Mit **Hinzufügen** dort übernimmst du die Routine. Was sie dir mitteilt, steht auf ihrer Karte und in einer Benachrichtigung. Ein Entwurf wartet in einer Aufgabe auf dich. Das Beispiel wird ausgeblendet, sobald eine deiner Routinen auf diesem Dienst läuft.

Wenn viele Newsletter eingehen und Newsletter aufräumen ausgeschaltet ist (mindestens 25 in einer Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben ein Hinweis mit der Anzahl und der Aktion, die ausgeführt würde. Dort findest du **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du in einer Woche mindestens 5 Mails von Hand in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie mit **Hinzufügen** hier hinzugefügt. Mit **Nein danke** wird sie nicht wieder angeboten. Vorher verwendete Vorlagen werden ebenfalls nie wieder angeboten.

Mit **Newsletter aufräumen** wird für jeden Bereich (Work und Personal) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jeden gibt es die Optionen **Behalten** und **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-Mail von deiner Adresse gesendet. Andernfalls meldet The Machine dich über die Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, liegt das bei dir. In der Zeile steht warum, zusammen mit **Abmeldeseite öffnen**.

Wenn du keine Aufgaben zu einer Mailingliste möchtest, ihre Mails aber behalten willst, sag im Chat zu einer ihrer Mails: „Für diese Liste muss keine Aufgabe erstellt werden“.

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter der Person aufgeführt, die sie geschrieben hat. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** prüft jede Stunde, ob Mails unbekannter Absender deinen Spamfilter passiert haben. Mails, die nach Spam aussehen, warten gesammelt in einer Aufgabe. Wähle dort **Spam** oder **Kein Spam**: Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Solange die Aufgabe offen ist, kommen neue Mails dazu. Bei Absendern, die du schon einmal als Spam markiert hast, ist **Spam** bereits ausgewählt.

Die automatische Spam-Bereinigung wird noch erprobt. Vielleicht steht sie dir noch nicht zur Verfügung. Eindeutiger Spam wird dann ohne Nachfrage in den Spam-Ordner verschoben, bei Outlook in den Junk-Ordner: Massenwerbung, Betrugsversuche, Phishing, gefälschte Rechnungen und Mails von Absendern, die du in diesem Postfach schon einmal als Spam markiert hast. Nichts wird gelöscht. Mails von Personen, die du kennst, und Mails über Mailinglisten oder Gruppen werden nie verschoben.

Was einen Blick wert sein könnte, wartet weiterhin in der Aufgabe. Zu jedem Eintrag steht kurz, warum: zum Beispiel ein Thema aus deinem Fachgebiet, Presse, eine Veranstaltung oder eine echte Person, die dir geschrieben hat.

Auf der Karte der Routine findest du unter **In Spam verschoben** 30 Tage lang die zuletzt verschobenen Mails mit Absender, Betreff und Begründung. Mit **Kein Spam** wird eine Mail zurück in den Posteingang verschoben. Mails von diesem Absender werden nie wieder verschoben. Dasselbe passiert, wenn du sie in deinem Postfach aus dem Spam-Ordner nimmst. Nach der Auswahl von **Kein Spam** fragt The Machine eine Woche lang wieder nach ähnlichen Mails.

Pro Tag werden höchstens 25 Mails verschoben. Der Rest kommt in die Aufgabe. Es gibt keine Benachrichtigung. In der morgendlichen Zusammenfassung steht in einer Zeile, wie viele Mails verschoben wurden.

Wenn Gmail schreibgeschützt verbunden ist, wie auf einer gehosteten Machine, können Mails nicht in den Spam-Ordner verschoben werden. Sie warten stattdessen in der Aufgabe: Mit **Spam** erhältst du einen Link, über den du sie in Gmail markieren kannst. The Machine fragt danach nicht mehr nach diesem Absender. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. Mails über eine Gruppenadresse wie eine Google Group werden der schreibenden Person zugeordnet, nie der Gruppe.

Bei einem Absender, den du als **Kein Spam** markiert hast, wird in diesem Postfach nie wieder nachgefragt oder eine Mail verschoben. Auch Mails, die du selbst in den Spam verschoben hast, helfen dabei, ähnliche Mails zu erkennen.

Mit **Spam** wird nur diese Mail verschoben, nie der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft.

In einer Aufgabe zum Aufräumen wird nichts geändert, bis du es dort bestätigst oder in [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und nichts wird geändert. Beim Öffnen eines Newsletters werden dessen Bilder geladen. Bei **Spam aufräumen** bleiben Bilder aus dem Web deaktiviert, damit der Absender nicht sieht, dass du die Mail geöffnet hast.

Absender, für die du dich entschieden hast, werden nicht erneut abgefragt. Wenn es an einem Tag keine Newsletter oder Spam-Mails gibt, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

### Posteingang aufräumen

Wird noch erprobt und ist vielleicht noch nicht verfügbar. Die Funktion ersetzt Newsletter aufräumen und Spam aufräumen: eine Routine und eine Aufgabe für alle deine Postfächer. Die Aufgabe findest du unter Privat. In jeder Zeile steht **Arbeit** oder **Privat**.

Auf der Karte gibt es vier Schalter: **Spam markieren**, **Newsletter abbestellen**, **Archivieren, was keine Aufmerksamkeit braucht** und **Lesen, zusammenfassen und archivieren**. Wenn du die Routine hinzufügst, sind alle Schalter außer dem letzten eingeschaltet. Bei einem schreibgeschützten Postfach steht das am Schalter. Dort markierst du Spam selbst, und nichts wird archiviert.

Jede Mail wird aufgeräumt, außer du wählst **Behalten**. In der Zeile steht, warum sie dabei ist, zum Beispiel „Nie geöffnet, 12 diesen Monat“. Bei einem Newsletter, den du oft öffnest, ist **Behalten** bereits ausgewählt. Tippe auf eine Zeile, um die Mail zu lesen. Bei Spam bleiben Bilder aus dem Web deaktiviert.

Ist **Spam markieren** eingeschaltet, kann eindeutiger Spam automatisch in den Spam-Ordner verschoben werden, wie bei Spam aufräumen. Auf der Karte werden die verschobenen Mails 30 Tage lang angezeigt. Mit **Kein Spam** verschiebst du eine Mail zurück. In der Aufgabe landen nur Mails, bei denen unsicher ist, ob es Spam ist.

Der Rest wartet, bis du **Aufräumen** auswählst. Mit **Rückgängig** wird alles einen Tag lang wiederhergestellt, außer einer Abmeldung. Die ist endgültig. Solange die Aufgabe offen ist, kommen neue Treffer dazu. Angezeigt werden bis zu 25 Zeilen, danach folgen weitere.

**Archivieren, was keine Aufmerksamkeit braucht** schlägt Newsletter und automatisierte Mails vor, die du seit 3 Tagen ungelesen gelassen hast und von Absendern stammen, die du kaum öffnest. Mails von Personen, die du kennst, und markierte Mails werden nie vorgeschlagen. Mails, die wie eine Rechnung, eine Sicherheitsmitteilung, eine Buchung oder eine Frage aussehen, bleiben ebenfalls außen vor.

**Lesen, zusammenfassen und archivieren** ist für Newsletter, die du normalerweise liest, aber noch nicht geschafft hast. Es werden höchstens 8 pro Tag vorgeschlagen, jeweils mit einer Zusammenfassung in zwei Zeilen in der Aufgabe.

Eine Unterhaltung mit noch offenen Inhalten bleibt im Posteingang: eine weitere Aufgabe, ein Versprechen, eine noch ausstehende Antwort oder eine neuere Nachricht, die du noch nicht gesehen hast. Direkt vor dem Archivieren wird das noch einmal geprüft. In der Zeile steht dann, dass die Mail im Posteingang geblieben ist.

Wenn du bei Spam oder einem Newsletter **Behalten** auswählst, wird dieser Absender nicht erneut vorgeschlagen. Beim Archivieren passiert das nach drei Vorschlägen.

Wenn du Newsletter aufräumen oder Spam aufräumen verwendet hast, werden die Routinen automatisch verschoben und nur ihre jeweiligen Schalter eingeschaltet. Deine bisherigen Entscheidungen zu Absendern bleiben erhalten, ebenso der pausierte Status. Bei einer Routine, deren Formulierungen du geändert hast, bleibt alles unverändert. Auf ihrer Karte findest du **Zu „Posteingang aufräumen“ verschieben**.

Sobald du dich für alle Absender entschieden hast, ist die Aufgabe abgeschlossen und enthält **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wenigen Newsletter-Beiträge ausgewählt, die deine Zeit wert sind, und in einer Aufgabe gesammelt. In einer Zeile steht jeweils, warum der Beitrag für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder nutze **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, nie Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Wenn nichts heraussticht, wird keine Aufgabe erstellt.

The Machine lernt anhand der Inhalte, die du öffnest, markierst oder ungelesen archivierst, sowie über **Mehr davon** und **Weniger davon** bei den einzelnen Vorschlägen, was dich interessiert. Auf der Karte der Routine findest du die ausgewählten Themen unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene Themen hinzufügen. Gestrichelte Themen hat The Machine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Es wird nie eine Benachrichtigung gesendet.

The Machine liest nur Absender, Betreff und den Anfang jedes neuen Newsletters. Dann stellt sie deiner KI eine kurze Frage dazu, mit einem Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierungen änderst, läuft sie wie jede Routine nach deinen Vorgaben.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe: für Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Zu jeder Aufgabe gehört ein kurzer Gruß als Entwurf, im Kanal, über den du normalerweise mit der Person sprichst, zum Beispiel in ihrem WhatsApp-Chat oder deiner Mail-Unterhaltung, und in ihrer Sprache. Der Gruß wird nur gesendet, wenn du ihn verschickst. Für Personen, denen du an diesem Tag schon gratuliert hast, wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Google-Geburtstagsereignisse und dem Kalender „Geburtstage“, der jeden Morgen ausgelesen wird, auch wenn er nicht synchronisiert ist, sowie dem Outlook-Kalender „Geburtstage“), deinen Google-Kontakten auf einer selbst gehosteten Machine und einem Datumsfeld mit dem Namen Birthday bei einer Person im Graph. Wenn noch kein Geburtstag gefunden wurde, steht im Ergebnis **Noch keine Geburtstagsinfos** und wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage eingeschaltet sind, wird in einer Aufgabe angeboten, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jedes Freundes aus. Sie zeigt die Anzahl der gefundenen Geburtstage und die Personen, die anhand ihres Vor- und Nachnamens mit Personen in deinem Graph übereinstimmen. Namen, die mehreren Personen zugeordnet werden können, werden ausgelassen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der Seite der jeweiligen Person gespeichert: der Geburtstag und, falls noch kein Foto vorhanden ist, das Facebook-Profilbild. Ein Geburtstag oder Foto, das du dort selbst einträgst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Der Import wird nicht automatisch wiederholt. Das geht über **Erneut importieren** in der Aufgabe. Der Browser muss bei Facebook angemeldet sein. Wenn das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nie selbst an.

Freunde, die niemand in deinem Graph kennt, werden gezählt und mit einigen Namen aufgelistet. Mit **… als persönliche Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern: jeweils mit Namen und Geburtstag, nie geteilt mit einer Work Fleet. Namen, die bereits einer Person in deinem Graph gehören, oder die jemand hatte, den du dauerhaft gelöscht hast, werden übersprungen. Geburtstagsbenachrichtigungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen und sammelt deine Abos in einer Aufgabe: mit den Kosten, dem nächsten Abbuchungstermin und einem Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich The Machine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt. Wenn [Papierkram](admin.md) aktiviert ist, stehen die Abos auch in der dortigen Liste.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wird nur bei einer Preisänderung wieder nachgefragt. Mit **Kündigen** erhältst du die Seite zum Kündigen oder einen Entwurf, in dem um die Kündigung gebeten wird. Dieser wird nur gesendet, wenn du ihn verschickst. Zwischen den monatlichen Läufen wird täglich geprüft, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird. In diesem Fall wird eine Aufgabe erstellt.

Wenn The Machine das für dich auf der Website erledigen soll, zum Beispiel den Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Damit gibst du dein Einverständnis: The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

Mit **In Kontakt bleiben** erinnert The Machine dich hin und wieder daran, dich bei einer Person zu melden, die dir nahesteht, aber nur, wenn es einen konkreten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste die Personen auswählen, mit denen du selbst über Monate hinweg regelmäßig hin- und herschreibst. Mit **Jemand anderes** kannst du im Graph nach einer anderen Person suchen, entweder über den Namen oder die Adresse. Mit Enter fügst du das oberste Suchergebnis hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kolleginnen oder Kollegen erscheinen dort nicht. Entferne Personen mit ×.

Eine Erinnerung kommt nur, wenn du viel länger als üblich nicht mit der Person gesprochen hast und es einen konkreten Anlass gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird kurz nach diesem Tag mit den neuesten Nachrichten noch einmal nachgesehen. In einer Aufgabe stehen der Grund und ein kurzer Nachrichtenentwurf in dem Kanal, über den du normalerweise mit der Person sprichst, in ihrer Sprache. Die Nachricht wird nur gesendet, wenn du sie verschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen gesendet, höchstens eine pro Person und Monat. Personen, mit denen du kürzlich gesprochen hast, werden nicht berücksichtigt. Mit **Nicht nötig** bei einer Erinnerung wird länger gewartet, bevor The Machine dich erneut an diese Person erinnert. Bei jeder weiteren Auswahl verlängert sich die Wartezeit.

Es werden nie Benachrichtigungen gesendet. Die Routine bleibt immer in Personal: Sie wird nie mit einer Work Fleet geteilt, baut nie auf Arbeit auf (Inhalte aus deinen Work-Konten oder Versprechen und Fakten zur Arbeit) und erstellt, falls vorhanden, Entwürfe in einer Unterhaltung außerhalb der Arbeit.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Secondhand-Seite wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du eigene Filter ergänzen, zum Beispiel „unter 300, höchstens 30 km entfernt, kein ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet The Machine die Suche in ihrem eigenen Browser und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und Wörter, die du ausgeschlossen hast, werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das diese Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand sowie anhand von Rezensionen, Bewertung und Alter des Kontos den Verkäufer. Die passenden Angebote kommen in eine Aufgabe, jeweils mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, kommen neue Fundstücke oben hinzu. Die Anzahl steigt und du erhältst erneut eine Benachrichtigung, weil gute Angebote schnell weg sind. Wenn du die Aufgabe als erledigt markierst, kommt das nächste Fundstück in eine neue Aufgabe. Ein Lauf ohne passende Angebote ändert nichts.

Die Routine bleibt ressourcenschonend und höflich: pro Lauf wird die Suche einmal ausgelesen, höchstens 6 Angebote werden mit einer Pause dazwischen geöffnet und über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI mit einem Foto. Beim ersten Lauf werden die neuesten Angebote geprüft und die übrigen als bereits gesehen erfasst. Spätere Läufe zeigen deshalb nur Neues.

Wenn die Website dich zur Anmeldung auffordert, eine Roboterprüfung zeigt oder das Auslesen verhindert, steht das in einer Aufgabe. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Lauf wird die Seite erneut ausgelesen. The Machine meldet dich nie an und löst keine Prüfungen für dich. Sie kontaktiert auch keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder Filter festlegen. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus einstellen, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du regelmäßig nachkaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn sich ein erneuter Kauf nähert, wird eine Aufgabe mit dem Produkt, dem Shop, dem letzten Preis und dem Datum des letzten Kaufs erstellt.

Mit **Im Shop zur Kasse gehen** wird der [Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, sofern The Machine eine Übereinstimmung bestätigen kann. Andernfalls öffnet sie dort die Produktseite. Prüfe deine Bestellung und bezahle auf der Website des Shops. The Machine kauft nie etwas für dich.

Es sind mindestens drei Bestellungen desselben Artikels in gleichmäßigem Abstand nötig. Deshalb wird bei einem einmaligen Kauf oder einem ungewöhnlich langen Abstand keine Aufgabe erstellt. Derzeit werden Shops unterstützt, die Shopify verwenden. Deine KI liest nur neue Bestellmails dieser Shops, mit einer kurzen Frage pro Lauf. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Aufgaben, die erst sichtbar werden, wenn man einzelne Unterhaltungen zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die Nachrichten, die sie miteinander verbindet, und enthält einen Entwurf oder einen fertigen Plan. Work und Personal werden nie vermischt. Bei einem schwachen Zusammenhang, einem Datum in der Vergangenheit oder einer Information, die bereits in einer Aufgabe vorkommt, wird keine Aufgabe erstellt. Einmal verknüpfte Threads werden nicht noch einmal miteinander verknüpft. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und erst wieder, wenn eine neue Nachricht eingeht. Eine Woche kostet deine KI deshalb nur einige kurze Anfragen. Mit **Jetzt ausführen** wird die Routine sofort gestartet. Mit **Ausprobieren** in **Bearbeiten** siehst du, welche Aufgaben sie erstellen würde, ohne dass tatsächlich welche erstellt werden.

**Was hat sich geändert?** vergleicht einmal pro Woche neue Nachrichten mit älteren, in deinen Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und mehr), auch dienstübergreifend: Eine WhatsApp-Nachricht kann ändern, was eine Mail vor Monaten ausgesagt hat. Work und Personal werden nie miteinander verglichen. Die Routine ist noch nicht für alle verfügbar. Sie erscheint nur unter Vorlagen auf Machines, auf denen sie eingeschaltet wurde.

Ein von dir veröffentlichtes Feature könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr stimmt.

In einer Aufgabe steht klar, was sich im Vergleich wozu geändert hat, zum Beispiel „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail vom März stand, dass er noch fehlt“ oder „deine WhatsApp-Nachricht vom März“. Dazu gibt es beide Nachrichten und einen Entwurf oder Vergleich.

Auch der Jobwechsel einer Person zählt, wenn LinkedIn meldet, dass sie zu einem anderen Unternehmen gewechselt ist, und ihre eigenen früheren Worte einen Grund liefern, ihr jetzt zu schreiben, zum Beispiel „Mein Vorgesetzter hat das Budget nicht genehmigt“. Das kommt höchstens einmal pro Woche vor, mit einer kurzen Nachricht als Entwurf. Ein Jobwechsel allein erstellt hier keine Aufgabe. Die Funktion gibt es nur dort, wo [LinkedIn](linkedin.md#job-changes-and-birthdays)'s Catch up gelesen wird.

Es wird nichts automatisch verschickt. Nachfragen, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn ein weiteres Update eingeht. Es wird nur eine Auswahl geprüft und pro Woche werden höchstens vier Aufgaben erstellt. Deshalb kann ein passender Fall übersehen werden. Mit **Stoppen** werden die Prüfungen beendet.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die ändern könnten, was du tust: einem Zuschuss oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Suche stützt sich auf deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Interessen in der Zusammenfassung. Häufig wird nichts gefunden. In diesem Fall gibt es keine Aufgabe.

Work und Personal werden getrennt betrachtet. Jede Entdeckung wird als unauffällige Aufgabe im jeweiligen Bereich angezeigt, mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird innerhalb einer Woche nicht zweimal gesucht und dieselbe Seite wird dir nicht zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Entdeckungen zum selben Thema stoppen sie. Mit **Ausführen** wird eine Entdeckung nur gelesen und ein Entwurf erstellt. Anmelden oder etwas senden geschieht erst nach deiner Zustimmung.

An die Suche werden nur einfache englische Wörter, Begriffe aus deinen Zusammenfassungsthemen und dieses oder das nächste Jahr übermittelt, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Suche läuft aber weiterhin mit eigenem Code. Sie ändern nie, welche Angaben eine Suche übermitteln darf.

Wenn die Suche nicht möglich ist, steht auf der Karte, warum und was du einschalten musst: eine KI, die im Web suchen kann, oder **Arbeitskontakte nachschlagen** unter **Einstellungen** > Sicherheit. Bei [Vorsichtig](security-levels.md) ist diese Option ausgeschaltet.

Die Suche läuft über die Websuche, die auf deiner Machine bereits eingerichtet ist: die Anmeldung bei deinem eigenen ChatGPT oder Claude oder ein Suchanbieter, den du in OpenClaw eingerichtet hast, falls du OpenClaw verwendest. Für jeden Lauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Ist es erreicht, wird der Lauf beendet.

Die enthaltene KI und ein API-Schlüssel können nicht für die Suche verwendet werden. In diesem Fall wird nichts nachgeschlagen und keine KI verwendet. Im Ergebnis steht, was du einschalten musst.

Solange die Routine einer Vorlage die Formulierungen der Vorlage verwendet, läuft sie mit eigenem Code und nicht über deinen KI-Tarif. (Spam aufräumen listet zuerst neue Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn solche Mails vorhanden sind. In Kontakt bleiben fragt nur zu den ein oder zwei ausgewählten Personen nach.) Ein neuer Name ändert daran nichts. Sobald du die Formulierungen änderst, läuft sie wie jede Routine nach deinen Vorgaben.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Routine zum Aufräumen von Spam verschiebt nichts automatisch. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, nicht für jede Person eine eigene Aufgabe. Mit **Zurück zur Vorlage** in **Bearbeiten** werden die Formulierungen der Vorlage wiederhergestellt.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine die benötigten Inhalte, zum Beispiel Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite Routinen an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Lauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Seiten wie X im Browser. Sie senden oder beantworten nichts, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, außerdem einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine eigens erstellte Adresse, die gelesene Inhalte enthält. Nur Vorlagen verändern Mails: Mails, die du in der zugehörigen Aufgabe bestätigst, und eindeutiger Spam, wenn die automatische Bereinigung aktiviert ist.

Wenn eine Routine mit einem Beitrag oder einer Nachricht enden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Lauf erhältst du den Entwurf als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name beschreibt, worum es geht und wohin der Inhalt soll. Mit **Aus deiner Routine** darunter wird die Routine geöffnet. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**: Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine das nicht für dich erledigen kann, öffnet die Schaltfläche dort die entsprechende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus der Inhalt gesendet wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Du musst also nicht darum bitten, die Aufgabe zu verschieben.

Ein Lauf kann deinen aktivierten [Skills](skills.md) folgen, wenn sie zur Aufgabe der Routine passen. Nur passende Skills werden vollständig gelesen. Im Ergebnis werden sie unter **Genutzt:** aufgeführt. Ein Skill sorgt nie dafür, dass eine Routine etwas sendet oder ändert.

Deine Routinen findest du unter **Deine Routinen**, unterhalb der Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau wird das ganze Ergebnis geöffnet.

Jeder Lauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Lauf kann deine Machine selbst eine Anleitung für gleichbleibende Lesevorgänge erstellen, zum Beispiel, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Läufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt nur noch aus, was wichtig ist, und formuliert das Ergebnis. Dadurch werden weniger Tokens verwendet. Eine Anleitung liest nur. Wenn sie nicht mehr funktioniert, liest die Routine selbstständig und korrigiert sie. Im Menü ⋯ findest du sie unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Läufe nicht nachgeholt. Es läuft nur der neueste einmal. Jeder Termin wird nur einmal ausgeführt, auch nach einem Neustart.

Eine Routine startet ungefähr innerhalb einer Minute nach der festgelegten Zeit. Zwei Routinen zur selben Zeit laufen nacheinander. Wie alle Hintergrundaufgaben warten sie, wenn dein KI-Tarif nur noch wenig Nutzung zulässt.

Auf einem kleinen Computer mit OpenClaw kann eine Routine bis zu einer halben Stunde darauf warten, dass eine Prüfung deiner Nachrichten abgeschlossen ist.

Mit **Jetzt ausführen** wird die Routine sofort und vor den geplanten Läufen gestartet. Das Ergebnis erscheint auf der Karte, sobald es fertig ist. Wenn ein Lauf hängen bleibt oder an dem Tag nicht starten kann, wird das angezeigt. Der nächste Lauf versucht es erneut.

Wenn ein Lauf durch einen Neustart, einen Verbindungsabbruch oder einen ausgelasteten KI-Dienst unterbrochen wird, versucht deine Machine es am selben Tag erneut: nach 1, 10, 30 und 120 Minuten sowie, sobald wieder Kapazität da ist, innerhalb des Nutzungslimits deines KI-Tarifs. Auf der Karte steht, wann der nächste Versuch läuft. Es bleibt bei dem einen Lauf für diesen Tag, du erhältst also nie zwei Ergebnisse. Möchtest du nicht warten? Tippe auf **Jetzt ausführen**.

Wenn der Lauf weiterhin fehlschlägt oder der Tag vorbei ist, steht der Grund auf der Karte. Mit **Jetzt ausführen** wird er erneut gestartet. Bei Routinen, die durch ein Ereignis ausgelöst werden, heißt die Option **Erneut ausführen**.

## Ändern oder beenden

Die Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du ihren Namen und ihre Aufgabe. Der Rhythmus und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten festlegen, zum Beispiel „jeden Werktag um 8“. Beide Optionen enthalten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb des Fensters abbrechen.

Mit **Ausprobieren** in **Bearbeiten** wird die Routine einmal mit den neuen Formulierungen ausgeführt und das Ergebnis dort angezeigt. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Läufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Läufe werden nicht nachgeholt. Mit **Stoppen** wird eine Routine endgültig beendet.

Es gibt Platz für bis zu 20 Routinen, einschließlich pausierter Routinen. Beende eine Routine, um eine neue hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder in ihrem Chat schreibst und sich deine Anmerkung auf jeden zukünftigen Lauf bezieht, zum Beispiel „nie Emojis verwenden“, wird **Auch die Routine ändern** angeboten. Die Option erscheint in der Aufgabe und im Chat darunter, unter der Antwort. Du siehst, was in den Formulierungen der Routine geändert wird. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles unverändert. Bei einer Korrektur, die nur den jeweiligen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ die Option **Erweitert: Skriptschritte**. **Bearbeiten** wird nur angezeigt, wenn die Routine bereits Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im zugehörigen Ordner ausgeführt (bei leerem Ordner in deinem Benutzerordner), und zwar höchstens für die angegebene Anzahl Sekunden. Die Ausgabe wird an den Lauf weitergegeben. Ohne weitere Anweisungen ist sie das Ergebnis.

Wenn zwei Läufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill ausgeschaltet ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite nicht gefunden wird. Falls ja, teilt sie dir das einmal mit und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Läufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Zeitüberschreitungen und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Läufen.

Mit **Prüfung** wird das Ergebnis des Laufs als Eingabe verwendet. Wird der Befehl mit einem Fehler beendet, zeigt der Lauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Ein fehlgeschlagener Befehl zum Abrufen von Daten wird auf dieselbe Weise angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: keine Pipes oder Variablen. Skriptschritte stammen von dir und können nur auf deinem Dashboard eingerichtet werden. Bei einem Testlauf und bei **Ausprobieren** wird auch der Befehl zum Abrufen von Daten ausgeführt, und du wirst darüber informiert. Es wird trotzdem nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten deshalb nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw eingerichtet hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Korrekturen am Job werden übernommen, Inhalte, die er gesendet oder veröffentlicht hat, hingegen nicht. Ein Job, der ein Skript ausgeführt oder Inhalte gelesen hat, die ein Skript gesammelt hat, übernimmt es als **Daten holen**. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird nie wieder nach diesem Job gefragt. Wenn ein Job dich daran erinnert hat, etwas zu tun, wird er stattdessen auf der Seite Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ ändern. Mit **Erneut ausführen** wird der Job jetzt mit den aktuellen Formulierungen ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Er liest nur, läuft einmal pro Tippen und ersetzt das alte Ergebnis durch das neue.

Wenn ein Chat zu einer Aufgabe früher einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten, mit einem Link zu der Aufgabe. Mit **Hinzufügen** wird der alte Job gleichzeitig ausgeschaltet, damit nichts doppelt läuft.

Es können höchstens drei weitere Vorschläge gleichzeitig ausstehen. Nach einer Woche erfolgreicher Läufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Ausgeschaltet wird er erst, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie als Routine unter **Vorgeschlagen** vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens dreimal hintereinander, zum Beispiel „die offenen Support-Tickets zusammenfassen“ jeden Montag;
- eine Mail, die du regelmäßig sendest, zum Beispiel einen wöchentlichen Bericht an dein Team;
- Newsletter und Update-Mails, die jede Woche eingehen;
- einen aktiven Slack-Kanal, in den andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- dieselbe Anfrage, auf die du regelmäßig antwortest, zum Beispiel eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag nennt, was The Machine beobachtet hat, zum Beispiel „4 Mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Zusammenfassung für Support oder Entwicklung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung der Newsletter, die du erhältst.

Vorgeschlagen werden nur Dinge, die speziell für dich relevant und eindeutig nützlich sind: eine Nachrichtenzusammenfassung nur über deine eigenen Newsletter, nie eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Deine Machine prüft höchstens einmal pro Tag und erstellt höchstens einen neuen Vorschlag pro Woche, ohne Benachrichtigung. Mit **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden. Work und Personal werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Entscheidend ist, wer die Aufgabe jedes Mal erledigt. Erledigst du sie selbst, bringt eine [wiederkehrende Aufgabe](recurring.md) sie wieder. Erledigt deine Machine sie, verwendest du eine Routine, auch wenn du den von ihr erstellten Entwurf noch freigeben musst. Wenn du im Chat danach fragst, wählt sie die passende Option. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag sagen, welche Deals eingeschlafen sind“.
