---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig nach einem Zeitplan erledigt, zum Beispiel eine Zusammenfassung deiner offenen Deals jeden Montag. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: af2b203f2cc05f8c
---
## Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was die Routine wann tun soll: „Fasse jeden Montag um 9 Uhr meine offenen Deals zusammen“ oder „Liste jeden Morgen unter der Woche die Mails auf, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft die Routine um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Lauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du das Ergebnis, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend nach ihrem Zeitplan. Mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus, und mit **Abbrechen** verwirfst du sie.

## Im Chat danach fragen

Frag einfach im Chat einer Aufgabe, im Chat mit The Machine oder in [Chatten](talk-live.md): „Können wir das jede Woche wiederholen?“, „Behalte das im Blick“ oder „Mach das jeden ersten Montag bis zum 15. Juni“. Die Routine wird sofort aktiviert, ohne Testlauf. Im Chat siehst du ihren Namen, ihren Zeitplan und den nächsten Lauf sowie **Öffnen** und **Ändern**.

Eine Routine, die du für eine Aufgabe anforderst, baut auf dieser Aufgabe auf: Bei jedem Lauf liest sie das Ergebnis der Aufgabe und sieht nach, wem du bereits geschrieben hast. So wird niemand zweimal dieselbe Nachricht gesendet. Auf der Aufgabe steht dann „Wird jeden Mittwoch wiederholt“, auch wenn sie bereits erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn ein Lauf Nachrichten zum Schreiben ergibt, erhältst du bis zu drei davon in einer Aufgabe. Du kannst sie lesen und **Senden**. Es wird nichts automatisch verschickt. Ein Ergebnis ohne Nachricht erhältst du als Benachrichtigung. Findet ein Lauf nichts Neues, bleibt er still.

Frag auch dazu einfach im Chat: „Was machst du jede Woche für mich?“, „Stell das auf 9 Uhr“, „Pausier es“, „Führ es jetzt aus“ oder „Wiederhol das nicht mehr“. Wenn in einer Antwort steht, dass etwas geplant ist, stimmt das: The Machine prüft die Antwort anhand deiner Routinen, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Fang mit „immer wenn“ an, nenne dann das Ereignis, setze ein Komma und beschreibe, was die Routine tun soll: „Immer wenn ein Kunde einen Fehler meldet, prüfe GitHub auf ähnliche Meldungen und bereite eine Nachfassnachricht vor.“ Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „Immer wenn eine Rechnung eingeht, füge sie nur dann meiner Tabelle hinzu, wenn sie über 1.000 liegt.“

Beim Testlauf wird der **Anhand des Verlaufs testen**-Test ausgeführt: Er listet Nachrichten der letzten 14 Tage auf, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft die Routine die letzten paar Hundert Nachrichten und zeigt an, bis zu welchem Zeitpunkt sie zurückgegangen ist. Wenn deine Nachrichten erst später beginnen, etwa weil du ein Postfach neu verbunden hast, wird angezeigt, ab wann sie berücksichtigt werden. Mit **Anhand des Verlaufs testen** auf der Routinekarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und das Ereignis anstelle eines Zeitplans.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine dann mit der neuesten gefundenen Nachricht tatsächlich ausgeführt. Du siehst das Ergebnis und was die Routine gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um eine Skill auf diese Weise auszuführen, wähl auf der Skill unter „Lernen“ > „Skills“ die Option **Ausführen, wenn …**. Auf der Karte steht der Name der Skill.

Die Routine berücksichtigt Mails und Chats, es sei denn, du nennst einen Dienst („auf Slack“, „per Mail“) oder Meetings („eine Meeting-Einladung“). Nenne eine Adresse oder Domain („alle von acme.com“), damit nur diese berücksichtigt werden. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Die Routine berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie wird nie mit importiertem Verlauf, den beim ersten Import neu verbundener Konten eingehenden Nachrichten, deinen eigenen Nachrichten oder Inhalten ausgeführt, die The Machine erstellt hat, zum Beispiel einem Entwurf einer Routine.

Jeder Lauf bleibt auf den Bereich der Nachrichten beschränkt, die ihn gestartet haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst werden einfache Bedingungen geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Gruppen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in derselben Unterhaltung starten einen Lauf. Eine Unterhaltung, die bereits einen Lauf gestartet hat, kann 12 Stunden lang keinen weiteren starten. Eine Slack-Direktnachricht zählt als eine Unterhaltung. In einem Channel werden die Threads einzeln berücksichtigt. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, die das kleine Modell liest. Wenn ein Lauf noch wartet, werden die neuen Nachrichten darin berücksichtigt.

Auf der Karte steht, wie viele Läufe pro Tag gestartet werden: bis zu 50, sofern du keine andere Zahl festlegst. Unter „Zeitpunkt ändern“ kannst du bei „Läufe pro Tag“ 20, 50, 100 oder „Unbegrenzt“ auswählen. Wenn das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, läuft die Routine sofort wieder.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem gilt das tägliche Nutzungslimit der jeweiligen Routine: Ist es ausgeschöpft, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Zeitplan und einer Formulierung wie „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** beginnt sie wieder mit den dann eingehenden Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. „Spam aufräumen“ läuft jede Stunde, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“, „Was hat sich geändert?“ und „Entdeckungen“ einmal pro Woche sowie „Abos und Testphasen“ einmal pro Monat. Auf der Karte steht ihre Beschreibung wie bei jeder Routine. Mit **Bearbeiten** kannst du die Beschreibung oder den Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist, erscheint über deinen Aufgaben eine Zeile. Das passiert ab 25 Newslettern pro Woche von mindestens 5 Absendern. Die Zeile zeigt, wie viele Newsletter eingegangen sind und was die Routine tun würde. Du kannst sie mit **Einschalten** aktivieren oder **Nein danke** auswählen.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell als Spam markiert hast. **Einschalten** fügt die Routine genauso hinzu wie **Hinzufügen** hier. Mit **Nein danke** wird sie nicht erneut angeboten. Eine Vorlage, die du bereits hattest, wird nie auf diese Weise angeboten.

Mit **Newsletter aufräumen** erhältst du eine Aufgabe pro Bereich, also für Arbeit und Persönliches, mit den Newslettern des vergangenen Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden verwendet die Routine den Ein-Klick-Link der Liste oder sendet eine Abmelde-Mail von deiner Adresse, wenn der Versand aktiviert ist. Andernfalls meldet The Machine dich über die Seite der Liste in ihrem eigenen Browser ab. Wenn du dich anmelden, ein Captcha lösen oder dort eine Auswahl treffen musst, liegt das bei dir. In der Zeile steht der Grund, und du kannst **Abmeldeseite öffnen** auswählen.

Wenn du keine Aufgaben zu einer Liste möchtest, ihre Mails aber behalten willst, schreib im Chat zu einer dieser Mails: „Für diese Liste muss keine Aufgabe erstellt werden.“

Quittungen, Bestellungen und Zahlungshinweise werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen des Absenders aufgeführt. Du wirst dadurch nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** erhältst du pro Bereich eine Aufgabe mit Mails von unbekannten Absendern, die wie Spam aussehen. Für jede Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam meist erkannt wird, bevor du ihn siehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Bei einer Gmail-Verbindung mit Lesezugriff, wie auf einer gehosteten Machine, kann die Routine Mails nicht in den Spam-Ordner verschieben. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird bei der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ gilt nur dann als Unterhaltung, wenn du selbst im Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden dem Absender zugeordnet, nicht der Gruppe.

Bei einem Absender, für den du **Kein Spam** ausgewählt hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach ankommt, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

Mit **Spam** wird nur diese Mail verschoben, nie der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Auch Mails, die du selbst in den Spam-Ordner verschoben hast, helfen der Routine, ähnliche Mails zu erkennen.

Es ändert sich erst etwas, wenn du die Auswahl in der Aufgabe bestätigst oder in [Chatten](talk-live.md) zustimmst. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass die Mail geöffnet wurde.

Bei Absendern, für die du dich entschieden hast, wirst du nicht noch einmal gefragt. An einem Tag ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du für alle Absender eine Auswahl getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist, und **Als erledigt markieren** wird angezeigt.

Mit **Tägliche Zusammenfassung** erhältst du einmal am Tag eine Aufgabe mit den wenigen Newsletter-Beiträgen, die deine Zeit wert sind. Zu jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder verwende **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, nie Mails von Personen, Quittungen oder Absendern, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts besonders relevant ist, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, markierst oder ungelesen archivierst, sowie anhand von **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Die Themen, nach denen sie sucht, stehen auf der Karte unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene Themen hinzufügen. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur den Absender, den Betreff und den Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Dabei gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Beschreibung änderst, läuft die Routine wie jede andere anhand deiner Formulierung.

Mit **Geburtstage** erhältst du für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Dazu zählen Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Zu jedem Geburtstag gibt es einen kurzen Grußentwurf in dem Kanal, über den du normalerweise mit der Person sprichst, etwa im WhatsApp-Chat oder im E-Mail-Thread, und zwar in ihrer Sprache. Der Gruß wird erst gesendet, wenn du ihn verschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern, darunter Geburtstagsereignisse und der Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie der Geburtstagskalender von Outlook. Sie können außerdem aus deinen Google-Kontakten auf einer selbst gehosteten Machine oder aus einem Datumsfeld namens Birthday für eine Person im Graph stammen. Wenn noch kein Geburtstag gefunden wurde, steht im Ergebnis **Noch keine Geburtstagsinfos** und wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, wird dir in einer Aufgabe angeboten, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Anschließend siehst du, wie viele Geburtstage gefunden wurden und welche Personen anhand ihres Vor- und Nachnamens zu Personen in deinem Graph passen. Namen, die mehreren Personen zugeordnet werden können, werden ausgelassen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der jeweiligen Personen übernommen. Auch das Facebook-Profilbild wird gespeichert, wenn die Person noch kein Foto hat. Geburtstage und Bilder, die du dort einträgst, bleiben erhalten. Bereits vorhandene Fotos werden nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Routine liest die Seite nicht automatisch erneut aus. Das geht über **Erneut importieren** in der Aufgabe. Im Browser musst du bei Facebook angemeldet sein. Falls das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite automatisch aus. The Machine meldet dich nie selbst an.

Freunde, die niemandem in deinem Graph zugeordnet sind, werden gezählt und mit einigen Namen aufgeführt. Mit **Alle als persönliche Kontakte hinzufügen** fügst du sie auf einmal hinzu, auch nach dem Speichern. Jeder Kontakt erhält einen Namen und Geburtstag und wird nie mit einer Work Fleet geteilt. Namen, die bereits jemand in deinem Graph hat oder die jemand hatte, den du dauerhaft gelöscht hast, werden ausgelassen. Geburtstagserinnerungen erhältst du weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nachdem du **Erneut importieren** ausgewählt hast.

Mit **Abos und Testphasen** werden deine Quittungen, Rechnungen und Verlängerungshinweise einmal im Monat gelesen. Deine Abos werden in einer Aufgabe aufgeführt: mit den jeweiligen Kosten, dem nächsten Abbuchungsdatum und einem Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht erneut gefragt, solange sich der Preis nicht ändert. Mit **Kündigen** erhältst du die Kündigungsseite des Anbieters oder einen Entwurf, in dem du um die Kündigung bittest. Der Entwurf wird erst gesendet, wenn du ihn verschickst. Zwischen den monatlichen Läufen prüft die Routine täglich, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird. In diesem Fall wird eine Aufgabe erstellt.

Wenn die Routine etwas auf der Website des Anbieters erledigen soll, zum Beispiel zu einem kostenlosen Tarif wechseln, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt den Vorgang in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

Mit **In Kontakt bleiben** wirst du von Zeit zu Zeit daran erinnert, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste Personen auswählen, mit denen du über Monate hinweg selbst und in beide Richtungen schreibst. Tippe auf **Jemand anderes**, um eine beliebige andere Person in deinem Graph anhand des Namens oder der Adresse zu finden. Mit der Eingabetaste fügst du den besten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Mit × entfernst du eine Person.

Du erhältst nur dann eine Erinnerung, wenn du die Person viel länger als sonst nicht kontaktiert hast und es etwas Konkretes gibt, das du sagen kannst: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird die Routine kurz nach diesem Datum erneut prüfen und die neuesten Nachrichten berücksichtigen. Du erhältst eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf in dem Kanal, über den du normalerweise mit der Person sprichst, und zwar in ihrer Sprache. Die Nachricht wird erst gesendet, wenn du sie verschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und eine pro Person und Monat. Außerdem erinnert sie dich nicht an jemanden, mit dem du kürzlich gesprochen hast. Mit **Nicht nötig** auf einer Erinnerung wartet die Routine bei dieser Person länger. Mit jeder weiteren Auswahl wartet sie noch länger.

Die Routine sendet nie eine Benachrichtigung und bleibt im persönlichen Bereich: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit, also auf Inhalten aus deinen Work-Konten oder auf einem Versprechen oder Fakt über die Arbeit, und wird, falls möglich, in einer Unterhaltung außerhalb der Arbeit vorbereitet.

Mit **Gebrauchte Fundstücke** beobachtest du eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Stell dort die gewünschten Filter ein, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du eigene Filter hinzufügen, etwa „unter 300, höchstens 30 km entfernt, kein ‚Ersatzteilspender‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand des Artikels und anhand der Bewertungen, der Sternebewertung und des Alters des Kontos den Verkäufer. Gute Angebote erscheinen in einer Aufgabe mit Foto, Titel, Preis und einer kurzen Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, der Zähler erhöht sich und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markierst du die Aufgabe als erledigt, kommt das nächste Fundstück in eine neue Aufgabe. Ein Lauf ohne gute Angebote ändert nichts.

Die Routine bleibt zurückhaltend und günstig: pro Lauf wird die Suche einmal gelesen, höchstens 6 Angebote werden mit einer Pause dazwischen geöffnet und über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Für jede Prüfung stellt die Routine deiner KI eine kurze Frage zu einem Foto. Beim ersten Lauf werden die neuesten Angebote geprüft und der Rest als bereits gesehen erfasst. Spätere Läufe bringen daher nur Neues.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, weist eine Aufgabe darauf hin. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Lauf wird die Seite erneut gelesen. The Machine meldet dich nie selbst an und löst nie Prüfungen für dich. Sie kontaktiert auch keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder neue Filter festlegen. Mit **Zeitpunkt ändern** kannst du einen anderen Zeitplan einstellen, etwa „alle 6 Stunden“.

Mit **Nachbestellungen** werden Bestellbestätigungen von Onlineshops in deinen Mails gelesen. Die Routine erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn ein erneuter Kauf wahrscheinlich ansteht, wird eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** wird [der Bezahlvorgang im Shop](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine eine passende Übereinstimmung bestätigen kann. Andernfalls wird dort die Seite des Artikels geöffnet. Prüfe deine Bestellung und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Bei einem einmaligen Kauf oder ungewöhnlich langen Abständen wird keine Aufgabe erstellt. Zurzeit liest sie Bestellungen von Shops, die Shopify verwenden. Deine KI liest pro Lauf mit einer kurzen Frage nur neue Bestellmails dieser Shops. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Mit **Punkte verbinden** werden einmal pro Woche aktuelle Threads nebeneinander gelesen. Dabei sucht die Routine nach Zusammenhängen, die erst auffallen, wenn mehrere Threads gemeinsam betrachtet werden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung, oder ein Familientermin kollidiert mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die Nachrichten, die sie miteinander verknüpft, und enthält einen fertigen Entwurf oder Plan. Arbeit und Persönliches werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder einem Thema, das schon in einer Aufgabe behandelt wird, wird keine Aufgabe erstellt. Einmal verknüpfte Threads werden nicht erneut verknüpft. Wenn es in einer Woche nichts Eindeutiges gibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. Eine Woche kostet deine KI daher nur einige kurze Fragen. Mit **Jetzt ausführen** wird die Routine sofort gestartet. Mit **Ausprobieren** unter **Bearbeiten** siehst du, welche Aufgaben sie erstellen würde, ohne tatsächlich Aufgaben zu erstellen.

Mit **Was hat sich geändert?** werden neue Nachrichten einmal pro Woche mit älteren Nachrichten verglichen, in deinen Mails und Chats, etwa Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X und Intercom. Die Routine vergleicht auch Nachrichten aus verschiedenen Kanälen miteinander: Eine WhatsApp-Nachricht kann ändern, was in einer Mail von vor Monaten stand. Arbeit und Persönliches werden nie verglichen. Die Funktion ist noch nicht für alle verfügbar. Sie erscheint nur auf Machines, auf denen sie unter „Vorlagen“ aktiviert wurde.

Eine veröffentlichte Funktion könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr gilt.

In einer Aufgabe steht klar, was sich im Vergleich wozu geändert hat. Zum Beispiel: „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail vom März stand, dass er noch fehlte“ oder „deine WhatsApp-Nachricht vom März“. Beide Nachrichten werden zusammen mit einem Entwurf oder Vergleich angezeigt.

Es wird nichts automatisch verschickt. Statusmeldungen, Jahrestage, Newsletter und Neuigkeiten ohne Änderung führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn eine weitere Aktualisierung eingeht. Die Routine prüft nur eine Stichprobe und erstellt höchstens vier Aufgaben pro Woche. Daher kann ihr etwas entgehen. Mit **Stoppen** beendest du die Prüfungen.

Mit **Entdeckungen** sucht die Routine einmal pro Woche im Web nach Dingen, die deine Arbeit verändern könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Dabei berücksichtigt sie deine Projekte, Aufgaben, die seit Tagen offen sind, ihre Erkenntnisse über dich und deine Interessen für Zusammenfassungen. Oft gibt es nichts zu finden. Dann wird keine Aufgabe erstellt.

Arbeit und Persönliches werden getrennt betrachtet. Jede Entdeckung erscheint als unauffällige Aufgabe im passenden Bereich, mit einer kurzen Erklärung und Links zu den Quellen. Dieselbe Sache wird nie zweimal in einer Woche gesucht oder dieselbe Seite zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche beeinflussen. Zwei Entdeckungen zum selben Thema beenden die Suche dazu. Mit **Ausführen** für eine Entdeckung werden nur Inhalte gelesen und Entwürfe erstellt. Eine Anmeldung oder das Senden wartet auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Suchbegriffe gesendet, Begriffe aus den Themen deiner Zusammenfassungen sowie das aktuelle oder nächste Jahr, etwa „Förderprogramm für Innovation für kleine Softwarefirmen“. Alle anderen Begriffe werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach die Routine sucht. Sie läuft aber weiterhin mit eigenem Code. Die Formulierungen ändern nie, welche Daten eine Suche senden darf.

Die Suchen laufen über die Websuche, die deine Machine bereits verwendet. Für jeden Lauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Bei Erreichen des Limits wird der Lauf beendet.

Solange die Routine einer Vorlage deren Beschreibung verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. „Spam aufräumen“ listet zum Beispiel zunächst neue Mails von unbekannten Absendern mit Code auf und stellt deiner KI erst dann eine kurze Frage, wenn es solche Mails gibt. „In Kontakt bleiben“ fragt nur zu den ein oder zwei ausgewählten Personen. Ein neuer Name ändert daran nichts. Sobald du die Beschreibung änderst, läuft die Routine wie jede andere anhand deiner Formulierung.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Bei einer bearbeiteten Geburtstagsroutine erhältst du das Ergebnis und höchstens einen Entwurf, keine eigene Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprüngliche Beschreibung wieder her.

## Was eine Routine macht

Zum geplanten Zeitpunkt liest deine Machine die nötigen Inhalte, etwa Nachrichten, Meetings und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Bei jedem Ergebnis steht **Bereit**, **Nichts Neues** mit einer Begründung oder **Hat nicht geklappt** mit einer Begründung. Ein Lauf, der ohne Ergebnis endet, gilt als fehlgeschlagen und nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie beim Lesen oder über eine Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Nie öffnen sie eine Adresse, die sie eigens aus gelesenen Inhalten zusammengesetzt haben. Nur eine Vorlage ändert Mails, und auch dann nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine einen Beitrag oder eine Nachricht vorbereiten soll, führt sie alle Schritte bis dahin aus und zeigt den Entwurf an, etwa **Würde auf X posten:**. Nach einem tatsächlichen Lauf erhältst du den Entwurf als Aufgabe zur Freigabe. Ein Testlauf zeigt ihn nur an.

Der Name der Aufgabe beschreibt, worum es geht und wo der Inhalt erscheinen soll. Unter dem Namen öffnet **Aus deiner Routine** die Routine. Die Schaltfläche benennt den jeweiligen Schritt, etwa **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine das nicht für dich erledigen kann, öffnet die Schaltfläche dort die passende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, über das der Inhalt versendet wird, etwa in Work für das X-Konto deines Unternehmens. Du musst sie daher nie in einen anderen Bereich verschieben.

Ein Lauf kann den aktivierten [Skills](skills.md) folgen, die zur Aufgabe der Routine passen. Nur passende Skills werden vollständig gelesen. Das Ergebnis listet sie unter **Verwendet:** auf. Eine Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb etwaiger Vorschläge. Ein langes Ergebnis wird eingeklappt und als kurze Vorschau angezeigt. Mit **Mehr anzeigen** oder durch Tippen darauf öffnest du es.

Jeder Lauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Lauf kann deine Machine selbstständig ein Rezept für gleichbleibende Leseschritte erstellen, etwa dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Läufen werden diese Schritte zuerst mit einfachem Code ausgeführt. Die KI wählt dann nur noch die relevanten Inhalte aus und formuliert das Ergebnis. Das verbraucht weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbstständig und repariert es. Das Rezept wird im Menü ⋯ unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Läufe nicht gesammelt. Es wird nur der neueste Lauf einmal ausgeführt. Jeder Termin wird genau einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn das Nutzungslimit deines KI-Tarifs niedrig ist, wie bei allen Hintergrundaufgaben. Mit **Jetzt ausführen** wird die Routine sofort und vor geplanten Läufen gestartet. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Lauf hängen bleibt oder an diesem Tag nicht gestartet werden kann, wird angezeigt, dass er fehlgeschlagen ist. Der nächste Lauf versucht es erneut.

## Routine ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Zeitplan und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** gibst du einen neuen Zeitplan in eigenen Worten ein, etwa „jeden Werktag um 8 Uhr“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer kannst du mit Esc oder durch einen Klick außerhalb des Fensters ebenfalls abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neue Beschreibung einmal aus und zeigt das Ergebnis dort an. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Läufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Läufe werden später nicht nachgeholt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen erstellt werden, auch wenn einige pausiert sind. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder im zugehörigen Chat schreibst, dass deine Anmerkung für jeden Lauf gelten soll, etwa „Verwende nie Emojis“, wird dir die Option **Auch die Routine ändern** angeboten. Sie erscheint in der Aufgabe und im Chat unter der Antwort. Die Routine zeigt, was sich in ihrer Beschreibung ändern würde. Sie wird erst geändert, wenn du auf **Ändern** tippst. **So lassen** übernimmt die Änderung nicht. Wenn du nur den jeweiligen Entwurf ändern möchtest, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** zeigt Skriptschritte erst an, wenn die Routine welche hat. **Daten holen** führt zuerst einen Befehl in seinem Ordner aus, höchstens für die angegebene Anzahl an Sekunden. Ist kein Ordner angegeben, wird dein Home-Ordner verwendet. Die Ausgabe wird an den Lauf übergeben. Wenn keine Beschreibung vorhanden ist, wird die Ausgabe zum Ergebnis.

Wenn zwei Läufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob eine Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite fehlt. Ist das der Fall, weist sie dich einmal darauf hin und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Läufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Zeitüberschreitungen und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Läufen.

**Prüfung** erhält nach dem Lauf das Ergebnis als Eingabe. Wird der Befehl mit einem Fehler beendet, zeigt der Lauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Dasselbe gilt, wenn ein Befehl unter „Daten holen“ fehlschlägt.

Ein Befehl besteht aus einer einzelnen Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur in deinem Dashboard festgelegt. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt und darauf hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Ein Skriptschritt sollte daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Sie bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Jeder Job wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Deine Änderungen am Job bleiben erhalten. Inhalte, die der Job gesendet oder veröffentlicht hat, werden ausgelassen. Hat ein Job ein Skript ausgeführt oder Inhalte gelesen, die ein Skriptjob gesammelt hat, wird es als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nie wieder angeboten. Ein Job, der dich an etwas erinnern sollte, wird stattdessen unter „Aufgaben“ als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen, wie jede andere Routine. Mit **Erneut ausführen** führst du den Job sofort mit der aktuellen Beschreibung aus, um neuere Ergebnisse zu sehen, etwa nach einem ruhigen Wochenende. Er liest nur, läuft einmal pro Tippen und ersetzt das vorige Ergebnis durch das neue.

Wenn der Chat einer Aufgabe zuvor einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten und mit der Aufgabe verlinkt. Mit **Hinzufügen** wird der alte Job im selben Schritt ausgeschaltet, damit nichts doppelt läuft.

Es können höchstens drei weitere Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Läufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird erst ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide Routinen weiter.

## Aus deinen Gewohnheiten

Deine Machine erkennt auch Arbeiten, die du regelmäßig erledigst, und bietet sie unter **Vorgeschlagen** als Routine an, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens drei Mal hintereinander, etwa „Fasse jeden Montag die offenen Support-Tickets zusammen“;
- eine Mail, die du regelmäßig sendest, etwa einen wöchentlichen Bericht an dein Team;
- Newsletter und Aktualisierungsmails, die jede Woche eingehen;
- einen stark frequentierten Slack-Channel, in den andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deine Partnerin oder deinen Partner: Eine wöchentliche Zusammenfassung spart das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, etwa eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag nennt den Grund, etwa „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“, und enthält ein echtes Ergebnis, weil die Routine einmal ausgeführt wurde. Denk zum Beispiel an eine Zusammenfassung fürs Team, eine kurze Übersicht vor einem wöchentlichen Meeting, eine Support- oder Entwicklungszusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Routinen, die auf dich zugeschnitten und eindeutig hilfreich sind. Eine Nachrichten-Zusammenfassung berücksichtigt beispielsweise nur deine eigenen Newsletter, nie allgemeine Nachrichten. Gibt es nichts Passendes, wird kein Vorschlag angezeigt.

Die Routine prüft höchstens einmal am Tag und zeigt höchstens einen neuen Vorschlag pro Woche an, ohne Benachrichtigung. Mit **Nein danke** wird der jeweilige Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden. Work und Personal werden nicht vermischt. Alle Inhalte bleiben auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Es kommt darauf an, wer die Arbeit jedes Mal erledigt. Erledigst du sie selbst, bringt eine [wiederkehrende Aufgabe](recurring.md) sie wieder. Erledigt deine Machine sie, ist eine Routine das Richtige, auch wenn du den Entwurf noch freigeben musst. Wenn du im Chat danach fragst, wird die passende Option gewählt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „Sag mir jeden Freitag, welche Deals ins Stocken geraten sind“.
