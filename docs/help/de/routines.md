---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: aa968314cfad718c
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was die Routine wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft die Routine um 8:00 Uhr. Als Uhrzeit gilt die Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Probelauf gestartet. So siehst du das Ergebnis, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und ergänze, was zu tun ist: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung ergänzen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in mein Tabellenblatt eintragen“.

Beim Probelauf wird der **Anhand des Verlaufs testen**-Test ausgeführt: Er listet die Nachrichten der letzten 14 Tage auf, die die Routine gestartet hätten. Dabei wird nichts ausgeführt. Bei einem vollen Posteingang werden die neuesten paar Hundert Nachrichten geprüft. Die Routine gibt an, wie weit sie damit zurückgekommen ist. Wenn deine Nachrichten erst später beginnen, etwa bei einem neu verbundenen Postfach, zeigt sie an, wo sie anfangen. Mit **Anhand des Verlaufs testen** auf der Routinenkarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und die Beschreibung der Routine statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine tatsächlich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was sie gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Wenn du auf diese Weise einen Skill ausführen möchtest, wähle ihn unter „Lernen“ > „Skills“ mit **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine prüft Mails und Chats, sofern du in deiner Beschreibung keinen Dienst nennst („in Slack“, „per E-Mail“) oder keine Meetings erwähnst („eine Meeting-Einladung“). Nenne eine Adresse oder Domain („alle bei acme.com“), um nur diese zu überwachen. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Sie prüft nur Nachrichten, die eingehen, nachdem du die Routine hinzugefügt oder fortgesetzt hast. Sie läuft nie für importierte Nachrichten, für Nachrichten, die beim erstmaligen Verbinden eines Kontos hereinkommen, für deine eigenen Nachrichten oder für Inhalte, die The Machine erstellt hat, zum Beispiel den Entwurf einer Routine.

Jeder Durchlauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Einfache Prüfungen kommen zuerst: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Beschreibung eine Einschätzung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Stapeln und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einer Unterhaltung starten gemeinsam einen Durchlauf. Eine Unterhaltung, die bereits einen Durchlauf gestartet hat, startet 12 Stunden lang keinen weiteren. Eine Slack-Direktnachricht zählt als eine Unterhaltung, ein Kanal wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, die das kleine Modell liest. Ein Durchlauf, der noch wartet, nimmt neue Nachrichten mit auf.

Auf der Karte steht, wie viele Durchläufe die Routine pro Tag startet: bis zu 50, außer du wählst eine andere Zahl. Unter **Zeitpunkt ändern** findest du „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Wenn das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, läuft die Routine sofort weiter.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem hat jede Routine ein eigenes tägliches Nutzungslimit. Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Beschreibung mit „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** läuft sie ab den Nachrichten weiter, die danach eingehen.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat). Auf der Karte steht wie bei jeder Routine ihre Beschreibung. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ ausgeschaltet ist (mindestens 25 pro Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben eine Zeile mit der Anzahl und der Beschreibung der Aktion. Dort gibt es **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf die gleiche Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell als Spam markiert hast. Mit **Einschalten** wird die Routine hinzugefügt, wie mit **Hinzufügen** hier. Mit **Nein danke** wird sie nicht mehr angeboten. Eine Vorlage, die du schon einmal hattest, wird nie wieder angeboten.

Mit **Newsletter aufräumen** wird für jeden Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden wird der Link zum Ein-Klick-Abmelden der Mailingliste verwendet oder eine Abmelde-Mail von deiner Adresse gesendet, wenn das Senden aktiviert ist. Andernfalls meldet The Machine dich über die Seite der Mailingliste in ihrem eigenen Browser ab. Falls du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, bleibt das dir überlassen. In der Zeile steht der Grund und **Abmeldeseite öffnen**.

Möchtest du nur verhindern, dass eine Mailingliste Aufgaben erstellt, aber ihre Mails behalten? Schreib im Chat zu einer Mail dieser Liste: „Für diese Liste muss keine Aufgabe erstellt werden“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst dadurch nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit Mails von unbekannten Absendern erstellt, die wie Spam aussehen. Bei jeder Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner und Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam meist schon erkannt ist, bevor du ihn siehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Ein schreibgeschütztes Gmail-Konto, wie auf einer gehosteten Machine, kann Mails nicht in den Spam verschieben. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in diesem Thread selbst geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden der schreibenden Person zugeordnet, nicht der Gruppe.

Bei einem Absender, den du als **Kein Spam** markiert hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail eines Absenders, den du in der Aufgabe oder im Postfach als Spam markiert hast, wieder in diesem Postfach ankommt, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

Mit **Spam** wird nur diese Mail verschoben, nie der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine ebenfalls, ähnliche Mails zu erkennen.

Erst wenn du die Auswahl in der Aufgabe bestätigst oder im Chat mit [Talk](talk-live.md) zustimmst, ändert sich etwas. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass du die Mail geöffnet hast.

Absender, zu denen du dich entschieden hast, werden nicht noch einmal abgefragt. Wenn an einem Tag keine Newsletter oder Spam eingehen, wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du dich zu allen Absendern entschieden hast, zeigt die Aufgabe an, dass sie abgeschlossen ist, und enthält **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** werden einmal täglich die wenigen Newsletter-Beiträge ausgewählt, die deine Zeit wert sind, und in einer Aufgabe gesammelt. Bei jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, nie Mails von Personen, Quittungen oder Absendern, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand dessen, was du öffnest, markierst oder ungelesen archivierst, und über **Mehr davon** und **Weniger davon** bei jedem ausgewählten Beitrag. Die Themen, nach denen sie auswählt, stehen auf der Routinenkarte unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene Themen hinzufügen. Themen mit gestrichelter Linie hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie sendet nie eine Benachrichtigung.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Beschreibung änderst, läuft die Routine wie jede andere anhand deiner Beschreibung.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt: für Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Zu jedem Geburtstag gibt es einen kurzen Grußentwurf in der Sprache der Person. Er wird dort vorbereitet, wo ihr normalerweise miteinander sprecht, zum Beispiel in ihrem WhatsApp-Chat oder eurem E-Mail-Thread. Der Gruß wird nur gesendet, wenn du ihn abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Google-Geburtstagsereignisse und dem Geburtstagskalender, der jeden Morgen gelesen wird, auch wenn er nicht synchronisiert ist, sowie dem Outlook-Geburtstagskalender), aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch keiner dieser Orte Geburtstage enthält, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Sie zeigt an, wie viele Geburtstage sie gefunden hat und welche Personen anhand ihres Vor- und Nachnamens zu Personen in deinem Graph passen. Namen, die mehrere Personen haben, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der Personen gespeichert. Bei Personen ohne Foto wird auch ihr Facebook-Profilbild übernommen. Geburtstage oder Bilder, die du dort einträgst, bleiben erhalten. Vorhandene Fotos werden nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Routine liest die Seite nicht von selbst erneut aus. Tippe dazu in der Aufgabe auf **Erneut importieren**. Der Browser muss bei Facebook angemeldet sein. Falls das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbst aus. The Machine meldet dich nie selbst an.

Freunde, zu denen es in deinem Graph keine Person gibt, werden gezählt und mit einigen Namen aufgeführt. Mit **Alle als persönliche Kontakte hinzufügen** werden sie auf einmal hinzugefügt, auch nach dem Speichern. Jeder Kontakt erhält einen Namen und Geburtstag und wird nie mit einem Work Fleet geteilt. Namen, die bereits eine Person in deinem Graph hat oder die eine dauerhaft gelöschte Person hatte, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

Mit **Abos und Testphasen** werden einmal im Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen gelesen und deine Abos in einer Aufgabe aufgeführt: die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wirst du nicht noch einmal gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** wird die Kündigungsseite geöffnet oder ein Entwurf erstellt, in dem um die Kündigung gebeten wird. Er wird nur gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine jeden Tag, ob innerhalb der nächsten 7 Tage eine Testphase oder Verlängerung abgerechnet wird. Dann erstellt sie eine Aufgabe.

Wenn die Kündigung auf der Website erledigt werden soll, zum Beispiel mit einem Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung. The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Mehr dazu unter [Ausführen](do-it.md).

Mit **In Kontakt bleiben** wirst du ab und zu daran erinnert, dich bei einer Person zu melden, die dir nahesteht, aber nur, wenn es einen konkreten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du über mehrere Monate selbst regelmäßig hin und her geschrieben hast. Tippe auf **Jemand anderes**, um im Graph nach weiteren Personen anhand ihres Namens oder ihrer Adresse zu suchen. Mit Enter wird der beste Treffer hinzugefügt, mit Esc wird die Suche geschlossen. Arbeitskontakte und Kolleginnen und Kollegen werden nicht angezeigt. Mit × kannst du jemanden entfernen.

Eine Erinnerung gibt es nur, wenn ihr viel länger als sonst nicht gesprochen habt und es etwas Konkretes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Datum erneut die neuesten Nachrichten. Daraus wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf in der Sprache der Person. Der Entwurf wird nur gesendet, wenn du ihn abschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und höchstens eine pro Person und Monat. Personen, mit denen du vor Kurzem gesprochen hast, werden nicht berücksichtigt. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine bei dieser Person länger. Mit jeder weiteren Auswahl wartet sie noch länger.

Die Routine sendet nie eine Benachrichtigung und bleibt in Personal. Sie wird nie mit einem Work Fleet geteilt, beruht nie auf Arbeit (also auf Dingen, die deine Work-Konten erreicht haben, oder einem Versprechen oder Fakt über die Arbeit) und erstellt, wenn möglich, einen Entwurf in einer Unterhaltung außerhalb der Arbeit.

Mit **Gebrauchte Fundstücke** wird eine Suche auf einer Gebrauchtwaren-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace überwacht. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du eigene Filter ergänzen, etwa „unter 300, im Umkreis von 30 km, keine Angebote mit ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und Wörter, die du ausgeschlossen hast, werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung sowie den Verkäufer anhand seiner Bewertungen, Sterne und Kontodauer. Gute Angebote erscheinen in einer Aufgabe, jeweils mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl erhöht sich und du erhältst erneut eine Benachrichtigung. Gute Angebote sind schnell weg. Sobald du die Aufgabe als erledigt markierst, wird für das nächste Fundstück eine neue erstellt. Wenn ein Durchlauf nichts Gutes findet, ändert sich nichts.

Die Routine geht sparsam mit der Website um und bleibt günstig: pro Durchlauf wird die Suche einmal ausgelesen, höchstens 6 Angebote werden mit einer Pause dazwischen geöffnet und über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Für jede Prüfung wird deiner KI eine kurze Frage zu einem Foto gestellt. Beim ersten Durchlauf werden die neuesten Angebote geprüft und der Rest als bereits gesehen markiert. Spätere Durchläufe zeigen dann nur neue Angebote.

Wenn die Website dich auffordert, dich anzumelden, eine Roboterprüfung anzeigt oder das Auslesen verhindert, informiert dich eine Aufgabe. Mit **Öffnen** kannst du dir die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie selbst an und löst keine Prüfungen für dich. Sie kontaktiert auch keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Routinenkarte kannst du eine neue Adresse oder neue Filter eingeben. Über **Zeitpunkt ändern** lässt sich ein anderer Rhythmus festlegen, etwa „alle 6 Stunden“.

Mit **Nachbestellungen** werden Bestellbestätigungen von Online-Shops in deinen Mails gelesen. Die Routine erkennt, welche Produkte du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn der nächste Kauf wahrscheinlich ansteht, erstellt sie eine Aufgabe mit dem Produkt, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum.

Mit **Im Geschäft zur Kasse gehen** wird der [Warenkorb des Geschäfts](shop.md) mit demselben Produkt und derselben Menge geöffnet, sofern The Machine eine passende Übereinstimmung bestätigen kann. Andernfalls wird die Produktseite geöffnet. Prüfe deine Bestellung und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Produkts in gleichmäßigen Abständen. Bei einem einmaligen Kauf oder einem ungewöhnlich langen Abstand wird keine Aufgabe erstellt. Zurzeit liest sie Shops, die Shopify verwenden. Deine KI liest nur neue Bestellmails dieser Shops und stellt pro Durchlauf eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du das Produkt erneut bestellst, wird die offene Aufgabe geschlossen.

Mit **Punkte verbinden** werden einmal pro Woche deine aktuellen Threads nebeneinander gelesen, um Zusammenhänge zwischen getrennten Unterhaltungen zu finden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung, oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die Nachrichten, die sie miteinander verknüpft, und enthält einen passenden Entwurf oder Plan. Arbeit und Personal werden nie vermischt. Bei einem unsicheren Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine Aufgabe erstellt. Threads, die bereits einmal miteinander verknüpft wurden, werden nicht noch einmal verknüpft. Wenn die Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut geprüft. Eine Woche kostet deine KI daher nur einige kurze Fragen. Mit **Jetzt ausführen** wird die Routine sofort gestartet. Mit **Ausprobieren** unter **Bearbeiten** kannst du sehen, was sie erstellen würde, ohne Aufgaben zu erstellen.

Mit **Was hat sich geändert?** werden jede Woche neue Nachrichten mit älteren verglichen, in deinen Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und anderen Diensten), auch dienstübergreifend: Eine WhatsApp-Nachricht kann ändern, was eine E-Mail vor Monaten ausgesagt hat. Arbeit und Personal werden nie miteinander verglichen. Die Routine ist noch nicht für alle verfügbar. Sie wird nur auf Machines, auf denen sie aktiviert wurde, unter „Vorlagen“ angezeigt.

Ein von dir veröffentlichtes Feature könnte den Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr zutrifft.

In der Aufgabe steht klar, was sich geändert hat und womit es verglichen wird, etwa „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail vom März stand, dass er noch fehlt“ oder „deine WhatsApp-Nachricht vom März“. Beide Nachrichten sowie ein Entwurf oder Vergleich sind enthalten.

Es wird nichts automatisch gesendet. Check-ins, Jahrestage, Newsletter und Nachrichten ohne Änderungen erstellen keine Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn eine weitere Aktualisierung eingeht. Die Routine prüft eine Stichprobe und erstellt höchstens vier Aufgaben pro Woche. Deshalb kann sie etwas übersehen. Mit **Stoppen** wird die Prüfung beendet.

Mit **Entdeckungen** wird einmal pro Woche im Web nach Dingen gesucht, die deine Arbeit beeinflussen könnten: einem Zuschuss oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Suche berücksichtigt deine Projekte, seit Tagen offene Aufgaben, Erkenntnisse über dich und die Themen deiner Zusammenfassung. Nichts zu finden ist normal. Dann wird keine Aufgabe erstellt.

Arbeit und Personal werden getrennt betrachtet. Jede Entdeckung erscheint in ihrem jeweiligen Bereich als unaufdringliche Aufgabe mit einer kurzen Erklärung und Links zu den Quellen. Die Routine sucht nie zweimal pro Woche nach demselben Thema und zeigt dir eine Seite nie zweimal. Mit **Nicht nötig** und einer Begründung kannst du die Suche beeinflussen. Zwei Entdeckungen zum selben Thema beenden die Suche danach. Mit **Ausführen** wird eine Entdeckung nur gelesen und ein Entwurf erstellt. Eine Anmeldung oder ein Versand wartet auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Wörter aus den Themen deiner Zusammenfassung und dieses oder das nächste Jahr übermittelt, etwa „small software firm innovation grant“. Alle anderen Angaben werden weggelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Suchbegriffe beeinflussen, wonach gesucht wird. Die Routine läuft aber weiterhin mit ihrem eigenen Code. Sie ändern nie, was eine Suche übermitteln darf.

Die Suchen laufen über die Websuche, die deine Machine bereits verwendet. Jeder Durchlauf hat ein Limit für Suchanfragen und KI-Nutzung und wird beendet, sobald es erreicht ist.

Solange die Routine einer Vorlage die Formulierungen der Vorlage verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. (Bei „Spam aufräumen“ werden neue Mails unbekannter Absender zuerst mit Code aufgelistet. Nur wenn es solche Mails gibt, wird deiner KI eine kurze Frage gestellt. „In Kontakt bleiben“ stellt nur Fragen zu den ein oder zwei ausgewählten Personen.) Wenn du den Namen der Routine änderst, bleibt das so. Sobald du ihre Formulierungen änderst, läuft sie wie jede andere Routine anhand deiner Beschreibung.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, keine einzelne Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** kannst du die ursprünglichen Formulierungen wiederherstellen.

## Was eine Routine macht

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Meetings und den Graph, und stellt das Ergebnis auf der Seite „Routinen“ bereit. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden keine Nachrichten, antworten nicht, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder über eine Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine Adresse, die eigens erstellt wurde, um gelesene Inhalte zu übertragen. Nur eine Vorlage kann Mails ändern, und auch nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine als letzten Schritt einen Beitrag oder eine Nachricht erstellen soll, führt sie alle Schritte bis dahin aus und zeigt den Entwurf, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf erhältst du dafür eine Aufgabe, die du bestätigen kannst. Bei einem Probelauf wird der Entwurf nur angezeigt.

Der Name der Routine beschreibt, worum es geht und wo das Ergebnis erscheint. Über **Aus deiner Routine** darunter wird die Routine geöffnet. Die Schaltfläche benennt den nächsten Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du kannst ihn über das Ergebnis veröffentlichen. Wenn The Machine das nicht für dich übernehmen kann, öffnet die Schaltfläche dort die passende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, über das sie ausgeführt wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Du wirst also nie gebeten, sie zu verschieben.

Ein Durchlauf kann passende [Skills](skills.md) verwenden, die aktiviert sind. Welche Skills ausgewählt werden, hängt von der Aufgabe der Routine ab. Nur passende Skills werden vollständig gelesen. Unter **Verwendet:** werden sie im Ergebnis aufgeführt. Ein Skill lässt eine Routine nie etwas senden oder ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb der Vorschläge. Lange Ergebnisse werden als kurze Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen darauf wird das ganze Ergebnis geöffnet.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt, damit die Routine sagen kann, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für gleichbleibende Leseaufgaben erstellen, etwa dafür, welche Mails oder GitHub-Änderungen zu prüfen sind. Bei späteren Durchläufen wird das zuerst mit einfachem Code erledigt. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert es mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbst und passt es an. Das Rezept wird im Menü ⋯ unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste wird einmal ausgeführt. Jedes Datum wird auch nach einem Neustart nur einmal ausgeführt.

Routinen laufen nacheinander und warten, wenn das Nutzungslimit deines KI-Tarifs fast erreicht ist, genau wie andere Hintergrundaufgaben. Mit **Jetzt ausführen** wird eine Routine sofort gestartet, noch vor geplanten Durchläufen. Das Ergebnis erscheint auf der Karte, sobald es fertig ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er nicht geklappt hat. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Die Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Beschreibung. Der Zeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten festlegen, etwa „jeden Werktag um 8 Uhr“. Beide Ansichten enthalten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb abbrechen.

Unter **Bearbeiten** kannst du mit **Ausprobieren** die neue Beschreibung einmal ausführen und das Ergebnis dort anzeigen. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe bis zur Auswahl von **Fortsetzen** auf der Karte angehalten. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht ausgeführt. Mit **Stoppen** wird die Routine endgültig beendet.

Es sind höchstens 20 Routinen möglich, auch pausierte zählen dazu. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder in ihrem Chat schreibst und deine Nachricht für alle Durchläufe gedacht ist, zum Beispiel „nie Emojis verwenden“, wird **Auch die Routine ändern** angeboten. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Es wird angezeigt, was sich an der Beschreibung der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Bei einer Korrektur, die nur diesen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in eigenen Worten, was die Routine tun soll. Deine Machine kümmert sich um den Rest.

Für fortgeschrittene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, sobald eine Routine Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, in dessen Ordner (oder, wenn keiner angegeben ist, in deinem Home-Ordner) und höchstens für die festgelegte Anzahl Sekunden. Die Ausgabe wird an den Durchlauf übergeben. Wenn keine Beschreibung vorhanden ist, wird die Ausgabe zum Ergebnis.

Nachdem zwei Durchläufe auf dieselbe Weise fehlgeschlagen sind, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite nicht gefunden wurde. Wenn ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Zeitüberschreitungen im Browser und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei Fehlversuchen.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe verwendet. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung. Wenn ein Befehl unter „Daten holen“ fehlschlägt, wird es genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Probelauf und bei **Ausprobieren** wird auch der Befehl unter „Daten holen“ ausgeführt. Das wird angezeigt. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Korrekturen am Job bleiben erhalten. Was der Job gesendet oder veröffentlicht hat, wird weggelassen. Hat ein Job ein Skript ausgeführt oder die von einem Skript-Job gesammelten Inhalte gelesen, werden diese als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nicht noch einmal angeboten. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen auf der Seite „Aufgaben“ als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine ändern. Mit **Erneut ausführen** wird er mit der aktuellen Beschreibung sofort erneut ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Es wird nur gelesen. Jeder Tipp startet einen einzelnen Durchlauf und dessen neues Ergebnis ersetzt das alte.

Gleichzeitig warten höchstens drei Vorschläge. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?** Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie sucht nach:

- derselben Anfrage mindestens drei Mal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer regelmäßig von dir gesendeten Mail, zum Beispiel einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche eingehen;
- einem geschäftigen Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln immer wieder an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung für die Person erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, zum Beispiel einer monatlichen Genehmigung für dieselbe Person.

Jeder Vorschlag beschreibt, was die Routine erkannt hat, zum Beispiel „4 Mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Die Routine wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst. Denk etwa an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen wird nur, was auf dich zugeschnitten und eindeutig nützlich ist: eine Nachrichtenzusammenfassung etwa nur für deine eigenen Newsletter, nie eine allgemeine. Wenn nichts passt, wird kein Vorschlag erstellt.

Die Routine prüft höchstens einmal täglich und bringt höchstens einen neuen Vorschlag pro Woche. Eine Benachrichtigung wird nicht gesendet. Mit **Nein danke** wird dieser Vorschlag nie wieder angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, über das sie gesendet wurden. Work und Personal werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig schließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine erledigt eine Aufgabe selbstständig auf deiner Machine und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag sagen, welche Deals still geworden sind“.
