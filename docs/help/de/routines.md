---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: c8e833890b9be29a
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was die Routine wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die E-Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** wird die Routine anschließend regelmäßig ausgeführt. Mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren, mit **Abbrechen** verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, nenne dann das Ereignis, setze ein Komma und beschreibe, was getan werden soll: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach vorhandenen Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung ergänzen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in mein Tabellenblatt eintragen“.

Beim Testlauf wird der Verlauf **Anhand des Verlaufs testen**: Dabei wird aufgelistet, welche Nachrichten der letzten 14 Tage die Routine gestartet hätten. Es wird nichts ausgeführt. In einem vollen Posteingang werden die neuesten Nachrichten bis zu einigen Hundert geprüft. Die Routine zeigt dann an, wie weit zurück sie dabei gekommen ist. Wenn deine Nachrichten erst später beginnen, zum Beispiel bei einem neu verbundenen Postfach, zeigt sie an, ab wann sie beginnen. Mit **Anhand des Verlaufs testen** auf der Routinenkarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines regelmäßigen Zeitplans.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine anschließend tatsächlich auf die neueste gefundene Nachricht angewendet. Du siehst das Ergebnis sowie, was sie gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Wenn du eine Routine auf diese Weise für einen Skill ausführen möchtest, wähle in „Einstellungen“ > „Skills“ dafür **Ausführen, wenn …**. Auf der Karte steht dann der Name des Skills.

Die Routine berücksichtigt E-Mails und Chats, sofern du nicht ausdrücklich einen Dienst nennst, etwa „auf Slack“ oder „per E-Mail“, oder Besprechungen erwähnst, etwa „eine Besprechungseinladung“. Nenne eine Adresse oder Domain, zum Beispiel „alle bei acme.com“, damit nur diese berücksichtigt werden. Nenne ein Unternehmen, Work oder Personal, damit die Routine in diesem Bereich bleibt.

Die Routine berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie wird nie für importierten Verlauf, für Nachrichten ausgeführt, die beim erstmaligen Verbinden eines Kontos eingehen, oder für deine eigenen Nachrichten und Inhalte, die The Machine erstellt hat, zum Beispiel den Entwurf einer Routine.

Jeder Durchlauf bleibt in dem Bereich, aus dem die auslösenden Nachrichten stammen: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst kommen einfache Prüfungen: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Einschätzung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Stapeln und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einer Unterhaltung starten einen Durchlauf. Eine Unterhaltung, die bereits einen Durchlauf gestartet hat, startet 12 Stunden lang keinen weiteren. Eine Direktnachricht auf Slack zählt als eine Unterhaltung, ein Kanal wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, die das kleine Modell liest. Ein Durchlauf, der noch wartet, berücksichtigt neu eingehende Nachrichten.

Auf der Karte steht, wie viele Durchläufe pro Tag gestartet werden: bis zu 50, sofern du keine andere Zahl auswählst. Unter „Zeitpunkt ändern“ findest du „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sind alle Durchläufe für den Tag aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort wieder gestartet.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem hat jede Routine ein eigenes tägliches Nutzungslimit. Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem regelmäßigen Zeitplan und einer Formulierung wie „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** berücksichtigt sie neue Nachrichten, die danach eingehen.

## Vorlagen

Unter **Vorlagen** am unteren Rand von Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden und Entdeckungen einmal pro Woche und Abos und Testphasen einmal im Monat. Auf der Karte steht wie bei jeder Routine, was sie tut. Mit **Bearbeiten** kannst du die Beschreibung oder den Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen ausgeschaltet ist, also mindestens 25 Newsletter von mindestens 5 Absendern pro Woche, erscheint über deinen Aufgaben eine Zeile. Sie nennt die Anzahl und was die Routine tun würde. Du kannst sie mit **Einschalten** aktivieren oder mit **Nein danke** ablehnen.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 E-Mails manuell als Spam markiert hast. **Einschalten** fügt die Routine hinzu, wie es hier **Hinzufügen** tut. Nach **Nein danke** wird sie nicht erneut angeboten. Das gilt nicht für Vorlagen, die du schon einmal hattest.

Mit **Newsletter aufräumen** wird für jeden Bereich, Arbeit und privat, eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jeden gibt es **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link des Newsletters verwendet. Wenn der Versand aktiviert ist, kann auch eine Abmelde-E-Mail von deiner Adresse gesendet werden. Andernfalls meldet The Machine dich über die Seite des Newsletters in ihrem eigenen Browser ab. Wenn du dich anmelden, ein Captcha lösen oder dort eine Auswahl treffen musst, bist du selbst gefragt. In der Zeile steht, warum, zusammen mit **Abmeldeseite öffnen**.

Möchtest du für eine Liste keine Aufgaben, aber ihre E-Mails behalten? Schreib im Chat zu einem ihrer Newsletter: „Aus dieser Liste soll keine Aufgabe erstellt werden.“

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. E-Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen des Verfassers aufgeführt. Du wirst dabei nie aus der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldeoption hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit E-Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede gibt es **Spam** oder **Kein Spam**. Outlook verschiebt Spam in den Ordner „Junk“, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, damit Spam meist schon erkannt wird, bevor du ihn siehst. Solange die Aufgabe offen ist, kommt neuer Spam dazu.

Ein nur lesend verbundenes Gmail-Konto, wie auf einer gehosteten Machine, kann E-Mails nicht als Spam markieren. Dort führt **Spam** zu einem Link, über den du die E-Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein E-Mail-Konto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. E-Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden dem Verfasser zugeordnet, nicht der Gruppe.

Ein Absender, bei dem du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht erneut abgefragt. Wenn eine E-Mail eines Absenders, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach eingeht, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

Mit **Spam** wird nur diese E-Mail verschoben, nie der Rest der Unterhaltung. E-Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. E-Mails, die du selbst als Spam markiert hast, helfen der Routine außerdem dabei, ähnliche E-Mails zu erkennen.

Es wird nichts geändert, bis du die Auswahl in der Aufgabe bestätigst oder im [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die E-Mail zuerst zu lesen. Sie bleibt ungelesen und es wird nichts geändert. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass du die E-Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht erneut abgefragt. An Tagen ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben senden nie Benachrichtigungen.

Sobald du über alle Absender entschieden hast, steht in der Aufgabe, dass sie abgeschlossen ist. Außerdem erscheint dort **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** wird einmal am Tag eine Aufgabe mit den wenigen Newsletter-Beiträgen erstellt, die deine Zeit wert sind. Zu jedem steht in einer Zeile, warum er für dich relevant ist. Tippe auf einen Beitrag, um die E-Mail zu lesen, oder wähle **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, nie E-Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene E-Mails werden ebenfalls ausgelassen. Wenn nichts heraussticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand dessen, was du öffnest, markierst oder ungelesen archivierst, sowie über **Mehr davon** und **Weniger davon** bei den einzelnen Vorschlägen. Die Themen, für die sie Vorschläge auswählt, stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie sendet nie eine Benachrichtigung.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters. Anschließend stellt sie deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Beschreibung änderst, läuft sie wie jede Routine mit deinen Formulierungen.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt. Dazu zählen Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Zu jeder Person gibt es einen kurzen Glückwunschentwurf in dem Chat oder der Unterhaltung, in dem du normalerweise mit ihr sprichst, zum Beispiel in ihrem WhatsApp-Chat oder per E-Mail. Der Entwurf ist in ihrer Sprache. Er wird erst gesendet, wenn du ihn abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: aus Geburtstagsereignissen und dem Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie aus dem Geburtstagskalender von Outlook. Außerdem werden Google-Kontakte auf einer selbst gehosteten Machine und ein Datumsfeld namens Birthday bei einer Person im Graph berücksichtigt. Wenn noch kein Geburtstag in diesen Quellen steht, wird im Ergebnis **Noch keine Geburtstagsinfos** angezeigt, zusammen mit einer Anleitung zum Hinzufügen.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook zu lesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage deiner Freunde aus. Sie zeigt an, wie viele Geburtstage gefunden wurden und welche Personen im Graph anhand ihres Vor- und Nachnamens zugeordnet werden konnten. Namen, die mehreren Personen gehören, werden ausgelassen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der Personen gespeichert. Außerdem wird das Facebook-Profilbild einer Person hinzugefügt, wenn sie noch kein Foto hat. Ein dort von dir eingetragener Geburtstag oder ein Foto bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Der Import wird nicht automatisch wiederholt. Tippe dafür in der Aufgabe auf **Erneut importieren**. Im Browser musst du bei Facebook angemeldet sein. Falls das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbstständig aus. The Machine meldet dich nie selbst an.

Freunde, die niemandem in deinem Graph zugeordnet sind, werden gezählt und mit einigen Namen angezeigt. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie wird nie mit einem Work Fleet geteilt. Namen, die bereits jemand im Graph hat oder die eine Person hatte, die du dauerhaft gelöscht hast, werden ausgelassen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch wenn du **Erneut importieren** verwendet hast.

**Abos und Testphasen** liest einmal im Monat Belege, Rechnungen und Verlängerungsbenachrichtigungen und stellt deine Abos in einer Aufgabe zusammen. Dazu gehören die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Routine sicher ist. Wird nichts gefunden, gibt es keine Aufgabe.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** wird die Kündigungsseite des Anbieters oder ein Entwurf angezeigt, in dem du um die Kündigung bittest. Der Entwurf wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgebucht wird. Dann wird eine Aufgabe erstellt.

Wenn das Abo auf der Website des Anbieters geändert werden soll, zum Beispiel durch den Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine führt die Änderung in ihrem Browser aus. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

Mit **In Kontakt bleiben** wirst du gelegentlich daran erinnert, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Grund gibt. Auf der Karte wählst du Personen aus einer kurzen Liste von Kontakten aus, mit denen du selbst seit Monaten regelmäßig in beide Richtungen schreibst. Tippe auf **Jemand anderes**, um im Graph nach einer anderen Person anhand ihres Namens oder ihrer Adresse zu suchen. Mit Eingabe fügst du den obersten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kolleginnen und Kollegen werden dort nicht angezeigt. Entferne Personen mit ×.

Eine Erinnerung kommt nur, wenn du viel länger als üblich nicht mit der Person gesprochen hast und es etwas Bestimmtes zu sagen gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Neuigkeiten mit einem Datum in der Zukunft, zum Beispiel ein Umzug im nächsten Monat, werden kurz nach diesem Datum zusammen mit den neuesten Nachrichten erneut geprüft. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf erstellt, und zwar in dem Chat oder der Unterhaltung, in dem du normalerweise mit der Person sprichst. Der Entwurf ist in ihrer Sprache. Er wird erst gesendet, wenn du ihn abschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen gesendet, pro Person eine im Monat. Wenn du dich kürzlich mit jemandem ausgetauscht hast, gibt es keine Erinnerung. Mit **Nicht nötig** wartest du bei dieser Person länger. Mit jeder weiteren Auswahl verlängert sich die Wartezeit.

Die Routine sendet nie Benachrichtigungen und bleibt privat: Sie wird nie mit einem Work Fleet geteilt, basiert nie auf Arbeit, also auf Inhalten, die deine Arbeitskonten erreicht haben, oder auf einem Versprechen oder Fakt über die Arbeit. Wenn möglich, wird der Entwurf in einer Unterhaltung außerhalb der Arbeit erstellt.

**Gebrauchte Fundstücke** überwacht eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du weitere Filter in eigenen Worten ergänzen, etwa „unter 300, höchstens 30 km entfernt, kein ‚defekt‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Anzeigen, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jede neue Anzeige, die die Filter erfüllt, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand des Artikels und anhand von Bewertungen, Bewertungspunktzahl und Kontodauer den Verkäufer. Gute Treffer werden in einer Aufgabe zusammengefasst, jeweils mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf einen Treffer, um die Anzeige im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Treffer oben hinzugefügt. Die Anzahl steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit der nächste Treffer eine neue Aufgabe erstellt. Ein Durchlauf ohne gute Treffer ändert nichts.

Die Routine arbeitet sparsam und höflich: Pro Durchlauf wird die Suche einmal gelesen, höchstens 6 Anzeigen werden mit einer Pause dazwischen geöffnet und über alle deine Suchen hinweg werden höchstens 40 Anzeigen pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI mit einem Foto. Beim ersten Durchlauf werden die neuesten Anzeigen geprüft und die übrigen als bereits gesehen erfasst. Bei späteren Durchläufen werden nur neue Anzeigen berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, wird eine Aufgabe mit **Öffnen** angezeigt. Damit kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie an und löst nie eine Prüfung für dich. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder andere Filter eingeben. Mit **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen E-Mails. Die Routine erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein erneuter Kauf wahrscheinlich bald ansteht, erstellt sie eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem Datum des letzten Kaufs.

Mit **Im Geschäft zur Kasse gehen** wird der [Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Anzahl geöffnet, sofern The Machine eine Übereinstimmung bestätigen kann. Falls nicht, wird stattdessen die Seite des Artikels geöffnet. Prüfe deine Bestellung und bezahle auf der Seite des Shops. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Ein einmaliger Kauf oder ein ungewöhnlich langer Abstand führt daher zu keiner Aufgabe. Zurzeit werden Shops unterstützt, die Shopify verwenden. Deine KI liest nur neue Bestell-E-Mails dieser Shops, pro Durchlauf mit einer kurzen Frage. Diese Aufgaben senden nie Benachrichtigungen. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Unterhaltungen nebeneinander und sucht nach Dingen, die erst auffallen, wenn separate Unterhaltungen zusammengeführt werden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Familiendatum fällt mit einer Buchung zusammen.

Es werden höchstens vier Aufgaben pro Woche erstellt. Jede zitiert die Nachrichten, die zusammengeführt wurden, und enthält einen fertigen Entwurf oder Plan. Arbeit und Privatleben werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine Aufgabe erstellt. Unterhaltungen, die bereits einmal zusammengeführt wurden, werden nicht erneut zusammengeführt. Gibt es in einer Woche nichts Eindeutiges, steht dort **Nichts Neues**.

Jede Unterhaltung wird einmal gelesen und danach nur noch, wenn eine neue Nachricht eingeht. Eine Woche kostet deine KI daher nur einige kurze Fragen. Mit **Jetzt ausführen** wird die Routine sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt, was die Routine erstellen würde, ohne Aufgaben anzulegen.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die dein Handeln beeinflussen könnten: einem passenden Zuschuss oder einer Frist für deine Arbeit, einer Regel, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Dabei berücksichtigt die Routine deine Projekte, Aufgaben, die seit Tagen offen sind, was sie über dich gelernt hat und deine Interessen aus der Zusammenfassung. Dass nichts gefunden wird, kommt häufig vor. Dann wird keine Aufgabe erstellt.

Arbeit und Privatleben werden getrennt betrachtet. Jeder Treffer wird dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen angezeigt. Dasselbe Thema wird innerhalb einer Woche nie zweimal gesucht und dieselbe Seite nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Treffer zum selben Thema verhindern weitere Treffer. Mit **Ausführen** wird bei einem Treffer nur gelesen und ein Entwurf erstellt. Eine Anmeldung oder ein Versand wartet auf deine Zustimmung.

An die Suche werden nur einfache englische Suchbegriffe, Wörter aus den Themen deiner Zusammenfassung sowie das aktuelle oder nächste Jahr übermittelt, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Änderungen an der Beschreibung beeinflussen, wonach die Routine sucht. Sie läuft aber weiterhin mit eigenem Code. Die Beschreibung ändert nie, was eine Suche übermitteln darf.

Die Suchen laufen über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Sobald es erreicht ist, wird der Durchlauf beendet.

Solange die Routine einer Vorlage die Formulierungen der Vorlage verwendet, läuft sie mit eigenem Code und nicht über deinen KI-Tarif. Bei Spam aufräumen werden zuerst neue E-Mails unbekannter Absender mit Code aufgelistet. Nur wenn solche E-Mails vorhanden sind, wird deiner KI eine kurze Frage gestellt. In Kontakt bleiben fragt nur zu den ein oder zwei ausgewählten Personen nach. Wenn du den Namen der Routine änderst, bleibt das so. Sobald du ihre Formulierungen änderst, läuft sie wie jede Routine mit deinen Formulierungen.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede E-Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, nicht für jede Person eine eigene Aufgabe. Mit **Zurück zur Vorlage** unter **Bearbeiten** werden die ursprünglichen Formulierungen wiederhergestellt.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Besprechungen und den Graph, und stellt das Ergebnis auf der Seite Routinen bereit. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** mit einer Begründung oder **Hat nicht geklappt** mit einer Begründung. Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden und beantworten nichts, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Webadressen und bekannte Websites. Sie öffnen nie eine Adresse, die erfunden wurde, um darin gelesene Inhalte zu übermitteln. Nur eine Vorlage ändert E-Mails, und nur das, was du in ihrer Aufgabe bestätigst.

Wenn die Aufgabe einer Routine in einem Beitrag oder einer Nachricht endet, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf erhältst du den Entwurf als Aufgabe, die du bestätigen kannst. Ein Testlauf zeigt ihn nur an.

Der Name beschreibt, worum es geht und wo es veröffentlicht wird. Mit **Aus deiner Routine** darunter öffnest du die Routine. Die Schaltfläche nennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du kannst ihn im Ergebnis veröffentlichen. Wenn The Machine das nicht für dich erledigen kann, öffnet die Schaltfläche dort die entsprechende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, über das der Inhalt verschickt wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Daher musst du nie darum bitten, sie in einen anderen Bereich zu verschieben.

Ein Durchlauf kann deinen aktivierten [Skills](skills.md) folgen. Welche verwendet werden, hängt davon ab, was die Routine tut. Nur passende Skills werden vollständig gelesen. Im Ergebnis werden sie unter **Verwendet:** aufgelistet. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb möglicher Vorschläge. Lange Ergebnisse werden in einer kurzen Vorschau zusammengeklappt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau wird das ganze Ergebnis geöffnet.

Bei jedem Durchlauf ist das letzte Ergebnis bekannt. So kann die Routine angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für regelmäßig wiederkehrende Lesevorgänge schreiben, etwa dafür, welche E-Mails oder Änderungen in GitHub geprüft werden sollen. Bei den nächsten Durchläufen werden diese Schritte zuerst mit einfachem Code ausgeführt. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis. Dabei werden weniger Tokens verwendet. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, wird der Inhalt automatisch gelesen und das Rezept korrigiert. Es wird im Menü ⋯ unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Es wird nur der neueste Durchlauf einmal ausgeführt. Jeder Tag wird auch nach einem Neustart nur einmal ausgeführt.

Routinen laufen nacheinander und warten, wenn dein KI-Tarif nur noch wenig Nutzung zulässt. Das gilt für alle Hintergrundaufgaben. Mit **Jetzt ausführen** wird eine Routine sofort und vor den geplanten Durchläufen gestartet. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Durchlauf wird es erneut versucht.

## Eine Routine ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du ihren Namen und ihre Aufgabe. Der Zeitplan und bisherige Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen regelmäßigen Zeitplan in eigenen Worten festlegen, etwa „jeden Werktag um 8 Uhr“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch Klicken außerhalb des Fensters abbrechen.

Unter **Bearbeiten** wird mit **Ausprobieren** die neue Beschreibung einmal ausgeführt und das Ergebnis dort angezeigt. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden nicht nachgeholt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen angelegt werden, auch pausierte zählen mit. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** verwendest oder in ihrem Chat schreibst und deine Anmerkung für alle Durchläufe gilt, etwa „nie Emojis verwenden“, wird auf der Aufgabe und im Chat unter der Antwort **Auch die Routine ändern** angeboten. Es wird angezeigt, was sich an der Beschreibung der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Für eine Änderung, die nur diesen Entwurf betrifft, wird nichts angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll. Deine Machine kümmert sich um den Rest.

Für fortgeschrittene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn eine Routine Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im entsprechenden Ordner ausgeführt. Ist der Ordner leer, wird dein Benutzerordner verwendet. Der Befehl wird höchstens so viele Sekunden ausgeführt, wie angegeben. Die Ausgabe steht dem Durchlauf zur Verfügung. Wenn keine Beschreibung vorhanden ist, wird die Ausgabe als Ergebnis verwendet.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe verwendet. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Wenn ein Befehl unter „Daten holen“ fehlschlägt, wird das ebenso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Es gibt keine Pipes oder Variablen. Skriptschritte stammen von dir und werden nur auf deinem Dashboard festgelegt. Auch bei einem Testlauf und mit **Ausprobieren** wird der Befehl unter „Daten holen“ ausgeführt. Darauf wird hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas, deshalb sollten Skriptschritte nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du zuvor geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ohne sie zu ändern, und bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Jeder davon wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Korrekturen, die du an einem Job vorgenommen hast, bleiben erhalten. Inhalte, die der Job gesendet oder veröffentlicht hat, werden ausgelassen. Hat ein Job ein Skript ausgeführt oder die Ausgabe eines Skript-Jobs gelesen, wird es als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird der Job nicht erneut angeboten. Ein Job, der dich an etwas erinnert hat, wird stattdessen unter Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede Routine ändern. Mit **Erneut ausführen** wird der Vorschlag jetzt mit der aktuellen Beschreibung ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Es wird nur gelesen und pro Tippen einmal ausgeführt. Das neue Ergebnis ersetzt das alte.

Es können höchstens drei Vorschläge gleichzeitig ausstehen. Nach einer Woche mit erfolgreichen Durchläufen fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird erst ausgeschaltet, wenn du auf **Ausschalten** tippst. In OpenClaw kannst du sie wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinem Verhalten

Deine Machine erkennt auch regelmäßig wiederkehrende Aufgaben und schlägt sie unter **Vorgeschlagen** als Routinen vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens dreimal hintereinander, etwa „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine E-Mail, die du regelmäßig sendest, etwa einen wöchentlichen Bericht an dein Team;
- Newsletter und Update-E-Mails, die jede Woche eingehen;
- einen aktiven Slack-Kanal, in den andere jede Woche schreiben;
- E-Mails, die du einzeln an dieselbe Person weiterleitest, etwa Schul- und Vereinsnachrichten an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- dieselbe Anfrage, auf die du regelmäßig antwortest, etwa eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag nennt, was erkannt wurde, zum Beispiel „4-mal hintereinander angefragt“ oder „6 E-Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Zusammenfassung fürs Team, ein Briefing vor einem wöchentlichen Anruf, eine Zusammenfassung zu Support oder Entwicklung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die auf dich zugeschnitten und klar nützlich sind. Eine Nachrichtenzusammenfassung bezieht sich nur auf deine eigenen Newsletter, nie auf allgemeine Nachrichten. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Sie sendet keine Benachrichtigungen. Mit **Nein danke** wird dieser Vorschlag nie wieder angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden, damit Arbeit und Privatleben getrennt bleiben. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig schließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine ist eine Aufgabe, die deine Machine selbst erledigt und dir zeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag anzeigen, welche Deals nicht mehr vorankommen“.
