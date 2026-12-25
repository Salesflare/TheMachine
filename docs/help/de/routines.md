---
title: Routinen
area: cards
summary: Arbeiten, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: bb080dc28d63bb65
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktag morgens die E-Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Es gilt die Uhr deiner Machine. Beim ersten Lauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus und mit **Abbrechen** verwirfst du sie.

## Im Chat danach fragen

Frag einfach im Chat zu einer Aufgabe, in deinem Chat mit The Machine oder in [Talk](talk-live.md): „können wir das jede Woche wiederholen?“, „behalte das im Auge“, „mach das jeden ersten Montag bis zum 15. Juni“. Die Routine wird sofort eingeschaltet, ohne Testlauf. Im Chat siehst du ihren Namen, ihren Rhythmus und den nächsten Lauf sowie **Öffnen** und **Ändern**.

Eine Routine, die du bei einer Aufgabe anfragst, baut auf dieser Aufgabe auf: Bei jedem Lauf liest sie das Ergebnis der Aufgabe und sieht nach, wem du schon geschrieben hast. So bekommt niemand dieselbe Nachricht zweimal. Auf der Aufgabe steht „Wird jeden Mittwoch wiederholt“, auch wenn sie erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Lauf Nachrichten zu schreiben sind, werden bis zu drei davon als eine Aufgabe für dich bereitgestellt, damit du sie lesen und **Senden** kannst. Von selbst wird nichts verschickt. Ein Ergebnis ohne Nachricht erhältst du als Benachrichtigung. Findet ein Lauf nichts Neues, bleibt er still.

Frag genauso nach Routinen: „Was machst du jede Woche für mich?“, „mach das um 9 Uhr“, „pausiere das“, „führe es jetzt aus“, „hör auf, das zu wiederholen“. Wenn eine Antwort sagt, dass etwas geplant ist, stimmt das: The Machine prüft die Antwort anhand deiner Routinen, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Fang mit „immer wenn“ an, beschreibe, was passiert, setze ein Komma und schreib, was getan werden soll: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in meine Tabelle eintragen“.

Der Testlauf heißt **Anhand des Verlaufs testen**. Dabei wird aufgelistet, welche Nachrichten der letzten 14 Tage die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die letzten paar Hundert Nachrichten geprüft und es wird angezeigt, wie weit zurück das reicht. Wenn deine Nachrichten erst später beginnen, zum Beispiel bei einem neu verbundenen Postfach, wird angezeigt, ab wann sie vorhanden sind. Über **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine anschließend tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis, einschließlich dessen, was sie gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Wenn du eine Skill auf diese Weise ausführen willst, wähle unter Lernen > Skills dafür **Ausführen, wenn …**. Auf der Karte steht der Name der Skill.

Die Routine berücksichtigt E-Mails und Chats, es sei denn, du nennst einen Dienst („in Slack“, „per E-Mail“) oder ein Meeting („eine Meeting-Einladung“). Gib eine Adresse oder Domain an („alle bei acme.com“), wenn nur diese berücksichtigt werden sollen. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Importierter Verlauf, die ersten Nachrichten eines neu verbundenen Kontos, deine eigenen Nachrichten und Inhalte von The Machine, wie der Entwurf einer Routine, lösen sie nie aus.

Jeder Lauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Er liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Bewertung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Paketen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einer Unterhaltung lösen gemeinsam einen Lauf aus. Eine Unterhaltung, die bereits einen Lauf ausgelöst hat, löst 12 Stunden lang keinen weiteren aus. Eine Direktnachricht in Slack gilt als eine Unterhaltung, bei einem Kanal zählen Threads als Unterhaltungen. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, die das kleine Modell liest. Wenn ein Lauf noch wartet, werden die neuen Nachrichten hinzugefügt.

Auf der Karte steht, wie viele Läufe die Routine täglich startet: bis zu 50, sofern du keine andere Zahl festlegst. Unter **Zeitpunkt ändern** gibt es die Option Läufe pro Tag: 20, 50, 100 oder Kein Limit. Wenn das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und es wird gezählt, wie viele Nachrichten ausgelassen wurden. Erhöhst du das Limit, läuft die Routine sofort wieder.

Auch bei „Kein Limit“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungsbudget. Außerdem gilt das tägliche Nutzungsbudget jeder Routine: Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung wie „immer wenn …“. Mit **Pausieren** stoppst du die Prüfung. Nach **Fortsetzen** beginnt sie wieder mit den Nachrichten, die danach eingehen.

## Vorlagen

Unter **Vorlagen** am Ende von Routinen kannst du mit **Hinzufügen** eine fertige Routine einschalten. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal im Monat. Auf der Karte stehen die Formulierungen wie bei jeder Routine. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn GitHub oder Stripe verbunden ist, beginnt die Liste mit einem Beispiel für eine Routine, die bei einem Ereignis startet:

- „Immer wenn eine Prüfung auf main in GitHub fehlschlägt, sag mir, was kaputtgegangen ist und warum“
- „Immer wenn eine Stripe-Zahlung fehlschlägt, entwirf eine freundliche E-Mail an den Kunden“

Mit **Hinzufügen** wird zuerst der Verlauf getestet. Mit **Hinzufügen** dort übernimmst du die Routine. Was sie dir mitteilt, steht auf der Karte und in einer Benachrichtigung. Ein Entwurf wartet in einer Aufgabe auf dich. Das Beispiel wird entfernt, sobald eine deiner Routinen auf diesem Dienst läuft.

Wenn viele Newsletter eingehen und Newsletter aufräumen ausgeschaltet ist, also mindestens 25 Newsletter von mindestens 5 Absendern in einer Woche, steht über deinen Aufgaben, wie viele eingegangen sind und was die Routine tun würde. Dazu gibt es **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise vorgeschlagen, wenn du innerhalb einer Woche mindestens 5 E-Mails manuell als Spam markiert hast. Mit **Einschalten** wird es wie hier über **Hinzufügen** aktiviert. Bei **Nein danke** wird die Vorlage nicht noch einmal angeboten. Das gilt auch für Vorlagen, die du früher schon hattest.

**Newsletter aufräumen** erstellt für jeden Bereich, Arbeit und Privat, eine Aufgabe mit den Newslettern des letzten Tages. Für jeden Newsletter gibt es **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Mailingliste oder, wenn der Versand aktiviert ist, eine Abmelde-E-Mail von deiner Adresse verwendet. Andernfalls meldet The Machine dich über die Seite der Liste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, liegt das bei dir. In der Zeile steht der Grund und **Abmeldeseite öffnen**.

Möchtest du nur verhindern, dass eine Liste Aufgaben auslöst, aber ihre E-Mails behalten? Schreib im Chat zu einer ihrer E-Mails: „Nichts aus dieser Liste braucht eine Aufgabe“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. E-Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt für jeden Bereich eine Aufgabe mit E-Mails unbekannter Absender, die wie Spam aussehen. Für jede gibt es **Spam** oder **Kein Spam**. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, daher ist Spam normalerweise schon erkannt, bevor du nachsiehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Ein schreibgeschützt verbundenes Gmail-Konto, wie auf einer gehosteten Machine, kann E-Mails nicht in den Spam-Ordner verschieben. Dort führt **Spam** über einen Link zu Gmail, wo du die E-Mail als Spam markieren kannst. The Machine merkt sich den Absender dann als Spam. Wenn kein E-Mail-Konto verbunden ist, steht in der Vorlage **Mail verbinden** statt **Hinzufügen**.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. E-Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen der schreibenden Person aufgeführt, nie unter dem der Gruppe.

Bei einem Absender, den du als **Kein Spam** markiert hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine E-Mail von einem Absender, den du in der Aufgabe oder im Postfach als Spam markiert hast, wieder im Postfach landet, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

Mit **Spam** wird nur diese E-Mail verschoben, nie der Rest der Unterhaltung. E-Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. E-Mails, die du selbst in den Spam-Ordner verschoben hast, helfen der Routine ebenfalls, ähnliche E-Mails zu erkennen.

Es ändert sich nichts, bis du es in der Aufgabe bestätigst oder in [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die E-Mail zuerst zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während die Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Internet nicht geladen, damit der Absender nicht sehen kann, dass du die E-Mail geöffnet hast.

Absender, zu denen du eine Entscheidung getroffen hast, werden nicht noch einmal abgefragt. Wenn an einem Tag keine Newsletter oder Spam eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du für alle Absender eine Entscheidung getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist. Außerdem gibt es **Als erledigt markieren**.

**Tägliche Zusammenfassung** stellt einmal am Tag die wenigen Newsletter-Inhalte zusammen, die deine Zeit wert sind, und erstellt dafür eine Aufgabe. Bei jedem Inhalt steht in einer Zeile, warum er für dich relevant ist. Tippe darauf, um die E-Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, nie E-Mails von Personen, Quittungen oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand dessen, was du öffnest, markierst oder ungelesen archivierst, und anhand von **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Auf der Karte der Routine stehen die ausgewählten Themen unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst erkannt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters. Dann stellt sie deiner KI eine kurze Frage dazu. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierungen änderst, läuft sie wie jede Routine nach deinen Angaben.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Für jede Person wird ein kurzer Gruß in dem Chat- oder E-Mail-Verlauf vorbereitet, in dem du normalerweise mit ihr sprichst, etwa im WhatsApp-Chat oder E-Mail-Thread. Der Gruß ist in ihrer Sprache verfasst und wird erst verschickt, wenn du ihn sendest. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: Geburtstagsereignisse von Google und dem Kalender „Geburtstage“ werden jeden Morgen ausgelesen, auch wenn sie nicht synchronisiert sind. Dazu kommen der Kalender „Geburtstage“ von Outlook, deine Google-Kontakte auf einer selbst gehosteten Machine und ein Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgends ein Geburtstag eingetragen ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet Facebook in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage deiner Freunde aus. Sie zeigt an, wie viele Einträge gefunden wurden und wer anhand des Vor- und Nachnamens Personen in deinem Graph zugeordnet werden konnte. Namen, die mehreren Personen gehören, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Einträge auf der Seite der jeweiligen Person übernommen: der Geburtstag und das Facebook-Profilbild, falls die Person noch kein Foto hat. Ein Geburtstag oder Bild, das du dort festgelegt hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Dafür gibt es **Erneut importieren** in der Aufgabe. Der Browser muss bei Facebook angemeldet sein. Falls das nicht so ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Danach wird die Seite automatisch ausgelesen. The Machine meldet dich nicht selbst an.

Freunde, die niemandem in deinem Graph zugeordnet werden konnten, werden mit einigen Namen gezählt. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie werden nie mit einer Work Fleet geteilt. Ein Name, der bereits einer Person in deinem Graph gehört, oder einer Person, die du dauerhaft gelöscht hast, wird übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat Quittungen, Rechnungen und Verlängerungsbenachrichtigungen aus und erstellt eine Aufgabe mit deinen Abos. Für jedes Abo stehen die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behalten möchtest, wirst du nicht wieder gefragt, außer der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Der Entwurf wird erst gesendet, wenn du ihn verschickst. Zwischen den monatlichen Läufen prüft die Routine täglich, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgebucht wird. Dann erstellt sie eine Aufgabe.

Wenn die Kündigung auf der Website erledigt werden soll, zum Beispiel durch einen Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Siehe [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich hin und wieder daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen echten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste auswählen, mit wem du selbst, über mehrere Monate hinweg und in beide Richtungen, schreibst. Tippe auf **Jemand anderes**, um über Name oder Adresse nach weiteren Personen in deinem Graph zu suchen. Mit der Eingabetaste fügst du den obersten Treffer hinzu, mit Esc schließt du die Suche. Geschäftskontakte und Kollegen werden dort nicht angezeigt. Entferne Personen mit ×.

Eine Erinnerung kommt nur, wenn du deutlich länger als sonst keinen Kontakt hattest und es etwas Konkretes zu sagen gibt: Neuigkeiten, die die Person mit dir geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, zum Beispiel einem Umzug im nächsten Monat, wird die Routine kurz nach diesem Datum noch einmal mit den neuesten Nachrichten prüfen. Daraus entsteht eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf in dem Chat- oder E-Mail-Verlauf, in dem du normalerweise mit der Person sprichst. Der Entwurf ist in ihrer Sprache verfasst und wird erst verschickt, wenn du ihn sendest. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen verschickt, höchstens eine pro Person und Monat. Personen, mit denen du kürzlich gesprochen hast, werden nicht berücksichtigt. Wenn du bei einer Erinnerung **Nicht nötig** auswählst, wartet die Routine bei dieser Person länger. Bei jeder weiteren Auswahl wartet sie noch länger.

Die Routine löst nie eine Benachrichtigung aus und bleibt privat: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit, also auf Inhalten deiner Work-Konten oder einem Versprechen oder Fakt über deine Arbeit, und erstellt Entwürfe außerhalb der Arbeit, wenn du dort eine Unterhaltung mit der Person hast.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Secondhand-Plattform wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisseite und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten ergänzen, zum Beispiel „unter 300, höchstens 30 km, kein ‚Ersatzteilspender‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach bisher ungesehenen Angeboten. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand und anhand von Bewertungen, Bewertungspunktzahl und Alter des Kontos den Verkäufer. Gute Angebote kommen in eine Aufgabe. Zu jedem gehören Foto, Titel, Preis und eine kurze Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, der Zähler erhöht und du erneut benachrichtigt, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück in einer neuen Aufgabe erscheint. Ein Lauf ohne gute Angebote ändert nichts.

Die Routine arbeitet sparsam und rücksichtsvoll: Pro Lauf wird die Suche einmal gelesen und höchstens 6 Angebote werden geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Jede Prüfung ist eine kurze Frage an deine KI mit einem Foto. Beim ersten Lauf werden die neuesten Angebote geprüft und die übrigen als bereits gesehen markiert. Bei späteren Läufen werden daher nur neue Angebote angezeigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung zeigt oder das Auslesen verhindert, wird eine Aufgabe erstellt. Mit **Öffnen** kannst du die Website im Browser von The Machine aufrufen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Lauf wird die Seite erneut gelesen. The Machine meldet dich nie an und löst keine Prüfungen für dich. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder andere Filter festlegen. Über **Zeitpunkt ändern** kannst du einen anderen Rhythmus festlegen, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen E-Mails und erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein erneuter Kauf wahrscheinlich ansteht, erstellt die Routine eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum.

**Im Geschäft zur Kasse gehen** öffnet den [Warenkorb des Geschäfts](shop.md) mit demselben Artikel und derselben Menge, wenn The Machine eine Übereinstimmung bestätigen kann. Andernfalls öffnet sie die Seite des Artikels. Prüfe deine Bestellung und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in regelmäßigem Abstand. Ein Einzelkauf oder eine ungewöhnlich lange Pause führt daher zu keiner Aufgabe. Zurzeit liest sie Bestellungen aus Shops, die Shopify verwenden. Deine KI liest nur neue Bestell-E-Mails dieser Shops und stellt pro Lauf eine kurze Frage. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Unterhaltungen nebeneinander und sucht nach Arbeit, die nur sichtbar wird, wenn man mehrere Unterhaltungen zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler und in einer anderen Unterhaltung steht die Lösung. Oder ein Familientermin überschneidet sich mit einer Buchung.

Die Routine erstellt höchstens vier Aufgaben pro Woche. Jede zitiert die zusammengeführten Nachrichten und enthält einen fertigen Entwurf oder Plan. Arbeit und privat werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine Aufgabe erstellt. Unterhaltungen, die bereits einmal zusammengeführt wurden, werden nicht erneut kombiniert. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jede Unterhaltung wird einmal gelesen und nur bei einer neuen Nachricht erneut. Eine Woche kostet deine KI daher nur ein paar kurze Fragen. **Jetzt ausführen** startet die Prüfung sofort. Mit **Ausprobieren** unter **Bearbeiten** siehst du, was die Routine erstellen würde, ohne dass Aufgaben angelegt werden.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren E-Mails und Chats, etwa in Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und anderen Diensten. Sie vergleicht auch Nachrichten dienstübergreifend: Eine WhatsApp-Nachricht kann ändern, was in einer E-Mail vor Monaten stand. Arbeit und private Nachrichten werden nie miteinander verglichen. Die Routine ist noch nicht für alle verfügbar. Sie erscheint nur auf Machines, auf denen sie aktiviert wurde, unter Vorlagen.

Ein von dir veröffentlichter Beitrag könnte den Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr stimmt.

In einer Aufgabe steht klar, was sich im Vergleich wozu geändert hat, zum Beispiel „Acme sagt jetzt, dass der Export verfügbar ist. In der E-Mail vom März hieß es noch, er fehle“ oder „deine WhatsApp-Nachricht vom März“. Dazu gibt es beide Nachrichten und einen Entwurf oder Vergleich.

Es wird nichts automatisch verschickt. Check-ins, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird die frühere Unterhaltung ausgeschlossen, auch wenn ein weiteres Update eingeht. Die Routine prüft nur eine Stichprobe und erstellt höchstens vier Aufgaben pro Woche. Daher kann sie einen Treffer übersehen. Mit **Stoppen** werden die Prüfungen beendet.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die deine Arbeit beeinflussen könnten: einem passenden Förderprogramm oder einer Frist, einer Regel, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Suche berücksichtigt deine Projekte, seit Tagen offene Aufgaben, Erkenntnisse über dich und deine Interessen aus der Zusammenfassung. Oft gibt es nichts zu finden. Dann wird keine Aufgabe erstellt.

Arbeit und Privates werden getrennt betrachtet. Jede Entdeckung erscheint als unaufdringliche Aufgabe im jeweiligen Bereich, mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird innerhalb einer Woche nie zweimal gesucht, und dieselbe Seite wird dir nie zweimal gezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Meldungen zum selben Thema beenden die Suche danach. Mit **Ausführen** wird eine Entdeckung nur gelesen und ein Entwurf erstellt. Für eine Anmeldung oder einen Versand braucht The Machine deine Zustimmung.

An die Suche werden nur einfache englische Suchbegriffe gesendet, Begriffe aus den Themen deiner Zusammenfassung sowie dieses oder das nächste Jahr, zum Beispiel „small software firm innovation grant“. Alle anderen Angaben werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Routine läuft aber weiterhin mit ihrem eigenen Code. Sie ändern nie, welche Angaben eine Suche senden darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Lauf gelten Limits für Suchanfragen und KI-Nutzung. Sobald eines davon erreicht ist, wird der Lauf beendet.

Solange die Routine einer Vorlage deren Formulierungen verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. Spam aufräumen listet zum Beispiel zuerst neue E-Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche E-Mails gibt. In Kontakt bleiben fragt nur nach den ein oder zwei ausgewählten Personen. Ein neuer Name ändert daran nichts. Sobald du die Formulierungen änderst, läuft die Routine wie jede andere nach deinen Angaben.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede E-Mail. Eine bearbeitete Geburtstagsroutine zeigt ihr Ergebnis und höchstens einen Entwurf, statt für jede Person eine eigene Aufgabe zu erstellen. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprünglichen Formulierungen wieder her.

## Was eine Routine tut

Zum festgelegten Zeitpunkt liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Meetings und den Graph, und stellt das Ergebnis auf der Seite Routinen bereit. Für jedes Ergebnis gibt es **Bereit**, **Nichts Neues** mit einer Begründung oder **Hat nicht geklappt** mit einer Begründung. Ein Lauf, der ohne Ergebnis endet, gilt als fehlgeschlagen, nie als abgeschlossen.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder einer Suche gefunden haben, einfache Webadressen und bekannte Websites. Sie öffnen nie eine Adresse, die eigens dafür erstellt wurde, gelesene Inhalte zu übermitteln. Nur eine Vorlage ändert E-Mails, und nur, wenn du das in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine etwas veröffentlichen oder eine Nachricht senden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem echten Lauf erhältst du ihn als Aufgabe zur Freigabe. Ein Testlauf zeigt ihn nur an.

Der Name sagt, worum es geht und wo der Inhalt erscheinen soll. Mit **Aus deiner Routine** darunter öffnest du die Routine. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine das nicht für dich übernehmen kann, öffnet die Schaltfläche dort die passende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus der Inhalt verschickt wird, zum Beispiel im Bereich Arbeit für das X-Konto deines Unternehmens. Du musst sie daher nie verschieben.

Ein Lauf kann deine aktivierten [Skills](skills.md) verwenden, ausgewählt danach, was die Routine tut. Nur passende Skills werden vollständig gelesen. Im Ergebnis stehen sie unter **Verwendet:**. Eine Skill kann eine Routine nie dazu bringen, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden als kurze Vorschau angezeigt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau öffnest du sie.

Jeder Lauf kennt das letzte Ergebnis und kann daher sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Lauf kann deine Machine selbst ein Rezept für gleichbleibende Leseaufgaben erstellen, zum Beispiel dafür, welche E-Mails oder GitHub-Änderungen zu prüfen sind. Bei den nächsten Läufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt nur noch aus, was wichtig ist, und formuliert es. Das spart Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest und repariert der Lauf es selbst. Das Rezept steht im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Läufe nicht nachgeholt. Es läuft nur der neueste Lauf, einmal. Jedes Datum wird genau einmal ausgeführt, auch nach einem Neustart.

Eine Routine startet ungefähr innerhalb einer Minute nach dem festgelegten Zeitpunkt. Zwei Routinen zur selben Zeit laufen nacheinander. Wenn dein KI-Tarif nur noch wenig Nutzung zulässt, warten alle Routinen, wie auch andere Hintergrundaufgaben.

Auf einem kleinen Computer mit OpenClaw kann eine Routine bis zu einer halben Stunde warten, bis die Prüfung deiner Nachrichten beendet ist.

**Jetzt ausführen** startet die Routine sofort, vor den geplanten Läufen. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Lauf hängen bleibt oder an dem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Lauf wird es erneut versucht.

Wenn ein Lauf durch einen Neustart, einen Verbindungsabbruch oder einen überlasteten KI-Dienst unterbrochen wird, versucht deine Machine es noch am selben Tag erneut: nach 1, 10, 30 und 120 Minuten sowie sobald dein KI-Tarif wieder Nutzung zulässt. Auf der Karte steht, wann der nächste Versuch stattfindet. Es bleibt der eine Lauf für dieses Datum, damit du nie zwei Ergebnisse erhältst. Möchtest du nicht warten? Tippe auf **Jetzt ausführen**.

Wenn es weiterhin nicht klappt oder der Tag vorbei ist, steht der Grund auf der Karte. Mit **Jetzt ausführen** startest du die Routine erneut. Bei einer Routine, die bei einem Ereignis startet, heißt die Schaltfläche **Erneut ausführen**.

## Ändern oder beenden

Die Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe der Routine. Ihr Rhythmus und bisherige Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** legst du einen neuen Rhythmus in eigenen Worten fest, zum Beispiel „jeden Werktag um 8 Uhr“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb des Fensters abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** hältst du die Läufe an, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Läufe werden später nicht ausgeführt. Mit **Stoppen** beendest du eine Routine endgültig.

Es passen bis zu 20 Routinen hinein, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder in ihrem Chat etwas schreibst, das für jeden Lauf gelten soll, zum Beispiel „nie Emojis verwenden“, wird auf der Aufgabe und im Chat unter der Antwort **Auch die Routine ändern** angeboten. Es wird angezeigt, was sich in den Formulierungen der Routine ändert. Geändert wird sie erst, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles wie bisher. Wenn du nur den Entwurf ändern möchtest, wird diese Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine findet heraus, wie.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine bereits Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im angegebenen Ordner ausgeführt, bei leerem Feld in deinem Home-Ordner. Die Laufzeit ist auf die angegebene Anzahl Sekunden begrenzt. Die Ausgabe wird an den Lauf weitergegeben. Ohne weitere Anweisungen wird die Ausgabe selbst zum Ergebnis.

Wenn zwei Läufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob eine Skill ausgeschaltet oder ein Befehl beziehungsweise Ordner nicht vorhanden oder nicht zugänglich ist oder ob eine Suchseite fehlt. Wenn ja, teilt sie es dir einmal mit und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Läufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine Routine, die du pausiert hast, bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei Fehlversuchen.

Mit **Prüfung** wird das Ergebnis nach dem Lauf als Eingabe verwendet. Wenn der Schritt mit einem Fehler endet, zeigt der Lauf **Hat nicht geklappt** und die Rückmeldung der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur in deinem Dashboard festgelegt. Ein Testlauf und **Ausprobieren** führen auch den Schritt „Daten holen“ aus und weisen darauf hin. Dabei wird trotzdem nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Ein Skriptschritt sollte daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden dir unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Änderungen am Job bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder Inhalte gelesen hat, die von einem Skript-Job gesammelt wurden, werden diese als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Bei **Nein danke** wirst du nie wieder nach diesem Job gefragt. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen unter Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag übernimmst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine anpassen. Mit **Erneut ausführen** wird er mit den aktuellen Formulierungen sofort ausgeführt, damit du neuere Ergebnisse siehst, etwa nach einem ruhigen Wochenende. Es wird nur gelesen und pro Tippen einmal ausgeführt. Das neue Ergebnis ersetzt das alte.

Wenn ein Chat zu einer Aufgabe zuvor einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten, mit einem Link zur Aufgabe. Mit **Hinzufügen** wird der alte Job gleichzeitig ausgeschaltet, damit nichts doppelt läuft.

Gleichzeitig warten höchstens drei weitere Vorschläge. Nach einer Woche erfolgreicher Läufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Ausgeschaltet wird er erst, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Anhand deiner Aktivitäten

Deine Machine erkennt auch Arbeiten, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens dreimal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine E-Mail, die du regelmäßig versendest, etwa einen wöchentlichen Bericht an dein Team;
- Newsletter und Update-E-Mails, die jede Woche wiederkommen;
- einen viel genutzten Slack-Kanal, in dem jede Woche andere schreiben;
- E-Mails, die du einzeln immer an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deinen Partner oder deine Partnerin. Eine wöchentliche Zusammenfassung erspart das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag beschreibt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander gefragt“ oder „6 E-Mails in 3 Wochen an Sam weitergeleitet“. Die Routine wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an einen Teamrückblick, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen wird nur, was auf dich zugeschnitten und klar nützlich ist: eine Nachrichtenzusammenfassung nur zu deinen eigenen Newslettern, nie eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und fügt höchstens einen neuen Vorschlag pro Woche hinzu, ohne Benachrichtigung. Bei **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem sie gesendet wurden. Arbeit und Privates werden daher nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Entscheidend ist, wer die Arbeit jedes Mal erledigt. Wenn du sie erledigst, erinnert dich eine [wiederkehrende Aufgabe](recurring.md) daran. Wenn deine Machine sie erledigt, ist es eine Routine, auch wenn du den Entwurf noch freigeben musst. Wenn du im Chat danach fragst, wird die passende Option gewählt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals eingeschlafen sind“.
