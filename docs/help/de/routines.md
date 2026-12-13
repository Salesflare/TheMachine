---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a4464241bbed8708
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die E-Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Probelauf ausgeführt. So siehst du das Ergebnis, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch ausgeführt werden, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, nenne dann das Ereignis, setze ein Komma und beschreibe, was getan werden soll: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, zu meinem Tabellenblatt hinzufügen“.

Der Probelauf ist ein **Anhand des Verlaufs testen**: Er listet die Nachrichten der vergangenen 14 Tage auf, die die Routine ausgelöst hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft die Routine die neuesten paar Hundert Nachrichten und gibt an, wie weit sie dabei zurückgekommen ist. Wenn deine Nachrichten erst später beginnen, etwa weil ein Postfach neu verbunden wurde, gibt sie an, ab wann sie reichen. Über **Anhand des Verlaufs testen** auf der Routinekarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Rhythmus.

Die Routine berücksichtigt E-Mails und Chats, sofern du in deiner Formulierung keinen Dienst nennst („auf Slack“, „per E-Mail“) oder keine Besprechungen erwähnst („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („jemand von acme.com“), damit nur diese berücksichtigt werden. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen der Routine eingehen. Importierter Verlauf wird nie berücksichtigt. Das gilt auch für Nachrichten, die beim ersten Verbinden eines Kontos eingehen, für deine eigenen Nachrichten und für alles, was The Machine erstellt hat, etwa den Entwurf einer Routine.

Jeder Durchlauf bleibt in dem Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur die Nachrichten aus diesem Bereich und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Gruppen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einem Gespräch lösen einen Durchlauf aus. Ein Gespräch, das bereits einen Durchlauf ausgelöst hat, kann 12 Stunden lang keinen weiteren auslösen. Eine Direktnachricht auf Slack zählt als ein Gespräch, ein Kanal wird nach Threads ausgewertet. Eine neue Antwort eines Kunden in einem Intercom-Gespräch zählt als neue Nachricht, und das kleine Modell liest diese Antwort. Wenn ein Durchlauf noch läuft, werden die neuen Nachrichten darin berücksichtigt.

Auf der Karte steht, wie viele Durchläufe pro Tag gestartet werden: bis zu 50, sofern du keine andere Zahl auswählst. Unter „Zeitpunkt ändern“ findest du „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sind alle Durchläufe für den Tag aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten unberücksichtigt geblieben sind. Mit einem höheren Limit wird die Routine sofort fortgesetzt.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem gilt für jede Routine ein eigenes tägliches Nutzungslimit. Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung mit „immer wenn …“. **Pausieren** stoppt die Prüfung. Nach **Fortsetzen** werden wieder neue eingehende Nachrichten berücksichtigt.

## Vorlagen

Unter **Vorlagen** am Ende von Routinen kannst du mit **Hinzufügen** eine fertige Routine einschalten. Sie wird sofort einmal und danach jeden Morgen um 7:30 Uhr ausgeführt. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden und Entdeckungen einmal pro Woche, Abos und Testphasen einmal im Monat. Auf der Karte steht ihre Formulierung wie bei jeder Routine. Mit **Bearbeiten** kannst du die Formulierung oder den Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist (mindestens 25 in einer Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben eine Zeile mit der Anzahl und einer Beschreibung der Aktion. Dazu gibt es **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf die gleiche Weise angeboten, wenn du in einer Woche mindestens 5 E-Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Vorlage hinzugefügt, wie mit **Hinzufügen** hier. Wenn du **Nein danke** auswählst, wird sie nicht erneut angeboten. Das gilt auch für Vorlagen, die du zuvor schon einmal hattest.

Mit **Newsletter aufräumen** wird für jeden Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Bei **Abmelden** wird der Ein-Klick-Link des Newsletters oder, wenn das Senden aktiviert ist, eine Abmelde-E-Mail von deiner Adresse verwendet. Andernfalls meldet The Machine dich über die Seite des Newsletters in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, liegt das bei dir. In der Zeile steht der Grund, und du kannst **Abmeldeseite öffnen** auswählen.

Du möchtest keine Aufgaben aus einer Liste, aber ihre E-Mails behalten? Schreib im Chat zu einem Newsletter aus der Liste: „Aus dieser Liste muss nichts zu einer Aufgabe werden“.

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. E-Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit E-Mails unbekannter Absender erstellt, die wie Spam aussehen. Bei jeder kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass der Spam in der Regel schon erkannt wird, wenn du nachsiehst. Neuer Spam wird zur selben Aufgabe hinzugefügt, solange sie noch offen ist.

Wenn Gmail nur lesend verbunden ist, wie bei einer gehosteten Machine, kann The Machine E-Mails nicht in den Spam verschieben. Dort enthält **Spam** einen Link, über den du die Nachricht in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein E-Mail-Konto verbunden ist, steht in der Vorlage **Mail verbinden** statt **Hinzufügen**.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Gespräch, wenn du selbst in dem Thread geschrieben hast. E-Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden dem Absender zugeordnet, nicht der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht erneut abgefragt. Wenn eine Person, die du in der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach durchkommt, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Eine Berührung genügt zur Bestätigung.

**Spam** verschiebt nur diese E-Mail, nie den Rest des Gesprächs. E-Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. E-Mails, die du selbst in den Spam verschoben hast, helfen der Routine ebenfalls dabei, ähnliche E-Mails zu erkennen.

Nichts ändert sich, bevor du es in der Aufgabe bestätigst oder im Chat mit [The Machine sprechen](talk-live.md) zustimmst. Tippe auf einen Absender, um die E-Mail zuerst zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während die Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass du die E-Mail geöffnet hast.

Absender, zu denen du eine Entscheidung getroffen hast, werden nicht erneut abgefragt. An einem Tag ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du zu allen Absendern eine Entscheidung getroffen hast, ist die Aufgabe abgeschlossen und **Als erledigt markieren** erscheint darauf.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wenigen Newsletter-Artikel ausgewählt, die deine Zeit wert sind, und in einer Aufgabe zusammengefasst. Bei jedem steht in einem Satz, warum er für dich wichtig ist. Tippe darauf, um die E-Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, nie E-Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene E-Mails werden ebenfalls ausgelassen. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, markierst oder ungelesen archivierst, und anhand von **Mehr davon** und **Weniger davon** bei den einzelnen Empfehlungen. Die Themen, nach denen sie sucht, stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene Themen hinzufügen. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie sendet nie eine Benachrichtigung.

Die Routine liest nur den Absender, den Betreff und den Anfang jedes neuen Newsletters. Dann stellt sie deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierung änderst, läuft sie wie jede andere Routine mit deiner Formulierung.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt: für Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person wird eine kurze Glückwunschnachricht in der Sprache der Person dort vorbereitet, wo du üblicherweise mit ihr sprichst, zum Beispiel im WhatsApp-Chat oder im E-Mail-Verlauf. Sie wird erst gesendet, wenn du sie abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Geburtstagsereignisse und der Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie der Geburtstagskalender von Outlook), aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgendwo ein Geburtstag gespeichert ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

Mit **Geburtstage aus Facebook importieren** kannst du, sobald „Geburtstage“ aktiviert ist, eine Aufgabe erstellen lassen, die die Geburtstagsseite von Facebook ausliest. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jedes Freundes aus. Sie zeigt an, wie viele Geburtstage sie gefunden hat und welche Personen anhand ihres Vor- und Nachnamens mit Personen in deinem Graph übereinstimmen. Wenn mehrere Personen denselben Namen haben, wird der Eintrag übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der einzelnen Personen übernommen. Dazu gehört auch das Facebook-Profilbild einer Person, für die noch kein Foto vorhanden ist. Ein Geburtstag oder Foto, das du dort einträgst, bleibt bestehen. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Ein erneuter Import erfolgt nicht automatisch. Tippe dafür in der Aufgabe auf **Erneut importieren**. Im Browser musst du bei Facebook angemeldet sein. Wenn du es nicht bist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nie selbst an.

Freunde, die niemand in deinem Graph kennt, werden mit einigen Namen gezählt. Mit **Als persönliche Kontakte hinzufügen …** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Jeder Kontakt erhält einen Namen und Geburtstag. Die Kontakte werden nie für einen Work Fleet freigegeben. Ein Name, den jemand in deinem Graph bereits hat oder den eine dauerhaft gelöschte Person hatte, wird übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nach **Erneut importieren**.

Mit **Abos und Testphasen** werden einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen gelesen und deine Abos in einer Aufgabe zusammengefasst. Zu jedem Abo steht, was es kostet, wann die nächste Abbuchung ansteht und ob eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen** aus. Bei einem Abo, das du behalten möchtest, wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** wird die Kündigungsseite geöffnet oder ein Entwurf mit der Bitte um Kündigung erstellt. Er wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft. Wenn eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird, wird eine Aufgabe erstellt.

Wenn du möchtest, dass die Kündigung auf der Website erledigt wird, etwa der Wechsel zu einem kostenlosen Tarif, bitte im Chat der Aufgabe darum. Deine Bitte gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

Mit **In Kontakt bleiben** wirst du hin und wieder daran erinnert, dich bei einer Person zu melden, die dir nahesteht, aber nur, wenn es einen konkreten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du selbst über Monate hinweg regelmäßig hin- und herschreibst. Oder tippe auf **Jemand anderes**, um im Graph nach einer anderen Person anhand ihres Namens oder ihrer Adresse zu suchen. Mit der Eingabetaste fügst du den besten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne eine Person mit ×.

Eine Erinnerung erscheint nur, wenn du viel länger als üblich nicht mit der Person gesprochen hast und es einen konkreten Gesprächsanlass gibt: Neuigkeiten, die sie mitgeteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird kurz nach diesem Datum erneut nachgesehen, einschließlich der neuesten Nachrichten. Die Aufgabe enthält den Grund und einen kurzen Nachrichtenentwurf in der Sprache der Person. Der Entwurf wird dort vorbereitet, wo du üblicherweise mit ihr sprichst. Er wird erst gesendet, wenn du ihn abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Es gibt höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. An Personen, mit denen du kürzlich gesprochen hast, wird keine Erinnerung gesendet. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine bei dieser Person länger. Bei jeder weiteren Auswahl wartet sie noch länger.

Die Routine sendet nie eine Benachrichtigung und bleibt privat: Sie wird nie für einen Work Fleet freigegeben, bezieht sich nie auf die Arbeit (also auf Inhalte deiner Work-Konten oder auf ein Versprechen oder einen Fakt zur Arbeit) und erstellt Entwürfe in einem privaten Gespräch, sofern es eines gibt.

Mit **Gebrauchte Fundstücke** kannst du eine Suche auf einer Gebrauchtwaren-Website beobachten lassen, etwa Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten ergänzen, zum Beispiel „unter 300, höchstens 30 km entfernt, nichts mit ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand sowie anhand der Bewertungen, der Sternebewertung und des Alters des Kontos den Verkäufer. Gute Angebote erscheinen gesammelt in einer Aufgabe. Zu jedem gehören Foto, Titel, Preis und eine kurze Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl wird aktualisiert und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, um beim nächsten Fundstück eine neue Aufgabe zu erhalten. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine bleibt zurückhaltend und günstig: Pro Durchlauf wird die Suche einmal gelesen und höchstens 6 Angebote werden geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Angebote am Tag geprüft. Bei jeder Prüfung stellt die Routine deiner KI eine kurze Frage zu einem Foto. Beim ersten Durchlauf werden die neuesten Angebote geprüft und die übrigen als bereits gesehen markiert. Spätere Durchläufe zeigen daher nur neue Angebote.

Wenn die Website dich auffordert, dich anzumelden, eine Roboterprüfung zeigt oder das Auslesen verhindert, steht dies in einer Aufgabe. Tippe auf **Öffnen**, um die Seite im Browser von The Machine anzusehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Suche erneut gelesen. The Machine meldet dich nie selbst an und löst keine Prüfungen für dich. Sie kontaktiert auch keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder Filter eingeben. Mit **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

Mit **Nachbestellungen** werden Bestellbestätigungen aus Online-Shops in deinen E-Mails gelesen. Die Routine erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich wieder an der Zeit ist, wird eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** wird [der Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, sofern The Machine die Übereinstimmung bestätigen kann. Andernfalls öffnet sie dort die Artikelseite. Überprüfe deine Bestellung und bezahle auf der Website des Shops. The Machine kauft nie etwas für dich.

Dafür braucht die Routine mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Bei einem einmaligen Kauf oder einer ungewöhnlich langen Pause wird keine Aufgabe erstellt. Im Moment werden Shops unterstützt, die Shopify verwenden. Deine KI liest nur neue Bestell-E-Mails aus diesen Shops. Pro Durchlauf stellt sie eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Mit **Punkte verbinden** werden einmal pro Woche deine aktuellen Threads nebeneinander gelesen. Die Routine sucht nach Zusammenhängen, die erst beim Zusammenspiel verschiedener Threads sichtbar werden. Zum Beispiel melden drei Kunden denselben Fehler und ein anderer Thread enthält die Lösung, oder ein Familientermin fällt mit einer Buchung zusammen.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede enthält die zusammengeführten Nachrichten sowie einen Entwurf oder einen fertigen Plan. Arbeit und private Inhalte werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine neue Aufgabe erstellt. Threads, die bereits einmal zusammengeführt wurden, werden nicht erneut zusammengeführt. Wenn es eine Woche lang nichts Eindeutiges gibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen, danach nur noch, wenn eine neue Nachricht eingeht. So fallen deiner KI pro Woche nur ein paar kurze Fragen an. Mit **Jetzt ausführen** wird die Routine sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt, was sie erstellen würde, ohne Aufgaben anzulegen.

Mit **Entdeckungen** wird einmal pro Woche im Web nach Neuigkeiten gesucht, die deine Arbeit beeinflussen könnten: etwa nach einer Förderung oder Frist, die zu deiner Arbeit passt, einer Regelung, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Routine berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, was sie über dich gelernt hat und die Themen deiner Zusammenfassung. Oft wird nichts gefunden. Dann gibt es keine Aufgabe.

Arbeit und private Inhalte werden getrennt betrachtet. Jeder Fund erscheint dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen. Innerhalb einer Woche wird nie zweimal nach derselben Sache gesucht und dieselbe Seite wird dir nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche beeinflussen. Zwei Funde zum selben Thema unterbinden weitere. **Ausführen** bei einem Fund führt nur zu einer Suche und einem Entwurf. Für eine Anmeldung oder das Senden ist deine Zustimmung nötig.

Bei einer Suche werden nur einfache englische Wörter, Begriffe aus den Themen deiner Zusammenfassung und dieses oder das nächste Jahr übermittelt, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Wenn du die Formulierung änderst, beeinflusst das, wonach gesucht wird. Die Routine läuft aber weiterhin mit eigenem Code. Die Formulierung ändert nie, was eine Suche übermitteln darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Wenn es erreicht ist, wird der Durchlauf beendet.

Solange die Routine einer Vorlage die ursprüngliche Formulierung verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. „Spam aufräumen“ listet zum Beispiel zuerst mit Code neue E-Mails unbekannter Absender auf und stellt deiner KI nur dann eine kurze Frage, wenn es welche gibt. „In Kontakt bleiben“ fragt nur nach den ein oder zwei ausgewählten Personen. Ein neuer Name ändert daran nichts. Sobald du die Formulierung änderst, läuft die Routine wie jede andere mit deiner Formulierung.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl pro E-Mail. Eine bearbeitete Routine „Geburtstage“ zeigt ihr Ergebnis und höchstens einen Entwurf, nicht für jede Person eine eigene Aufgabe. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprüngliche Formulierung wieder her.

## Was eine Routine tut

Zum festgelegten Zeitpunkt liest deine Machine, was sie benötigt, etwa deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite Routinen an. Für jedes Ergebnis steht **Bereit**, **Nichts Neues** mit einer Begründung oder **Hat nicht geklappt** mit einer Begründung. Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder einer Suche gefunden haben, sowie einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine Adresse, die eigens erstellt wurde, um gelesene Inhalte zu übermitteln. Nur eine Vorlage ändert E-Mails und auch das nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine als letzten Schritt einen Beitrag oder eine Nachricht erstellen soll, führt sie alle vorherigen Schritte aus und zeigt dann den Entwurf an, etwa **Würde auf X posten:**. Nach einem richtigen Durchlauf erhältst du ihn als Aufgabe zur Freigabe. Ein Probelauf zeigt den Entwurf nur an.

Der Name beschreibt das Thema und wo es erscheint. Mit **Aus deiner Routine** darunter öffnest du die Routine. Die Schaltfläche benennt den jeweiligen Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag nur vorbereitet, nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die Seite, auf der du das tun kannst.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus sie gesendet wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Sie muss daher nie verschoben werden.

Ein Durchlauf kann deinen aktivierten [Skills](skills.md) folgen. Welche Skills verwendet werden, richtet sich nach der Aufgabe der Routine. Nur passende Skills werden vollständig gelesen. Die verwendeten Skills stehen unter **Verwendet:**. Ein Skill kann eine Routine nie dazu bringen, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb aller Vorschläge. Ein langes Ergebnis wird zunächst als kurze Vorschau angezeigt. Mit **Mehr anzeigen** oder durch Tippen darauf wird es geöffnet.

Jeder Durchlauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine eine Anleitung für wiederkehrende Lesevorgänge erstellen, etwa dafür, welche E-Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Eine Anleitung liest nur. Wenn sie nicht mehr funktioniert, liest die Routine die Inhalte selbst und korrigiert sie. Die Anleitung wird im Menü ⋯ unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Es wird nur der neueste einmal ausgeführt. Für jedes Datum gibt es höchstens einen Durchlauf, auch nach einem Neustart.

Routinen werden nacheinander ausgeführt und warten, wenn das Nutzungslimit deines KI-Tarifs fast aufgebraucht ist. Das gilt für alle Hintergrundaufgaben. Mit **Jetzt ausführen** wird die Routine sofort gestartet, noch vor den geplanten Durchläufen. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Zeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten festlegen, etwa „jeden Werktag um 8 Uhr“. Bei beiden Optionen gibt es **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb des Menüs abbrechen.

Unter **Bearbeiten** kannst du mit **Ausprobieren** die neue Formulierung einmal ausführen lassen. Das Ergebnis wird dort angezeigt. Bis du **Speichern** auswählst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen stehen unter deinen Routinen im Bereich **Pausiert**. Während der Pause verpasste Durchläufe werden nicht nachgeholt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können höchstens 20 Routinen angelegt werden, einschließlich pausierter Routinen. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder in ihren Chat schreibst und deine Notiz für alle künftigen Durchläufe gilt, etwa „nie Emojis verwenden“, wird **Auch die Routine ändern** angeboten. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Du siehst, was an der Formulierung der Routine geändert wird. Die Routine wird erst geändert, wenn du **Ändern** auswählst. Mit **So lassen** bleibt sie unverändert. Bei einer Korrektur, die nur den aktuellen Entwurf betrifft, wird die Option nicht angezeigt.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine Skriptschritte enthält. **Daten holen** führt zuerst einen Befehl aus, in dessen Ordner, oder im persönlichen Ordner, wenn keiner angegeben ist, und höchstens für die angegebene Anzahl Sekunden. Die Ausgabe wird an den Durchlauf übergeben. Ohne zusätzliche Formulierung ist die Ausgabe das Ergebnis.

Mit **Prüfung** wird die Ausgabe nach dem Durchlauf als Eingabe verwendet. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** und die Fehlermeldung der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur in deinem Dashboard eingerichtet. Bei einem Probelauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt. Das wird jeweils angezeigt. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten daher nur lesen.

## Deine OpenClaw-Jobs

Wenn du zuvor geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus und bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Sie ändert die Jobs nie. Jeder Vorschlag wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Was der Job gesendet oder veröffentlicht hat, wird ausgelassen. Hat ein Job ein Skript ausgeführt oder die von einem Skript-Job erfassten Daten gelesen, wird das Skript als Schritt unter „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nicht erneut angeboten. Ein Job, der dich an etwas erinnert hat, wird stattdessen unter Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede Routine anpassen. Mit **Erneut ausführen** wird er jetzt mit der aktuellen Formulierung ausgeführt, damit du neuere Ergebnisse siehst, etwa nach einem ruhigen Wochenende. Der Vorschlag liest nur. Er wird pro Tipp einmal ausgeführt, und das neue Ergebnis ersetzt das alte.

Es können höchstens drei Vorschläge gleichzeitig ausstehen. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Er wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie sucht nach:

- derselben Anfrage, die du mindestens dreimal hintereinander gestellt hast, etwa „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer E-Mail, die du regelmäßig sendest, etwa einem wöchentlichen Bericht an dein Team;
- Newslettern und Aktualisierungs-E-Mails, die jede Woche eingehen;
- einem aktiven Slack-Kanal, in den andere jede Woche schreiben;
- E-Mails, die du einzeln an dieselbe Person weiterleitest, etwa Schul- und Vereins-E-Mails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, etwa einer monatlichen Genehmigung für dieselbe Person.

Jeder Vorschlag beschreibt, was die Routine erkannt hat, etwa „4-mal hintereinander angefragt“ oder „6 E-Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklungszusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung der Newsletter, die du erhältst.

Vorgeschlagen wird nur, was für dich spezifisch und eindeutig nützlich ist: eine Nachrichtenübersicht nur zu deinen eigenen Newslettern, nie eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine sucht höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Du erhältst keine Benachrichtigung. Mit **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weitergeleitete und beantwortete Nachrichten bleiben dem Konto zugeordnet, von dem aus sie gesendet wurden. Work und Personal werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig schließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine erledigt selbstständig Aufgaben auf deiner Machine und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag erfahren, bei welchen Deals es nicht weitergeht“.
