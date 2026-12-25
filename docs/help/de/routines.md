---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 1ae1afb4d1c6e6d0
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was die Routine wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Werktag morgens die Mails auflisten, auf die ich noch antworten muss“. Wähle dann **Hinzufügen**.

Ohne Zeitangabe wird die Routine um 8:00 Uhr ausgeführt. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält die Routine einen kurzen Namen.

Bei **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Im Chat darum bitten

Frag einfach im Chat einer Aufgabe, im Chat mit The Machine oder in [Talk](talk-live.md): „können wir das jede Woche wiederholen?“, „behalte das im Auge“ oder „mach das bis zum 15. Juni jeden ersten Montag“. Die Routine wird sofort aktiviert, ohne Testlauf. Im Chat siehst du ihren Namen, ihren Rhythmus und den nächsten Ausführungszeitpunkt sowie **Öffnen** und **Ändern**.

Eine Routine, um die du bei einer Aufgabe bittest, baut auf dieser Aufgabe auf: Bei jedem Durchlauf liest sie das Ergebnis der Aufgabe und prüft, wem du schon geschrieben hast. So wird niemand zweimal dieselbe Nachricht geschickt. Bei der Aufgabe steht „Wird jeden Mittwoch wiederholt“, auch wenn sie erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Durchlauf Nachrichten geschrieben werden müssen, erscheinen bis zu drei davon zusammen als eine Aufgabe. Du kannst sie prüfen und **Senden**. Es wird nichts automatisch verschickt. Ein Ergebnis ohne Nachricht erhältst du als Benachrichtigung. Findet ein Durchlauf nichts Neues, bleibt er still.

Frag auch dazu einfach im Chat: „Was machst du jede Woche für mich?“, „stell das auf 9 Uhr“, „pausiere das“, „führ es jetzt aus“ oder „hör auf, das zu wiederholen“. Wenn in einer Antwort steht, dass etwas geplant ist, stimmt das: The Machine prüft die Antwort anhand deiner Routinen, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch gestartet werden, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und sag, was zu tun ist: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 beträgt, in mein Sheet eintragen“.

Beim Testlauf wird **Anhand des Verlaufs testen** ausgeführt. Dabei werden die Nachrichten der vergangenen 14 Tage aufgelistet, die die Routine ausgelöst hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die letzten paar Hundert Nachrichten geprüft und angezeigt, wie weit zurück das reicht. Wenn deine Nachrichten erst später beginnen, zum Beispiel bei einem neu verbundenen Postfach, wird angezeigt, ab wann sie vorliegen. Über **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Rhythmus.

**Teste es mit dem neuesten Eintrag** führt die Routine anschließend tatsächlich für die neueste gefundene Nachricht aus und zeigt das Ergebnis mit den gelesenen und ausgelassenen Inhalten. Es wird nichts gesendet oder gespeichert. Über **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle ihn unter „Learning“ > „Skills“ über **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, sofern du nicht einen Dienst („in Slack“, „per E-Mail“) oder Meetings („eine Meeting-Einladung“) nennst. Nenne eine Adresse oder Domain („alle bei acme.com“), wenn nur diese beobachtet werden sollen. Nenne ein Unternehmen, Work oder Personal, um den Bereich festzulegen.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Importierte Verläufe, Inhalte, die beim ersten Abruf eines neu verbundenen Kontos eingehen, deine eigenen Nachrichten und Inhalte von The Machine, zum Beispiel der Entwurf einer Routine, lösen sie nie aus.

Jeder Durchlauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Er liest nur Nachrichten aus diesem Bereich und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, zum Beispiel „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Paketen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einer Unterhaltung starten einen Durchlauf. Eine Unterhaltung, die bereits einen Durchlauf gestartet hat, startet 12 Stunden lang keinen weiteren. Eine Direktnachricht in Slack zählt als eine Unterhaltung; bei einem Channel zählen die Threads. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung gilt als neue Nachricht, und das kleine Modell liest diese Antwort.

Ein Durchlauf, der noch wartet, berücksichtigt auch neue Nachrichten in derselben Unterhaltung. Gehen gleichzeitig Nachrichten aus mehreren Unterhaltungen ein, erhält jede ihren eigenen Durchlauf, nacheinander.

Auf der Karte steht, wie viele Durchläufe pro Tag gestartet werden: bis zu 50, sofern du keine andere Zahl auswählst. Unter **Zeitpunkt ändern** findest du „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sobald das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort fortgesetzt.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem gilt das tägliche Nutzungslimit der jeweiligen Routine. Ist es erreicht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** kannst du zwischen einem Rhythmus und einer Formulierung mit „immer wenn …“ wechseln. Mit **Pausieren** wird die Überwachung angehalten. Nach **Fortsetzen** berücksichtigt die Routine die nächsten eingehenden Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende der Routinen kannst du mit **Hinzufügen** eine vorgefertigte Routine aktivieren. Sie wird sofort einmal ausgeführt und danach jeden Morgen um 7:30 Uhr. „Spam aufräumen“ läuft jede Stunde, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“, „Was hat sich geändert?“ und „Entdeckungen“ einmal pro Woche und „Abos und Testphasen“ einmal pro Monat. Auf der Karte stehen wie bei jeder Routine ihre Formulierungen. Über **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn GitHub oder Stripe verbunden ist, beginnt die Liste mit einem Beispiel für eine Routine, die bei einem Ereignis ausgeführt wird:

- „Immer wenn ein Check in GitHub auf main fehlschlägt, sag mir, was und warum etwas kaputtgegangen ist“
- „Immer wenn eine Stripe-Zahlung fehlschlägt, entwirf eine freundliche E-Mail an den Kunden“

Bei **Hinzufügen** wird zuerst der Test anhand des Verlaufs angezeigt. Mit **Hinzufügen** dort wird die Routine übernommen. Was sie dir mitteilt, steht auf ihrer Karte und in einer Benachrichtigung. Ein Entwurf wartet in einer Aufgabe auf dich. Das Beispiel verschwindet, sobald eine deiner Routinen auf diesem Dienst ausgeführt wird.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ ausgeschaltet ist (mindestens 25 in einer Woche von mindestens 5 Absendern), steht über deinen Aufgaben, wie viele eingegangen sind und was die Routine tun würde. Dort findest du **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. **Einschalten** fügt die Routine so hinzu wie **Hinzufügen** hier. Bei **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du bereits hattest, wird nie erneut angeboten.

**Newsletter aufräumen** erstellt pro Bereich (Work und Personal) eine Aufgabe mit den Newslettern des vergangenen Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden wird der Ein-Klick-Link des Newsletters verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-E-Mail von deiner Adresse. Andernfalls meldet The Machine dich über die Seite des Newsletters in ihrem eigenen Browser ab. Anmeldung, Captcha oder Auswahlmöglichkeiten auf der Seite musst du selbst erledigen. In der Zeile steht warum, zusammen mit **Abmeldeseite öffnen**.

Du möchtest keine Aufgaben aus einer Mailingliste, aber ihre Mails behalten? Schreib im Chat zu einer der Mails: „Aus dieser Liste soll nichts eine Aufgabe auslösen“.

Belege, Bestellungen und Zahlungsmitteilungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt pro Bereich eine Aufgabe mit Mails unbekannter Absender, die wie Spam aussehen. Bei jeder Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, daher ist Spam normalerweise schon da, bevor du ihn entdeckst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Bei einem schreibgeschützt verbundenen Gmail-Konto, wie auf einer gehosteten Machine, kann die Routine Mails nicht in den Spam verschieben. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein Mailkonto verbunden, steht in der Vorlage **Mail verbinden** statt **Hinzufügen**.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du im Thread selbst geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden dem Verfasser zugeordnet, nie der Gruppe.

Ein Absender, bei dem du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht noch einmal abgefragt. Wenn eine Mail von einem Absender, den du in einer Aufgabe oder deinem Postfach als Spam markiert hast, erneut dort eingeht, wird sie in der nächsten Aufgabe als **Schon einmal als Spam markiert** angezeigt. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

**Spam** verschiebt nur diese Mail, nie den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine außerdem, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du die Auswahl in der Aufgabe bestätigst oder in [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die E-Mail zu lesen. Sie bleibt ungelesen und nichts ändert sich. Während die Bilder einer Newsletter-Mail laden, kannst du sie lesen. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass du die Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du über alle Absender entschieden hast, zeigt die Aufgabe an, dass sie abgeschlossen ist, und enthält **Als erledigt markieren**.

**Tägliche Zusammenfassung** wählt einmal am Tag in einer Aufgabe einige Newsletter-Inhalte aus, die deine Zeit wert sind. Bei jedem steht in einer Zeile, warum er für dich relevant ist. Tippe darauf, um die E-Mail zu lesen, oder wähle **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, niemals Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast, und nie bereits gelesene Inhalte. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt aus den Inhalten, die du öffnest, markierst oder ungelesen archivierst, sowie aus **Mehr davon** und **Weniger davon** bei jeder Auswahl. Auf der Routinenkarte stehen die ausgewählten Themen unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur den Absender, den Betreff und den Anfang jedes neuen Newsletters. Anschließend stellt sie deiner KI eine kurze Frage dazu, mit einem Tageslimit, damit es günstig bleibt. Über **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierungen änderst, läuft sie wie jede Routine mit deinen Formulierungen.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Dazu zählen Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Zu jedem Geburtstag gibt es einen kurzen Grußentwurf in dem Kanal, über den du normalerweise mit der Person sprichst, etwa in ihrem WhatsApp-Chat oder in deinem E-Mail-Thread, und zwar in ihrer Sprache. Er wird nur gesendet, wenn du ihn abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Google-Geburtstagsereignisse und der Geburtstagskalender, der jeden Morgen gelesen wird, auch wenn er nicht synchronisiert ist, sowie der Geburtstagskalender von Outlook), deinen Google-Kontakten auf einer selbst gehosteten Machine und einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgends ein Geburtstag eingetragen ist, wird als Ergebnis **Noch keine Geburtstagsinfos** und eine Erklärung zum Hinzufügen angezeigt.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook zu lesen. Tippe auf **Importieren**. The Machine öffnet Facebook in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jedes Freundes aus. Sie zeigt, wie viele Einträge gefunden wurden und welche davon anhand des Vor- und Nachnamens Personen in deinem Graph zugeordnet wurden. Ein Name, den mehrere Personen tragen, wird übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der Seite der jeweiligen Person gespeichert: der Geburtstag und, wenn die Person noch kein Foto hat, ihr Facebook-Profilbild. Ein Geburtstag oder Foto, das du dort festgelegt hast, bleibt erhalten. Ein bereits vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut gelesen. Das erledigt **Erneut importieren** in der Aufgabe. Der Browser muss bei Facebook angemeldet sein. Wenn das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbstständig aus. The Machine meldet dich nie an.

Freunde, die niemand in deinem Graph zugeordnet werden kann, werden mit einigen Namen aufgelistet. Über **… als persönliche Kontakte hinzufügen** kannst du alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen, aber nie mit einer Work Fleet geteilt. Ein Name, den eine Person in deinem Graph bereits hat, oder den eine Person hatte, die du dauerhaft gelöscht hast, wird übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal pro Monat deine Belege, Rechnungen und Verlängerungsmitteilungen und führt deine Abos in einer Aufgabe auf: Preis, nächster Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle bei jedem Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wird nicht erneut nachgefragt, solange sich der Preis nicht ändert. Über **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Er wird nur gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird. Ist das der Fall, wird eine Aufgabe erstellt.

Wenn du die Kündigung auf der Website erledigen lassen möchtest, zum Beispiel durch einen Wechsel zu einem kostenlosen Tarif, bitte im Chat der Aufgabe darum. Das gilt als deine Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung. Siehe [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich gelegentlich daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du über Monate hinweg selbst in beide Richtungen schreibst. Über **Jemand anderes** kannst du im Graph nach einer anderen Person anhand des Namens oder der Adresse suchen. Mit Enter wird der oberste Treffer hinzugefügt, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne Personen mit ×.

Eine Erinnerung gibt es nur, wenn dein letzter Kontakt deutlich länger zurückliegt als üblich und es etwas Konkretes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird kurz nach diesem Tag mit den neuesten Nachrichten erneut geprüft. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf in dem Kanal erstellt, über den du normalerweise mit der Person sprichst, und zwar in ihrer Sprache. Die Nachricht wird nur gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. Personen, mit denen du dich kürzlich unterhalten hast, werden nicht berücksichtigt. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine für diese Person länger. Bei jeder weiteren Auswahl verlängert sich die Wartezeit.

Sie löst nie eine Benachrichtigung aus und bleibt in Personal: Sie wird nie mit einer Work Fleet geteilt, nie auf Arbeit aufgebaut (Inhalte aus deinen Work-Konten oder ein Versprechen oder Fakt über die Arbeit) und der Entwurf wird, sofern vorhanden, in einer Unterhaltung außerhalb der Arbeit erstellt.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Gebrauchtwaren-Website, etwa Marktplaats, Vinted, eBay oder Facebook Marketplace. Richte die Suche dort mit den gewünschten Filtern ein, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du eigene Filter ergänzen, zum Beispiel „unter 300, im Umkreis von 30 km, kein ‚Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach noch unbekannten Angeboten. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue passende Angebot wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand und anhand von Bewertungen, Bewertung und Kontodauer den Verkäufer. Gute Angebote kommen gemeinsam in eine Aufgabe, jeweils mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück eine neue Aufgabe startet. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine arbeitet sparsam: pro Durchlauf wird die Suche einmal gelesen und höchstens 6 Angebote werden geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI und einem Foto. Beim ersten Durchlauf werden die neuesten Angebote geprüft und die übrigen als bereits gesehen erfasst. Spätere Durchläufe liefern daher nur neue Angebote.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, informiert dich eine Aufgabe. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich selbst an oder löse die Prüfung dort. Beim nächsten Durchlauf wird die Seite erneut gelesen. The Machine meldet dich nie an, löst nie eine Prüfung für dich und kontaktiert, überbietet oder kauft nie bei einem Verkäufer.

Über **Suche ändern** auf der Routinenkarte kannst du eine neue Adresse oder Filter eingeben. Mit **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich wieder Zeit für einen Kauf ist, wird eine Aufgabe mit dem Produkt, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** öffnet sich der [Warenkorb des Shops](shop.md) mit demselben Produkt und derselben Menge, sofern The Machine eine Übereinstimmung bestätigen kann. Andernfalls wird die Produktseite geöffnet. Überprüfe und bezahle auf der Seite des Shops. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Produkts in gleichmäßigen Abständen. Ein einmaliger Kauf oder ein ungewöhnlich großer zeitlicher Abstand führt daher nicht zu einer Aufgabe. Zurzeit liest sie Shops, die Shopify verwenden. Deine KI liest nur neue Bestellmails dieser Shops, pro Durchlauf mit einer kurzen Frage. Diese Aufgaben lösen keine Benachrichtigung aus. Wenn du das Produkt erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche aktuelle Threads nebeneinander und sucht nach Aufgaben, die erst sichtbar werden, wenn man verschiedene Threads zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler, während ein anderer Thread die Lösung enthält, oder ein Familientermin überschneidet sich mit einer Buchung.

Die Routine erstellt höchstens vier Aufgaben pro Woche. Jede enthält die verknüpften Nachrichten sowie einen fertigen Entwurf oder Plan. Work und Personal werden nie miteinander vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine Aufgabe erstellt. Einmal verknüpfte Threads werden nicht erneut verknüpft. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut. Eine Woche kostet deine KI daher nur ein paar kurze Fragen. Über **Jetzt ausführen** wird die Routine sofort ausgeführt. **Ausprobieren** unter **Bearbeiten** zeigt, was sie erstellen würde, ohne Aufgaben anzulegen.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren Nachrichten aus E-Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und anderen), auch untereinander: Eine WhatsApp-Nachricht kann ändern, was in einer E-Mail vor Monaten stand. Work und Personal werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar. Sie erscheint nur bei Machines, auf denen sie aktiviert wurde, unter „Vorlagen“.

Eine veröffentlichte Funktion könnte den Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr gilt.

In einer Aufgabe steht klar, was sich geändert hat und womit es verglichen wird, zum Beispiel „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail von März stand, dass er noch fehlte“ oder „deine WhatsApp-Nachricht aus dem März“. Dazu gehören beide Nachrichten sowie ein Entwurf oder Vergleich.

Es wird nichts automatisch verschickt. Nachfragen, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn eine weitere Aktualisierung eingeht. Die Routine prüft nur eine Auswahl und erstellt höchstens vier Aufgaben pro Woche. Ein passender Zusammenhang kann ihr also entgehen. Mit **Stoppen** beendest du die Prüfungen.

**Entdeckungen** durchsucht einmal pro Woche das Web nach Dingen, die deine Arbeit verändern könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Projekt betreffenden Regel oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Routine berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, was sie über dich gelernt hat und deine Interessen aus der Zusammenfassung. Häufig wird nichts gefunden. Dann wird keine Aufgabe erstellt.

Work und Personal werden getrennt betrachtet. Jedes Fundstück wird dort als unauffällige Aufgabe mit einer kurzen Begründung und Links zu den Quellen angezeigt. Dieselbe Sache wird innerhalb einer Woche nicht zweimal gesucht und dieselbe Seite wird dir nicht zweimal gezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche anpassen. Zwei Fundstücke zum selben Thema stoppen sie. Bei **Ausführen** für ein Fundstück werden nur Inhalte gelesen und Entwürfe erstellt. Eine Anmeldung oder Nachricht wartet auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Begriffe aus den Themen deiner Zusammenfassung und das laufende oder nächste Jahr übermittelt, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen die Suche, aber sie läuft weiterhin mit eigenem Code. Sie ändern nie, was eine Suche übermitteln darf.

Die Suche erfolgt über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gilt ein Limit für Suchanfragen und KI-Nutzung. Bei Erreichen des Limits wird die Suche beendet.

Solange die Routine einer Vorlage deren Formulierungen beibehält, läuft sie mit eigenem Code und ohne deinen KI-Tarif. „Spam aufräumen“ listet neue Mails unbekannter Absender zuerst mit Code auf und stellt deiner KI erst dann eine kurze Frage, wenn es solche Mails gibt. „In Kontakt bleiben“ fragt nur zu den ein oder zwei Personen, die sie ausgewählt hat. Sobald du die Formulierungen änderst, läuft sie wie jede Routine mit deinen Formulierungen.

„Newsletter aufräumen“ und „Spam aufräumen“ enden weiterhin mit derselben Aufgabe und einer Auswahl pro Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, aber keine eigene Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprünglichen Formulierungen wieder her.

## Was eine Routine tut

Zum geplanten Zeitpunkt liest deine Machine die benötigten Inhalte, etwa Nachrichten, Meetings und den Graph, und stellt das Ergebnis auf der Seite „Routinen“ bereit. Jedes Ergebnis ist mit **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung) gekennzeichnet. Ein Durchlauf ohne Ergebnis gilt als fehlgeschlagen, niemals als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in gelesenen Inhalten oder einer Suche gefunden haben, gewöhnliche Seitenadressen und bekannte Websites, aber nie eine Adresse, die eigens dafür erstellt wurde, gelesene Inhalte weiterzugeben. Nur eine Vorlage ändert Mails, und auch das nur, wenn du es in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine mit einem Beitrag oder einer Nachricht enden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Durchlauf wird daraus eine Aufgabe, die du bestätigen kannst. Ein Testlauf zeigt den Entwurf nur an.

Der Name beschreibt, worum es geht und wo das Ergebnis erscheint. Über **Aus deiner Routine** darunter wird die Routine geöffnet. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du kannst ihn im Ergebnis veröffentlichen. Wenn The Machine das nicht für dich erledigen kann, öffnet die Schaltfläche dort die Seite, auf der du es selbst tun kannst.

Die Aufgabe wird dem Bereich des Kontos zugeordnet, von dem aus etwas gesendet werden soll, etwa Work für das X-Konto deines Unternehmens. Sie muss daher nie verschoben werden.

Ein Durchlauf kann aktive [Skills](skills.md) verwenden, die anhand der Aufgabe ausgewählt werden. Nur passende Skills werden vollständig gelesen. Die verwendeten Skills stehen im Ergebnis unter **Verwendet:**. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zunächst als kurze Vorschau angezeigt. Mit **Mehr anzeigen** oder durch Tippen öffnest du das ganze Ergebnis.

Jeder Durchlauf kennt das letzte Ergebnis und kann daher sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für wiederkehrende Lesevorgänge schreiben, etwa welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbstständig weiter und repariert es. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Durchläufe nicht aufgestapelt. Nur der neueste wird einmal ausgeführt. Für jedes Datum gibt es höchstens einen Durchlauf, auch nach einem Neustart.

Eine Routine startet etwa innerhalb einer Minute nach dem geplanten Zeitpunkt. Zwei Routinen zur selben Zeit werden nacheinander ausgeführt. Wie alle Hintergrundaufgaben warten sie, wenn das Nutzungslimit deines KI-Tarifs niedrig ist.

Auf einem kleinen Computer mit OpenClaw kann eine Routine bis zu einer halben Stunde warten, bis die Prüfung deiner Nachrichten abgeschlossen ist.

Mit **Jetzt ausführen** wird die Routine sofort und vor geplanten Durchläufen gestartet. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Durchlauf wird es erneut versucht.

Wird ein Durchlauf durch einen Neustart, eine unterbrochene Verbindung oder einen überlasteten KI-Dienst abgebrochen, versucht deine Machine es am selben Tag erneut: nach 1, 10, 30 und 120 Minuten sowie dann, wenn dein KI-Tarif wieder Kapazität hat. Auf der Karte steht wann. Es bleibt der einzige Durchlauf für diesen Tag, sodass du nie zwei Ergebnisse erhältst. Du möchtest nicht warten? Wähle **Jetzt ausführen**.

Wenn es weiterhin nicht klappt oder der Tag vorbei ist, steht auf der Karte der Grund. Mit **Jetzt ausführen** kannst du den Durchlauf erneut starten. Bei einer Routine, die durch ein Ereignis ausgelöst wird, heißt die Schaltfläche **Erneut ausführen**.

## Ändern oder beenden

Die folgenden Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Ausführungszeitpunkt und bisherige Ergebnisse bleiben erhalten. Über **Zeitpunkt ändern** legst du mit eigenen Worten einen neuen Rhythmus fest, zum Beispiel „jeden Werktag um 8“. Bei beiden Optionen kannst du **Speichern** oder **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Die Routine bleibt unverändert, bis du **Speichern** wählst.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** wählst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht ausgeführt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können höchstens 20 Routinen angelegt werden, auch wenn einige pausiert sind. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** auswählst oder in ihrem Chat schreibst und deine Anmerkung für jeden Durchlauf gelten soll, zum Beispiel „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint auch im Chat unter der Antwort. Du siehst, was in den Formulierungen der Routine geändert wird. Die Routine wird erst geändert, wenn du **Ändern** auswählst. Mit **So lassen** bleibt alles unverändert. Für eine Korrektur, die nur diesen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Fortgeschrittene Nutzer können mit einer Routine auch eigene Befehle auf ihrer Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** zeigt die Schritte erst an, wenn die Routine welche enthält. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, in seinem Ordner (oder, wenn das Feld leer ist, in deinem Home-Ordner) und höchstens für die angegebene Anzahl Sekunden. Die Ausgabe wird an den Durchlauf zur Verarbeitung übergeben. Ohne weitere Formulierungen ist die Ausgabe das Ergebnis.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill ausgeschaltet ist, ein Befehl oder Ordner fehlt oder unzugänglich ist oder eine Suchseite fehlt. Falls ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine Routine, die du pausiert hast, bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei Fehlversuchen.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe übergeben. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: keine Pipes oder Variablen. Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Testlauf und **Ausprobieren** wird auch „Daten holen“ ausgeführt, was entsprechend angezeigt wird. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Ein Skriptschritt sollte daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Deine Korrekturen am Job bleiben erhalten, gesendete oder veröffentlichte Inhalte werden ausgelassen. Bei einem Job, der ein Skript ausgeführt oder die Ausgabe eines Skriptjobs gelesen hat, wird das als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nicht noch einmal angeboten. Ein Job, der dich an eine Aufgabe erinnern sollte, wird stattdessen unter „Aufgaben“ als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag übernimmst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede Routine ändern. Mit **Erneut ausführen** wird er jetzt mit den aktuellen Formulierungen ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Es wird nur gelesen. Jeder Tipp startet genau einen Durchlauf, und das neue Ergebnis ersetzt das alte.

Wenn der Chat einer Aufgabe früher einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten und enthält einen Link zur Aufgabe. Mit **Hinzufügen** wird der alte Job gleichzeitig ausgeschaltet, sodass nichts doppelt ausgeführt wird.

Es können höchstens drei weitere Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Der Job wird nur ausgeschaltet, wenn du **Ausschalten** auswählst. Du kannst ihn in OpenClaw wieder aktivieren. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch wiederkehrende Aufgaben und schlägt sie unter **Vorgeschlagen** als Routinen vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Bitte mindestens dreimal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine regelmäßig versendete Mail, zum Beispiel ein wöchentlicher Bericht an dein Team;
- Newsletter und Aktualisierungs-Mails, die jede Woche eingehen;
- einen geschäftigen Slack-Channel, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag erklärt, worauf er beruht, zum Beispiel „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst. Denk etwa an eine Zusammenfassung für dein Team, eine kurze Übersicht vor einem wöchentlichen Anruf, eine Zusammenfassung für Support oder Entwicklung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die speziell für dich relevant und klar nützlich sind: eine Nachrichtenzusammenfassung nur auf Grundlage deiner eigenen Newsletter, keine allgemeine Zusammenfassung. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und macht höchstens einen neuen Vorschlag pro Woche. Sie löst keine Benachrichtigung aus. Mit **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden. Work und Personal werden nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Es kommt darauf an, wer die Arbeit jedes Mal erledigt. Wenn du sie erledigst, bringt eine [wiederkehrende Aufgabe](recurring.md) sie wieder auf deine Liste. Wenn deine Machine sie erledigt, ist es eine Routine, auch wenn du den erstellten Entwurf noch bestätigen musst. Wenn du im Chat darum bittest, wählt die Routine die passende Option. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals ins Stocken geraten sind“.
