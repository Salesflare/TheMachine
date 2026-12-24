---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3c49c6f11a61f16a
---
## Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe wird sie um 8:00 Uhr ausgeführt. Es gilt die Uhr deiner Machine. Beim ersten Ausführen erhält die Routine einen kurzen Namen.

Mit **Hinzufügen** wird sie zuerst probeweise ausgeführt. So siehst du das Ergebnis, bevor du sie übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** bleibt sie dann aktiv und wird regelmäßig ausgeführt, mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus und mit **Abbrechen** verwirfst du sie.

## Im Chat darum bitten

Frag einfach im Chat einer Aufgabe, in deinem Chat mit The Machine oder in [Talk](talk-live.md): „können wir das jede Woche wiederholen?“, „behalte das im Blick“, „mach das bis zum 15. Juni jeden ersten Montag“. Die Routine wird sofort aktiviert, ohne Probelauf. Im Chat siehst du ihren Namen, ihren Rhythmus und den nächsten Ausführungszeitpunkt sowie **Öffnen** und **Ändern**.

Eine Routine, um die du bei einer Aufgabe bittest, baut auf ihr auf: Bei jedem Durchlauf liest sie das Ergebnis der Aufgabe und prüft, wem du bereits geschrieben hast. So erhält niemand dieselbe Nachricht zweimal. Bei der Aufgabe steht „Wird jeden Mittwoch wiederholt“, auch wenn sie bereits erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Durchlauf Nachrichten geschrieben werden müssen, erscheinen bis zu drei davon als eine Aufgabe, die du lesen und **Senden** kannst. Es wird nichts von selbst verschickt. Ein Ergebnis ohne Nachricht erhältst du als Mitteilung. Findet ein Durchlauf nichts Neues, bleibt er still.

Frag genauso nach ihnen: „was machst du jede Woche für mich?“, „mach das um 9“, „pausiere die Routine“, „führe sie jetzt aus“, „hör auf, das zu wiederholen“. Wenn in einer Antwort steht, dass etwas geplant ist, stimmt das: The Machine gleicht die Antwort mit deinen Routinen ab, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch bei einer eingehenden Nachricht ausgeführt werden. Beginne mit „immer wenn“, beschreibe dann das Ereignis, setze ein Komma und nenne die Aufgabe: „immer wenn ein Kunde einen Fehler meldet, prüfe auf GitHub, ob er schon gemeldet wurde, und bereite eine Nachfassnachricht vor“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, aber nur wenn sie über 1.000 beträgt, füge sie meiner Tabelle hinzu“.

Beim Probelauf wird der **Anhand des Verlaufs testen** ausgeführt: Es werden die Nachrichten der letzten 14 Tage aufgelistet, die die Routine ausgelöst hätten, und nichts wird ausgeführt. Bei einem vollen Posteingang prüft sie die letzten paar Hundert Nachrichten und gibt an, wie weit zurück sie damit gekommen ist. Wenn deine Nachrichten erst später anfangen, etwa bei einem neu verbundenen Postfach, zeigt sie dir, ab wann. Mit **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte steht **Wann** und was passiert, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine dann tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis, was sie gelesen und was sie ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle bei ihm unter Lernen > Skills **Ausführen, wenn …**. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, sofern deine Formulierung keinen Dienst („auf Slack“, „per Mail“) oder Besprechungen („eine Besprechungseinladung“) nennt. Nenne eine Adresse oder Domain („alle bei acme.com“), um nur diese Nachrichten zu überwachen. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzuschränken.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie wird nie für importierte Nachrichten, die ersten Nachrichten eines neu verbundenen Kontos, deine eigenen Nachrichten oder Inhalte von The Machine ausgeführt, zum Beispiel einen Entwurf einer Routine.

Bei jedem Durchlauf bleibt sie im Bereich der Nachrichten, die sie ausgelöst haben: Sie liest nur die Nachrichten dieses Bereichs und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine als Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Einschätzung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Paketen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten innerhalb einer Unterhaltung lösen einen Durchlauf aus. Eine Unterhaltung, die bereits einen Durchlauf ausgelöst hat, startet 12 Stunden lang keinen weiteren. Eine Direktnachricht auf Slack zählt als eine Unterhaltung, ein Channel wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht und wird vom kleinen Modell gelesen. Wenn ein Durchlauf noch läuft, werden die neuen Nachrichten dabei berücksichtigt.

Auf der Karte steht, wie viele Durchläufe sie pro Tag startet: standardmäßig bis zu 50, außer du wählst eine andere Zahl. Unter „Ausführen, wenn …“ gibt es die Optionen „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sind alle Durchläufe des Tages aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird sie sofort wieder gestartet.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, dein Nutzungslimit und das tägliche Nutzungslimit der jeweiligen Routine. Ist dieses aufgebraucht, wird sie bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung wie „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** beginnt sie wieder mit den nächsten eingehenden Nachrichten.

## Vorlagen

Unter **Vorlagen** am unteren Rand von Routinen kannst du mit **Hinzufügen** eine vorgefertigte Routine aktivieren. Sie wird sofort einmal ausgeführt und danach jeden Morgen um 7:30 Uhr. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat. Auf der Karte steht wie bei jeder Routine ihre Formulierung. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen nicht aktiviert ist, erscheint über deinen Aufgaben eine Zeile. Das passiert bei mindestens 25 Newslettern pro Woche von mindestens 5 Absendern. In der Zeile steht, wie viele Newsletter eingegangen sind und was die Routine tun würde. Du kannst **Einschalten** oder **Nein danke** wählen.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie hier mit **Hinzufügen** aktiviert. Bei **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du schon einmal hattest, wird nie erneut angeboten.

Mit **Newsletter aufräumen** wird pro Bereich (Arbeit und Persönlich) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jeden Newsletter kannst du **Behalten** oder **Abmelden** wählen. Bei „Abmelden“ wird der Abmeldelink der Mailingliste mit einem Klick verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-Mail von deiner Adresse verschickt. Andernfalls meldet The Machine dich über die Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, eine Captcha-Prüfung lösen oder eine Auswahl treffen musst, steht der Grund in der Zeile. Wähle **Abmeldeseite öffnen**.

Möchtest du nur verhindern, dass eine Liste Aufgaben auslöst, aber ihre Mails behalten? Schreib im Chat zu einer dieser Mails: „Aus dieser Liste muss nichts als Aufgabe erstellt werden“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird pro Bereich eine Aufgabe mit Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede Mail kannst du **Spam** oder **Kein Spam** wählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam meist schon erkannt wurde, wenn du die Aufgabe öffnest. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Gmail, das wie bei einer gehosteten Machine nur mit Leseberechtigung verbunden ist, kann Mails nicht in den Spam verschieben. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, steht in der Vorlage **Mail verbinden** statt **Hinzufügen**.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in dem Thread selbst geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden dem Absender zugeordnet, nicht der Gruppe.

Ein Absender, den du als **Kein Spam** markiert hast, wird in diesem Postfach nicht noch einmal abgefragt. Wenn eine Mail von einem Absender, den du in der Aufgabe oder im Postfach als Spam markiert hast, wieder in diesem Postfach ankommt, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

**Spam** verschiebt nur diese Mail, nicht den Rest der Unterhaltung. Bei Mails über eine Gruppe oder Mailingliste wird jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine außerdem dabei, ähnliche Mails zu erkennen.

Erst wenn du die Auswahl in der Aufgabe bestätigst oder in [Talk](talk-live.md) zustimmst, wird etwas geändert. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und es wird nichts geändert. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Web nicht geladen. Der Absender kann also nicht sehen, dass du die Mail geöffnet hast.

Absender, über die du bereits entschieden hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du für jeden Absender eine Entscheidung getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist, und du kannst **Als erledigt markieren** wählen.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wichtigsten Newsletter-Beiträge in einer Aufgabe zusammengestellt. Zu jedem Beitrag steht in einer Zeile, warum er für dich interessant ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Die Zusammenfassung berücksichtigt nur Newsletter, nie Mails von Personen, Quittungen oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, markierst oder ungelesen archivierst, und deiner Auswahl **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Die Themen, nach denen sie sucht, findest du auf der Karte ihrer Routine unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene hinzufügen. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters. Anschließend stellt sie deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierung änderst, läuft sie wie jede andere Routine anhand deiner Formulierung.

Mit **Geburtstage** wird für jeden engen Kontakt, dessen Geburtstag heute ist, eine Aufgabe erstellt. Dazu gehören Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Für jede Person wird in der Regel verwendeten Unterhaltung ein kurzer Gruß entworfen, etwa im WhatsApp-Chat oder im E-Mail-Thread, und zwar in der jeweiligen Sprache. Der Gruß wird nur verschickt, wenn du ihn sendest. Wenn niemand Geburtstag hat, wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: aus Geburtstagsereignissen und dem Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie aus dem Geburtstagskalender von Outlook. Außerdem stammen sie aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch keiner dieser Orte Geburtstage enthält, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

Mit **Geburtstage aus Facebook importieren** kannst du, sobald Geburtstage aktiviert ist, in einer Aufgabe anbieten, die Geburtstagsseite von Facebook zu lesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde. Anschließend siehst du, wie viele Geburtstage gefunden wurden und welche Personen anhand ihres Vor- und Nachnamens zu Personen in deinem Graph passen. Namen, die mehreren Personen zugeordnet werden könnten, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der Seite der jeweiligen Person gespeichert: der Geburtstag und, wenn noch kein Foto vorhanden ist, das Facebook-Profilbild. Geburtstage und Bilder, die du dort selbst eingetragen hast, bleiben erhalten. Bereits vorhandene Fotos werden nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Routine liest die Seite nicht von selbst erneut. Tippe dazu in der Aufgabe auf **Erneut importieren**. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbstständig. The Machine meldet dich nie an.

Freunde, die niemand in deinem Graph hat, werden mit einigen Namen gezählt. Mit **Alle als persönliche Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern. Jeder Kontakt erhält einen Namen und Geburtstag und wird nie für eine Work Fleet freigegeben. Übersprungen werden Personen, deren Namen bereits jemand in deinem Graph hat, sowie Personen, die du endgültig gelöscht hast. Geburtstags-Erinnerungen erhältst du weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nachdem du auf **Erneut importieren** getippt hast.

Mit **Abos und Testphasen** werden einmal im Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen gelesen. Deine Abos werden in einer Aufgabe zusammengefasst. Für jedes Abo stehen die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wird nichts gefunden, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wirst du nicht noch einmal gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** wird die Kündigungsseite geöffnet oder ein Entwurf erstellt, in dem um die Kündigung gebeten wird. Dieser wird erst verschickt, wenn du ihn sendest. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob eine Testphase oder Verlängerung innerhalb der nächsten 7 Tage abgerechnet wird. In diesem Fall wird eine Aufgabe erstellt.

Damit die Routine etwas auf der Website erledigt, etwa zu einem kostenlosen Tarif wechselt, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

Mit **In Kontakt bleiben** wirst du hin und wieder daran erinnert, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du selbst über mehrere Monate regelmäßig hin und her schreibst. Über **Jemand anderes** kannst du weitere Personen in deinem Graph anhand ihres Namens oder ihrer Adresse suchen. Mit Enter fügst du den besten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden nicht angezeigt. Mit × kannst du jemanden entfernen.

Eine Erinnerung kommt nur dann, wenn du dich deutlich länger als sonst nicht gemeldet hast und es etwas Konkretes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Neuigkeiten mit einem Datum in der Zukunft, etwa ein Umzug nächsten Monat, werden kurz nach diesem Datum mit den neuesten Nachrichten erneut geprüft. Daraus entsteht eine Aufgabe mit dem Grund und einem kurzen Entwurf in der Unterhaltung, die du normalerweise nutzt, und in der Sprache der Person. Die Nachricht wird nur verschickt, wenn du sie sendest. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine verschickt höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. Personen, mit denen du dich erst vor Kurzem ausgetauscht hast, werden nicht berücksichtigt. Mit **Nicht nötig** wird für die betreffende Person länger gewartet. Bei jeder weiteren Auswahl wird dieser Zeitraum länger.

Die Routine löst nie eine Benachrichtigung aus und bleibt im persönlichen Bereich. Sie wird nie für eine Work Fleet freigegeben, basiert nie auf Arbeit (Inhalte aus deinen Work-Konten oder ein Versprechen oder eine Tatsache über die Arbeit) und erstellt den Entwurf außerhalb der Arbeit, wenn es dort eine Unterhaltung gibt.

Mit **Gebrauchte Fundstücke** wird eine Suche auf einer Gebrauchtwaren-Plattform überwacht, zum Beispiel Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du eigene Filter ergänzen, etwa „unter 300, maximal 30 km entfernt, ohne ‚Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du die Routine erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach noch nicht angezeigten Angeboten. Preis, Entfernung und ausgeschlossene Wörter werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand sowie anhand der Bewertungen, der Bewertungspunktzahl und des Alters des Kontos den Verkäufer. Die passenden Angebote erscheinen in einer Aufgabe, jeweils mit Foto, Titel, Preis und einem einzeiligen Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl steigt und du wirst erneut benachrichtigt, denn gute Angebote sind schnell weg. Sobald du die Aufgabe als erledigt markierst, beginnt für das nächste Fundstück eine neue. Ein Durchlauf ohne passende Angebote ändert nichts.

Die Routine arbeitet sparsam und höflich: pro Durchlauf wird die Suche einmal gelesen und es werden höchstens 6 Angebote geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI mit einem Foto. Beim ersten Durchlauf werden die neuesten Angebote geprüft und der Rest als bereits gesehen erfasst. Bei späteren Durchläufen werden nur neue Angebote berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Lesen verhindert, weist eine Aufgabe darauf hin. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut gelesen. The Machine meldet sich nie für dich an und löst nie Prüfungen. Sie kontaktiert, bietet oder kauft auch nie etwas bei einem Verkäufer.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder neue Filter eingeben. Mit **Zeitpunkt ändern** kannst du den Rhythmus ändern, etwa auf „alle 6 Stunden“.

Mit **Nachbestellungen** werden Bestellbestätigungen von Online-Shops in deinen Mails gelesen. Die Routine erkennt, was du wiederholt kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn der nächste Kauf wahrscheinlich ansteht, wird eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem Datum des letzten Kaufs erstellt.

Mit **Im Geschäft zur Kasse gehen** wird [der Bezahlvorgang im Shop](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine eine passende Übereinstimmung bestätigen kann. Andernfalls wird die Seite des Artikels geöffnet. Prüfe die Bestellung und bezahle auf der Website des Shops. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Bei einem einmaligen Kauf oder einer ungewöhnlich langen Lücke wird keine Aufgabe erstellt. Derzeit werden Shops unterstützt, die Shopify nutzen. Deine KI liest nur neue Bestellmails dieser Shops und stellt pro Durchlauf eine kurze Frage. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Mit **Punkte verbinden** werden einmal pro Woche deine aktuellen Threads nebeneinander gelesen. Die Routine sucht nach Dingen, die erst erkennbar sind, wenn einzelne Threads miteinander verbunden werden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die verbundenen Nachrichten und enthält einen fertigen Entwurf oder Plan. Arbeit und Persönliches werden nie miteinander vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine Aufgabe erstellt. Einmal verbundene Threads werden nicht erneut verknüpft. Wenn eine Woche nichts Eindeutiges ergibt, steht **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. So benötigt die Routine pro Woche nur einige kurze Fragen an deine KI. Mit **Jetzt ausführen** wird sie sofort ausgeführt. Mit **Ausprobieren** unter **Bearbeiten** siehst du, was sie erstellen würde, ohne dass Aufgaben angelegt werden.

Mit **Was hat sich geändert?** werden jede Woche neue Nachrichten mit älteren verglichen, in deinen Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und mehr), auch über verschiedene Dienste hinweg. Eine WhatsApp-Nachricht kann also ändern, was vor Monaten in einer Mail stand. Arbeit und Persönliches werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar. Sie wird nur auf Machines, auf denen sie aktiviert wurde, unter Vorlagen angezeigt.

Ein von dir veröffentlichtes Feature könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr gilt.

In der Aufgabe steht klar, was sich geändert hat und womit es verglichen wurde, etwa „Acme sagt jetzt, dass der Export verfügbar ist; in der Mail vom März hieß es, er fehle“ oder „deine WhatsApp-Nachricht vom März“. Dazu werden beide Nachrichten und ein Entwurf oder Vergleich angezeigt.

Es wird nichts automatisch verschickt. Check-ins, Jubiläen, Newsletter und Neuigkeiten ohne Änderungen führen nicht zu einer Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn ein weiteres Update eingeht. Es wird nur eine Stichprobe geprüft und es werden höchstens vier Aufgaben pro Woche erstellt. Daher kann ein Treffer übersehen werden. Mit **Stoppen** wird die Prüfung beendet.

Mit **Entdeckungen** wird einmal pro Woche im Web nach Dingen gesucht, die deine Arbeit verändern könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Routine berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, ihre Erkenntnisse über dich und deine Interessen in der Zusammenfassung. Häufig wird nichts gefunden. Dann wird keine Aufgabe erstellt.

Arbeit und Persönliches werden getrennt betrachtet. Jede Entdeckung erscheint im jeweiligen Bereich als unauffällige Aufgabe mit einer kurzen Erklärung und Links zu den Quellen. Dieselbe Sache wird nicht zweimal innerhalb einer Woche gesucht, und dieselbe Seite wird dir nicht zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche beeinflussen. Zwei Entdeckungen zum selben Thema beenden die Suche danach. Mit **Ausführen** bei einer Entdeckung werden nur Inhalte gelesen und Entwürfe erstellt. Anmeldungen und Nachrichten warten auf deine Zustimmung.

Bei der Suche werden nur einfache englische Wörter, Begriffe aus den Themen deiner Zusammenfassung und „dieses Jahr“ oder „nächstes Jahr“ verwendet, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Routine läuft aber weiterhin mit eigenem Code, und die Formulierungen ändern nie, welche Inhalte eine Suche senden darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Sobald es erreicht ist, wird der Durchlauf beendet.

Solange die Routine einer Vorlage deren Formulierung beibehält, läuft sie mit eigenem Code und verbraucht nicht dein KI-Kontingent. Spam aufräumen listet zuerst neue Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. In Kontakt bleiben fragt nur zu den ein oder zwei ausgewählten Personen nach. Ein neuer Name ändert daran nichts. Sobald du die Formulierung änderst, läuft sie wie jede Routine anhand deiner Formulierung.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl pro Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf statt einer Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** wird die ursprüngliche Formulierung wiederhergestellt.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, etwa deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Für jedes Ergebnis steht **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Webadressen und bekannte Websites. Nie öffnen sie eine Adresse, die eigens erstellt wurde, um gelesene Inhalte zu übertragen. Nur eine Vorlage kann Mails ändern, und auch dann nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine als letzten Schritt einen Beitrag oder eine Nachricht erstellen soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, etwa **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf erhältst du ihn als Aufgabe zur Freigabe. Ein Probelauf zeigt den Entwurf nur an.

Der Name beschreibt, worum es geht und wohin der Inhalt kommt. Über **Aus deiner Routine** darunter kannst du die Routine öffnen. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die entsprechende Seite.

Die Aufgabe wird dem Bereich des Kontos zugeordnet, von dem aus der Inhalt verschickt wird. Ein Beitrag für das X-Konto deines Unternehmens wird zum Beispiel dem Bereich „Arbeit“ zugeordnet. Du musst die Aufgabe daher nie verschieben.

Ein Durchlauf kann deine aktivierten [Skills](skills.md) verwenden, passend zur Aufgabe der Routine. Nur Skills, die dazu passen, werden vollständig gelesen. Im Ergebnis werden sie unter **Verwendet:** aufgeführt. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb der Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau zusammengeklappt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau öffnest du das vollständige Ergebnis.

Bei jedem Durchlauf ist das letzte Ergebnis bekannt. So kann die Routine angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbstständig ein Rezept für wiederkehrende Prüfschritte erstellen, etwa dafür, welche Mails oder GitHub-Änderungen sie ansehen soll. Bei den nächsten Durchläufen werden diese Schritte zuerst mit einfachem Code ausgeführt. Die KI wählt dann nur noch aus, was wichtig ist, und schreibt das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine die Inhalte selbst und repariert es. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste Durchlauf wird einmal ausgeführt. Jedes Datum wird genau einmal ausgeführt, auch nach einem Neustart.

Routinen werden nacheinander ausgeführt und warten, wenn dein KI-Kontingent knapp ist, wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** wird die Routine sofort gestartet, noch vor den geplanten Durchläufen. Sobald das Ergebnis bereit ist, erscheint es auf der Karte. Wenn ein Durchlauf hängen bleibt oder an dem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Durchlauf wird es erneut versucht.

Wenn ein Durchlauf durch einen Neustart, eine verlorene Verbindung oder einen überlasteten KI-Dienst unterbrochen wird, versucht deine Machine es am selben Tag erneut: nach 1, 10, 30 und 120 Minuten sowie dann, wenn dein KI-Kontingent wieder Platz bietet. Auf der Karte steht, wann es weitergeht. Es bleibt der eine Durchlauf für diesen Tag, du erhältst also nie zwei Ergebnisse. Möchtest du nicht warten? Tippe auf **Jetzt ausführen**.

Wenn es weiterhin nicht klappt oder der Tag vorbei ist, steht der Grund auf der Karte. Mit **Jetzt ausführen** kannst du den Durchlauf erneut starten. Bei einer Routine, die durch ein Ereignis ausgelöst wird, heißt die Schaltfläche **Erneut ausführen**.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Ausführungszeitpunkt und bisherige Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** legst du einen neuen Rhythmus in deinen eigenen Worten fest, etwa „jeden Werktag um 8“. Beide Ansichten bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb abbrechen.

Mit **Ausprobieren** unter **Bearbeiten** wird die neue Formulierung einmal ausgeführt und das Ergebnis dort angezeigt. Die Routine bleibt unverändert, bis du auf **Speichern** tippst.

Mit **Pausieren** werden die Durchläufe bis zu **Fortsetzen** auf der Karte angehalten. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht ausgeführt. Mit **Stoppen** wird eine Routine endgültig beendet.

Es können bis zu 20 Routinen eingerichtet werden, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** wählst oder im Chat der Routine schreibst und deine Anmerkung für alle Durchläufe gelten soll, etwa „nie Emojis verwenden“, wird dir **Auch die Routine ändern** angeboten. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Du siehst, was sich an der Formulierung der Routine ändert. Geändert wird sie erst, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Bei einer Korrektur, die nur den aktuellen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in deinen eigenen Worten, was die Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine bereits Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, und zwar in dessen Ordner oder, wenn keiner angegeben ist, in deinem Home-Ordner. Die Ausführung dauert höchstens so viele Sekunden, wie festgelegt sind. Die ausgegebenen Inhalte werden an den Durchlauf weitergegeben. Ohne weitere Formulierung bilden sie das Ergebnis.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite fehlt. Wenn ja, wirst du einmal benachrichtigt und die Routine wartet. Öffne sie, um das Problem zu beheben. Sobald die Einrichtung wieder funktioniert, werden automatische Durchläufe fortgesetzt. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei Fehlversuchen.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe übergeben. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung. Wenn ein Befehl unter „Daten holen“ fehlschlägt, wird es genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Es sind keine Pipes oder Variablen möglich. Die Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Probelauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt und darauf hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Da eine Routine nie etwas sendet, sollte ein Skriptschritt nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du zuvor geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie, ohne sie zu ändern, und bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Korrekturen am Job bleiben erhalten, gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder Inhalte gelesen hat, die ein Skript gesammelt hat, werden sie als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird nicht noch einmal nach diesem Job gefragt. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen unter „Aufgaben“ als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine anpassen. Mit **Erneut ausführen** wird er jetzt mit der aktuellen Formulierung ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Dabei wird nur gelesen. Jeder Tipp führt einen Durchlauf aus und das neue Ergebnis ersetzt das alte.

Wenn der Chat einer Aufgabe zuvor einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten, mit einem Link zu dieser Aufgabe. Mit **Hinzufügen** wird der alte Job im selben Schritt ausgeschaltet, damit nichts doppelt läuft.

Gleichzeitig werden höchstens drei weitere Vorschläge angezeigt. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Er wird erst ausgeschaltet, wenn du auf **Ausschalten** tippst. In OpenClaw kannst du ihn wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Gewohnheiten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und bietet sie unter **Vorgeschlagen** als Routine an, auch ohne OpenClaw. Sie sucht nach:

- derselben Anfrage, die du mindestens dreimal hintereinander stellst, etwa „fasse die offenen Support-Tickets zusammen“ jeden Montag;
- einer Mail, die du regelmäßig verschickst, etwa einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche eingehen;
- einem viel genutzten Slack-Channel, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, etwa Mails von Schule oder Verein an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung spart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, etwa einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag beschreibt, was erkannt wurde, etwa „Viermal hintereinander gefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Der Vorschlag wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Support- oder Entwicklungsübersicht, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die speziell für dich relevant und eindeutig nützlich sind. Eine Nachrichtenzusammenfassung basiert zum Beispiel nur auf deinen eigenen Newslettern, nie auf allgemeinen Nachrichten. Wenn nichts passt, wird kein Vorschlag angezeigt.

Die Routine prüft höchstens einmal am Tag und zeigt ohne Benachrichtigung höchstens einen neuen Vorschlag pro Woche an. Mit **Nein danke** wird der Vorschlag nicht noch einmal angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden. Arbeit und Persönliches werden also nicht vermischt. Alles bleibt auf deiner Machine. Aufgaben, die du regelmäßig abschließt, werden stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Es kommt darauf an, wer die Arbeit jeweils erledigt. Wenn du sie erledigst, wird sie mit einer [wiederkehrenden Aufgabe](recurring.md) erneut angezeigt. Wenn deine Machine sie erledigt, ist es eine Routine, auch wenn du den Entwurf anschließend noch freigibst. Wenn du im Chat darum bittest, wählt sie die passende Option. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „sag mir jeden Freitag, welche Deals eingeschlafen sind“.
