---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag deine offenen Deals zusammenfassen. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: e1300bc2603b37e8
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Morgen unter der Woche die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe wird sie um 8:00 ausgeführt. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Im Chat danach fragen

Frag einfach im Chat einer Aufgabe, in deinem Chat mit The Machine oder in [Talk](talk-live.md): „können wir das jede Woche wiederholen?“, „behalte das im Blick“, „mach das bis zum 15. Juni jeden ersten Montag“. Die Routine ist sofort aktiv, ohne Testlauf. Im Chat werden ihr Name, der Rhythmus und der nächste Ausführungszeitpunkt angezeigt, außerdem **Öffnen** und **Ändern**.

Eine Routine, die du für eine Aufgabe anfragst, baut darauf auf: Bei jedem Durchlauf liest sie das Ergebnis der Aufgabe und prüft, wem du schon geschrieben hast. So erhält niemand zweimal dieselbe Nachricht. Bei der Aufgabe steht „Wird jeden Mittwoch wiederholt“, auch wenn sie schon erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Durchlauf Nachrichten geschrieben werden müssen, erhältst du bis zu drei davon als eine Aufgabe. Du kannst sie lesen und **Senden**. Nichts wird automatisch verschickt. Ein Ergebnis ohne Nachricht erhältst du als Mitteilung. Findet ein Durchlauf nichts Neues, bleibt er still.

Frag auf dieselbe Weise nach deinen Routinen: „was machst du jede Woche für mich?“, „mach das um 9 Uhr“, „pausiere es“, „führ es jetzt aus“, „wiederhol das nicht mehr“. Wenn eine Antwort besagt, dass etwas geplant ist, stimmt das: The Machine prüft die Antwort anhand deiner Routinen, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch ausgeführt werden, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, nenne dann das Ereignis, setze ein Komma und beschreibe, was zu tun ist: „immer wenn ein Kunde einen Fehler meldet, GitHub nach bereits gemeldeten Fehlern durchsuchen und eine Antwort vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in meine Tabelle eintragen“.

Beim Testlauf wird der **Verlauf getestet**: Aufgelistet werden die Nachrichten der letzten 14 Tage, die die Routine ausgelöst hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die letzten paar Hundert Nachrichten geprüft. Dann erfährst du, wie weit zurück das reicht. Wenn deine Nachrichten erst später beginnen, etwa bei einem neu verbundenen Postfach, wird dir angezeigt, ab wann. Über **Anhand des Verlaufs testen** auf der Routinekarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und das Ereignis statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine anschließend tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis sowie, was gelesen und ausgelassen wurde. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle ihn unter „Lernen“ > „Skills“ mit **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine prüft Mails und Chats, sofern du in deiner Formulierung keinen Dienst („auf Slack“, „per E-Mail“) oder eine Besprechung („eine Besprechungseinladung“) nennst. Nenne eine Adresse oder Domain („alle von acme.com“), um nur diese zu überwachen. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzuschränken.

Sie berücksichtigt nur Nachrichten, die eingehen, nachdem du die Routine hinzugefügt oder fortgesetzt hast. Importierte Nachrichten, was beim ersten Verbinden eines Kontos hereinkommt, deine eigenen Nachrichten und Inhalte von The Machine, etwa ein Entwurf einer Routine, lösen sie nie aus.

Jeder Durchlauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Einfache Prüfungen kommen zuerst: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Stapeln und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in derselben Unterhaltung starten einen Durchlauf. Eine Unterhaltung, die bereits einen gestartet hat, kann 12 Stunden lang keinen weiteren starten. Eine Slack-Direktnachricht zählt als eine Unterhaltung, ein Channel wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, und das kleine Modell liest diese Antwort.

Ein noch laufender Durchlauf bezieht neue Nachrichten aus seiner Unterhaltung mit ein. Gehen gleichzeitig Nachrichten aus mehreren Unterhaltungen ein, erhält jede ihren eigenen Durchlauf, nacheinander.

Auf der Karte steht, wie viele Durchläufe die Routine pro Tag starten darf: bis zu 50, sofern du keine andere Zahl auswählst. Unter „Zeitpunkt ändern“ kannst du bei „Durchläufe pro Tag“ zwischen 20, 50, 100 und „Unbegrenzt“ wählen. Sind alle Durchläufe für den Tag aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort wieder gestartet.

Bei „Unbegrenzt“ gelten weiterhin das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungsbudget. Außerdem gilt das tägliche Nutzungsbudget der einzelnen Routine: Ist es aufgebraucht, wird sie bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung mit „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** berücksichtigt sie wieder neu eingehende Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie wird sofort einmal ausgeführt und danach jeden Morgen um 7:30 (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat). Auf der Karte steht ihre Formulierung wie bei jeder Routine. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Auf einer neuen Machine sind einige dieser Routinen möglicherweise bereits aktiv: Geburtstage, Abos und Testphasen sowie Entdeckungen. Jede wird automatisch aktiviert, sobald es etwas gibt, wofür sie sich eignet: einen Geburtstag, den sie kennt, Abbuchungen in deinen älteren Mails oder etwas zum Nachschlagen und eine KI, die im Web suchen kann.

Auf der Karte steht **The Machine hat das für dich aktiviert**. Die erste Aufgabe enthält **Ausschalten**. Eine Routine, die du schon einmal hattest und pausiert oder beendet hast, wird nicht automatisch wieder aktiviert.

Wenn GitHub oder Stripe verbunden ist, beginnt die Liste mit Beispielen für Routinen, die bei einem Ereignis ausgeführt werden:

- „Immer wenn eine Prüfung auf main in GitHub fehlschlägt, sag mir, was und warum etwas kaputtgegangen ist“
- „Immer wenn eine Stripe-Zahlung fehlschlägt, einen freundlichen Entwurf für eine E-Mail an den Kunden erstellen“

Mit **Hinzufügen** wird zuerst der Verlauf getestet. Tippe dort auf **Hinzufügen**, um die Routine zu übernehmen. Was sie dir mitteilt, steht auf ihrer Karte und in einer Mitteilung. Ein Entwurf wartet in einer Aufgabe auf dich. Das Beispiel verschwindet, sobald eine deiner Routinen diesen Dienst verwendet.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist (mindestens 25 pro Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben eine Zeile mit der Anzahl und einer Beschreibung der geplanten Aktion. Daneben stehen **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn innerhalb einer Woche mindestens 5 Mails manuell als Spam markiert wurden. Mit **Einschalten** wird die Routine wie mit **Hinzufügen** aktiviert. Mit **Nein danke** wird sie nicht erneut angeboten. Das gilt auch für Vorlagen, die du schon einmal hattest.

Mit **Newsletter aufräumen** wird pro Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jeden gibt es die Auswahl **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Liste verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-E-Mail von deiner Adresse. Andernfalls meldet The Machine dich auf der Seite der Liste in ihrem eigenen Browser ab. Bei Anmeldungen, Captchas oder Auswahlmöglichkeiten auf der Seite musst du selbst handeln. In der Zeile steht, warum, und es gibt die Schaltfläche **Abmeldeseite öffnen**.

Wenn du nur keine Aufgaben mehr von einer Liste möchtest, die Mails aber behalten willst, sag im Chat zu einem Newsletter daraus: „Für diese Liste müssen keine Aufgaben erstellt werden.“

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden der Person zugeordnet, die sie geschrieben hat. Du wirst dabei nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird pro Bereich eine Aufgabe mit Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Prüfung läuft jede Stunde, der Spam ist also meist schon da, wenn du nachsiehst. Neue Spam-Mails werden der noch offenen Aufgabe hinzugefügt.

Bei einer schreibgeschützten Gmail-Verbindung, wie auf einer gehosteten Machine, lassen sich Mails nicht in den Spam-Ordner verschieben. **Spam** bietet dort einen Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, steht in der Vorlage **Mail verbinden** statt **Hinzufügen**.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden der Person zugeordnet, die sie geschrieben hat, nicht der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht erneut abgefragt. Wenn eine Mail von einem Absender, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach eingeht, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

Mit **Spam** wird nur diese E-Mail verschoben, niemals der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen außerdem dabei, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du die Auswahl in der Aufgabe bestätigst oder in [Talk](talk-live.md) mit Ja antwortest. Tippe auf einen Absender, um zuerst die E-Mail zu lesen. Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen. So erfährt der Absender nicht, dass du die Mail geöffnet hast.

Absender, zu denen du eine Entscheidung getroffen hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Mitteilung aus.

Sobald du für alle Absender eine Entscheidung getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist, und die Schaltfläche **Als erledigt markieren** wird angezeigt.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wenigen Newsletter-Artikel ausgewählt, die deine Zeit wert sind, und in einer Aufgabe gesammelt. Bei jedem steht in einem Satz, warum er für dich relevant ist. Tippe darauf, um die E-Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, niemals Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Gibt es nichts Besonderes, wird keine Aufgabe erstellt.

Die Auswahl lernt aus dem, was du öffnest, markierst oder ungelesen archivierst, sowie aus **Mehr davon** und **Weniger davon** bei jedem Artikel. Die Themen, nach denen sie sucht, stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die noch offene. Es wird nie eine Mitteilung gesendet.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierung änderst, wird sie wie jede andere Routine anhand deiner Formulierung ausgeführt.

Mit **Geburtstage** wird für jeden engen Kontakt, dessen Geburtstag heute ist, eine Aufgabe erstellt. Dazu gehören Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person gibt es einen kurzen Gruß als Entwurf, und zwar dort, wo ihr gewöhnlich miteinander sprecht, zum Beispiel in ihrem WhatsApp-Chat oder eurem E-Mail-Thread. Der Gruß ist in ihrer Sprache. Er wird erst verschickt, wenn du ihn sendest. An Tagen ohne Geburtstage gibt es keine Aufgabe.

Geburtstage stammen aus deinen Kalendern (Geburtstagsereignisse und der Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie der Geburtstagskalender von Outlook), aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch kein Geburtstag gespeichert ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und wie du welche hinzufügen kannst.

Mit **Geburtstage aus Facebook importieren** wird eine Aufgabe angeboten, sobald „Geburtstage“ aktiviert ist. Sie liest die Geburtstagsseite von Facebook. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde. Es wird angezeigt, wie viele Geburtstage gefunden wurden und bei welchen Personen im Graph Vor- und Nachname übereinstimmen. Namen, die mehreren Personen zugeordnet werden können, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den jeweiligen Profilseiten gespeichert. Außerdem wird das Facebook-Profilbild einer Person gespeichert, wenn sie noch keines hat. Ein Geburtstag oder Bild, das du dort selbst einträgst, bleibt erhalten. Ein bereits vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Der Import wird nicht automatisch wiederholt. Tippe dazu in der Aufgabe auf **Erneut importieren**. Der Browser muss bei Facebook angemeldet sein. Wenn das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch gelesen. The Machine meldet dich nie selbst an.

Freunde, die niemandem in deinem Graph zugeordnet werden können, werden mit einigen Namen aufgelistet. Mit **Alle als private Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag gespeichert. Sie wird nie mit einer Work Fleet geteilt. Übersprungen werden Namen, die bereits eine Person im Graph trägt, oder die jemand trug, den du dauerhaft gelöscht hast. Geburtstagserinnerungen erhältst du weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nachdem du auf **Erneut importieren** getippt hast.

**Abos und Testphasen** durchsucht einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen und fasst deine Abos in einer Aufgabe zusammen. Dort stehen die Kosten, die nächste Abbuchung sowie ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen die Erkennung sicher ist. Wird nichts gefunden, gibt es keine Aufgabe.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wirst du nicht erneut gefragt, sofern sich der Preis nicht ändert. Mit **Kündigen** erhältst du einen Link zur Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Er wird erst versendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft, ob eine Testphase oder Verlängerung innerhalb der nächsten 7 Tage abgerechnet wird. Dann wird eine Aufgabe erstellt.

Wenn die Kündigung auf der Website des Anbieters erledigt werden soll, zum Beispiel durch einen Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Damit gibst du dein Einverständnis: The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

Mit **In Kontakt bleiben** wirst du hin und wieder daran erinnert, dich bei nahestehenden Personen zu melden, aber nur, wenn es einen echten Grund gibt. Auf der Karte kannst du die Personen aus einer kurzen Liste von Kontakten auswählen, mit denen du über Monate hinweg regelmäßig und beidseitig schreibst. Tippe auf **Jemand anderes**, um eine weitere Person in deinem Graph nach Namen oder Adresse zu suchen. Mit der Eingabetaste wird der oberste Treffer hinzugefügt, mit Esc die Suche geschlossen. Arbeitskontakte und Kollegen werden nicht angezeigt. Mit × kannst du jemanden entfernen.

Eine Erinnerung erhältst du nur, wenn dein letzter Kontakt deutlich länger zurückliegt als üblich und es etwas Bestimmtes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Neuigkeiten mit einem Datum in der Zukunft, etwa ein Umzug im nächsten Monat, werden kurz nach diesem Tag zusammen mit den neuesten Nachrichten erneut geprüft. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf erstellt, und zwar dort, wo ihr gewöhnlich miteinander sprecht. Der Entwurf ist in ihrer Sprache und wird erst verschickt, wenn du ihn sendest. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen gesendet, höchstens eine pro Person und Monat. Personen, mit denen du kürzlich gesprochen hast, erhalten keine. Mit **Nicht nötig** wartest du bei dieser Person länger, bevor du erneut erinnert wirst. Jedes Mal verlängert sich der Abstand.

Es wird nie eine Mitteilung gesendet. Die Routine bleibt im Bereich Personal: Sie wird nie mit einer Work Fleet geteilt, baut nie auf Arbeit auf (also auf Informationen in deinen Work-Konten oder Versprechen und Fakten zur Arbeit) und erstellt Entwürfe außerhalb der Arbeit, wenn es dort eine Unterhaltung gibt.

**Gebrauchte Fundstücke** überwacht eine Suche auf einer Secondhand-Seite wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisseite und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du in eigenen Worten Filter ergänzen, etwa „unter 300, höchstens 30 km entfernt, kein ‚als Ersatzteil‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach noch unbekannten Angeboten. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand sowie anhand von Bewertungen, Punktzahl und Alter des Kontos den Verkäufer. Gute Angebote werden in einer Aufgabe zusammengefasst. Zu jedem gehören Foto, Titel, Preis und eine kurze Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Angebote oben hinzugefügt, die Anzahl wird erhöht und du erhältst erneut eine Mitteilung, denn gute Angebote sind schnell weg. Markierst du die Aufgabe als erledigt, beginnt das nächste Angebot eine neue. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine geht sparsam und vorsichtig vor: einmaliges Lesen der Suche pro Durchlauf, höchstens 6 geöffnete Angebote mit Pausen dazwischen und höchstens 40 geprüfte Angebote pro Tag über alle deine Suchen hinweg. Jede Prüfung besteht aus einer kurzen Frage an deine KI und einem Foto. Beim ersten Durchlauf werden die neuesten Angebote geprüft und die übrigen als gesehen vermerkt. Spätere Durchläufe enthalten nur Neues.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Lesen verhindert, steht das in einer Aufgabe. Mit **Öffnen** kannst du die Seite im Browser von The Machine aufrufen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut gelesen. The Machine meldet dich nie an und löst keine Prüfungen für dich. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder andere Filter eingeben. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus einstellen, etwa „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein Artikel wahrscheinlich wieder fällig ist, wird eine Aufgabe erstellt. Sie enthält den Artikel, den Shop, den letzten Preis und den letzten Kaufzeitpunkt.

Mit **Im Geschäft zur Kasse gehen** wird der [Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine den Treffer bestätigen kann. Andernfalls öffnet sie die Seite des Artikels. Prüfe deine Bestellung und bezahle auf der Website des Shops. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Ein einmaliger Kauf oder eine ungewöhnlich lange Pause löst keine Aufgabe aus. Vorerst werden nur Shops unterstützt, die Shopify verwenden. Deine KI liest nur neue Bestellmails dieser Shops, mit einer kurzen Frage pro Durchlauf. Diese Aufgaben lösen nie eine Mitteilung aus. Sobald du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Zusammenhängen, die erst sichtbar werden, wenn einzelne Threads gemeinsam betrachtet werden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die Nachrichten, die sie miteinander verknüpft, und enthält einen Entwurf oder einen fertigen Plan. Arbeit und Personal werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn das Thema schon in einer Aufgabe vorkommt, wird keine Aufgabe erstellt. Einmal verknüpfte Threads werden nicht erneut verbunden. Wenn es in einer Woche nichts Eindeutiges gibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut. So werden deiner KI pro Woche nur ein paar kurze Fragen gestellt. Mit **Jetzt ausführen** wird die Prüfung sofort gestartet. Unter **Bearbeiten** kannst du mit **Ausprobieren** sehen, welche Aufgaben erstellt würden, ohne tatsächlich welche zu erstellen.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren, in deinen Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und mehr) und auch untereinander. Eine WhatsApp-Nachricht kann zum Beispiel ändern, was eine E-Mail vor Monaten ausgesagt hat. Arbeit und Personal werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar: Sie erscheint nur bei Vorlagen auf Machines, für die sie aktiviert wurde.

Ein von dir veröffentlichtes Feature könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung auf einer Annahme beruhen, die nicht mehr stimmt.

In einer Aufgabe steht klar, was sich geändert hat und womit es verglichen wurde, zum Beispiel „Acme sagt jetzt, dass der Export verfügbar ist; in der Mail vom März stand, er fehle“ oder „deine WhatsApp-Nachricht vom März“. Dazu gehören beide Nachrichten und ein Entwurf oder Vergleich.

Nichts wird automatisch verschickt. Regelmäßige Rückfragen, Jahrestage, Newsletter und Nachrichten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** schließt du den früheren Thread aus, auch wenn eine weitere Aktualisierung eingeht. Es wird nur eine Stichprobe geprüft, mit höchstens vier Aufgaben pro Woche. Ein passender Zusammenhang kann daher übersehen werden. Mit **Stoppen** beendest du die Prüfungen.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die deine Arbeit verändern könnten: einem Fördergeld oder einer Frist, die zu deiner Arbeit passt, einer Regel, die sich auf ein Projekt auswirkt, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Suche stützt sich auf deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Interessen an Zusammenfassungen. Häufig wird nichts gefunden, dann gibt es keine Aufgabe.

Arbeit und Personal werden getrennt betrachtet. Jede Entdeckung erscheint dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird innerhalb einer Woche nie zweimal gesucht und dieselbe Seite nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Entdeckungen zum selben Thema beenden die Suche danach. Mit **Ausführen** wird eine Entdeckung nur gelesen und ein Entwurf erstellt. Für eine Anmeldung oder das Senden brauchst du deine Zustimmung.

An die Suche werden nur einfache englische Wörter, Wörter aus deinen Themen der Zusammenfassung sowie dieses oder das nächste Jahr übermittelt, etwa „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Änderungen an der Formulierung beeinflussen, wonach gesucht wird. Die Routine wird weiterhin mit eigenem Code ausgeführt. Die Formulierung ändert nie, was eine Suche übermitteln darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet: über deine Anmeldung bei ChatGPT oder Claude oder über einen Suchanbieter, den du in OpenClaw eingerichtet hast, sofern du einen hast. Jeder Durchlauf hat ein Limit für Suchanfragen und KI-Nutzung und endet, sobald das Limit erreicht ist.

Eine integrierte KI und ein API-Schlüssel können nicht danach suchen. Dann wird nichts nachgeschlagen und keine KI verwendet. Im Ergebnis steht, wie du die Suche aktivieren kannst.

Solange eine Routine aus einer Vorlage die Formulierung der Vorlage verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. „Spam aufräumen“ listet zuerst neue Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. „In Kontakt bleiben“ fragt nur nach den ein oder zwei ausgewählten Personen. Ein neuer Name ändert daran nichts. Sobald du die Formulierung änderst, läuft die Routine wie jede andere anhand deiner Formulierung.

„Newsletter aufräumen“ und „Spam aufräumen“ enden weiterhin mit derselben Aufgabe und einer Auswahl für jede Mail. Eine bearbeitete Routine für Geburtstage gibt ihr Ergebnis und höchstens einen Entwurf aus, keine Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** wird die ursprüngliche Formulierung wiederhergestellt.

## Was eine Routine macht

Zum geplanten Zeitpunkt liest deine Machine, was sie braucht, etwa deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Für jedes Ergebnis steht **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, gilt als fehlgeschlagen, nicht als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden oder beantworten keine Nachrichten, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder einer Suche gefunden haben, sowie einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine Adresse, die erstellt wurde, um gelesene Inhalte zu übermitteln. Nur eine Vorlage kann Mails ändern, und auch dann nur, was du in der Aufgabe bestätigst.

Endet eine Routine mit einem Beitrag oder einer Nachricht, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, etwa **Würde auf X posten:**. Nach einem echten Durchlauf erhältst du dafür eine Aufgabe, die du bestätigen kannst. Bei einem Testlauf wird der Entwurf nur angezeigt.

Der Name sagt, worum es geht und wohin der Inhalt soll. Mit **Aus deiner Routine** darunter wird die Routine geöffnet. Die Schaltfläche benennt den Schritt, etwa **Beitrag vorbereiten**. Damit wird der Beitrag nur vorbereitet, nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die passende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus der Inhalt verschickt wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Sie muss daher nicht verschoben werden.

Ein Durchlauf kann deinen aktivierten [Skills](skills.md) folgen. Welche verwendet werden, hängt von der Aufgabe der Routine ab. Nur passende Skills werden vollständig gelesen. Das Ergebnis nennt sie unter **Verwendet:**. Ein Skill lässt eine Routine nie etwas senden oder ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb etwaiger Vorschläge. Lange Ergebnisse werden als kurze Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen darauf wird das ganze Ergebnis geöffnet.

Jeder Durchlauf kennt das letzte Ergebnis und kann deshalb sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für immer gleich ablaufende Lesevorgänge schreiben, etwa welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen wird das Rezept zuerst mit einfachem Code ausgeführt. Die KI wählt nur noch aus, was wichtig ist, und formuliert es. So werden weniger Tokens verbraucht. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbst und behebt den Fehler. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

War deine Machine ausgeschaltet oder beschäftigt, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste wird einmal ausgeführt. Jeder Tag wird genau einmal ausgeführt, auch nach einem Neustart.

Eine Routine startet ungefähr innerhalb einer Minute nach dem geplanten Zeitpunkt. Zwei gleichzeitig geplante Routinen werden nacheinander ausgeführt. Wie alle Hintergrundaufgaben warten sie, wenn dein KI-Tarif nur noch wenig Nutzung zulässt.

Auf einem kleinen Computer mit OpenClaw kann eine Routine bis zu einer halben Stunde darauf warten, dass die Prüfung deiner Nachrichten abgeschlossen ist.

Mit **Jetzt ausführen** wird die Routine sofort und vor geplanten Durchläufen gestartet. Sobald das Ergebnis bereit ist, steht es auf der Karte. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt und beim nächsten Durchlauf erneut versucht.

Wird ein Durchlauf durch einen Neustart, eine unterbrochene Verbindung oder einen überlasteten KI-Dienst beendet, versucht deine Machine es am selben Tag erneut: nach 1, 10, 30 und 120 Minuten sowie dann, wenn im KI-Tarif wieder Kapazität verfügbar ist. Auf der Karte steht, wann. Es bleibt der eine Durchlauf für diesen Tag, sodass du nie zwei Ergebnisse erhältst. Du möchtest nicht warten? Tippe auf **Jetzt ausführen**.

Klappt es weiterhin nicht oder ist der Tag vorbei, steht der Grund auf der Karte. Mit **Jetzt ausführen** (bei einer Routine, die auf Ereignisse reagiert: **Erneut ausführen**) kannst du sie noch einmal starten.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Ausführungszeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Über **Zeitpunkt ändern** kannst du in eigenen Worten einen neuen Rhythmus festlegen, etwa „jeden Wochentag um 8“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb abbrechen.

Unter **Bearbeiten** kannst du mit **Ausprobieren** die neue Formulierung einmal ausführen und das Ergebnis dort anzeigen lassen. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden Durchläufe angehalten, bis du auf der Karte **Fortsetzen** wählst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden danach nicht nachgeholt. Mit **Stoppen** wird eine Routine endgültig beendet.

Es können bis zu 20 Routinen angelegt werden, einschließlich pausierter Routinen. Beende eine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** verwendest oder in ihrem Chat schreibst und deine Notiz für jeden Durchlauf gelten soll, etwa „nie Emojis verwenden“, bietet dir die Aufgabe **Auch die Routine ändern** an. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Dir wird gezeigt, was sich an der Formulierung der Routine ändert. Geändert wird sie erst, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Für eine Änderung nur an diesem Entwurf wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst keine Skripte: Beschreibe in deinen eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn eine Routine Skriptschritte enthält. **Daten holen** führt zuerst einen Befehl aus, höchstens für die angegebene Anzahl von Sekunden und in dessen Ordner. Ist kein Ordner angegeben, wird dein Home-Ordner verwendet. Die Ausgabe wird an den Durchlauf zur weiteren Verarbeitung übergeben. Ohne zusätzliche Anweisungen ist die Ausgabe das Ergebnis.

Schlagen zwei Durchläufe auf dieselbe Weise fehl, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite nicht gefunden wird. Wenn ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei Fehlversuchen.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe weitergegeben. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird auf dieselbe Weise angezeigt.

Ein Befehl besteht aus einer einzelnen Zeile und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur in deinem Dashboard festgelegt. Bei einem Testlauf und bei **Ausprobieren** wird auch der Befehl unter „Daten holen“ ausgeführt, und du wirst darüber informiert. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Ein Skriptschritt sollte daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du zuvor geplante Jobs in OpenClaw eingerichtet hast, liest deine Machine sie, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Deine Änderungen am Job bleiben erhalten, Inhalte, die er gesendet oder veröffentlicht hat, werden ausgelassen. Ein Job, der ein Skript ausgeführt oder die Ergebnisse eines Skriptjobs gelesen hat, übernimmt es als Schritt unter „Daten holen“. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird nicht erneut nach diesem Job gefragt. Ein Job, der dich an etwas erinnert hat, wird stattdessen unter „Aufgaben“ als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede andere Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen. Mit **Erneut ausführen** wird der Job mit der aktuellen Formulierung sofort gestartet, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Er liest nur, wird pro Tippen einmal ausgeführt und ersetzt das alte Ergebnis durch das neue.

Wenn ein Chat zu einer Aufgabe früher einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten und enthält einen Link zu der Aufgabe. Mit **Hinzufügen** wird der alte Job gleichzeitig deaktiviert. So läuft nichts doppelt.

Es können höchstens drei weitere Vorschläge gleichzeitig offen sein. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Anhand deiner Aktivitäten

Deine Machine erkennt auch wiederkehrende Aufgaben und schlägt sie unter **Vorgeschlagen** als Routinen vor, auch ohne OpenClaw. Sie sucht nach Folgendem:

- derselben Anfrage, die mindestens dreimal hintereinander gestellt wurde, etwa „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer regelmäßig versendeten Mail, etwa einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche eingehen;
- einem stark genutzten Slack-Channel, in den andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, etwa einer monatlichen Freigabe für dieselbe Person.

Bei jedem Vorschlag steht, was erkannt wurde, zum Beispiel „4 Mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Der Vorschlag wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk etwa an eine Team-Rückschau, eine kurze Zusammenfassung vor einem wöchentlichen Anruf, eine Support- oder Dev-Zusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Es werden nur Vorschläge gemacht, die auf dich zugeschnitten und eindeutig nützlich sind: Eine Nachrichtenzusammenfassung bezieht sich nur auf deine eigenen Newsletter, nie auf Nachrichten allgemein. Wenn nichts passt, wird nichts vorgeschlagen.

Die Routine prüft höchstens einmal am Tag und macht höchstens einen neuen Vorschlag pro Woche. Eine Mitteilung wird nicht gesendet. Mit **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben beim Konto, von dem aus sie gesendet wurden. Work und Personal werden nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Entscheidend ist, wer die Arbeit jedes Mal erledigt. Du selbst: Eine [wiederkehrende Aufgabe](recurring.md) wird erneut angezeigt. Deine Machine: eine Routine, auch wenn du ihren Entwurf noch bestätigen musst. Wenn du im Chat danach fragst, wird die passende Option ausgewählt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals nicht mehr weitergehen“.
