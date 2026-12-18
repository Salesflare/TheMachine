---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: ca907ca675d6b334
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Lauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus und mit **Abbrechen** verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und nenne die Aufgabe: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in meine Tabelle eintragen“.

Beim Testlauf wird der **Anhand des Verlaufs testen**-Modus verwendet: Er listet die Nachrichten der letzten 14 Tage auf, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft sie die neuesten paar Hundert Nachrichten und sagt, wie weit sie zurückreicht. Wenn deine Nachrichten erst später beginnen, etwa weil du ein neues Postfach verbunden hast, sagt sie, ab wann sie vorhanden sind. Über **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen statt des Rhythmus **Wann** und was passiert.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine anschließend wirklich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was sie gelesen und ausgelassen hat. Sie sendet und speichert nichts. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Wenn du auf diese Weise einen Skill ausführen möchtest, wähle ihn unter Lernen > Skills mit **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, sofern du nicht ausdrücklich einen Dienst nennst („in Slack“, „per Mail“) oder eine Besprechung erwähnst („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle bei acme.com“), damit nur diese berücksichtigt werden. Nenne ein Unternehmen, Work oder Personal, um den Bereich festzulegen.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen der Routine eingehen. Sie wird nie für importierte Nachrichten, für die ersten Nachrichten eines neu verbundenen Kontos, für deine eigenen Nachrichten oder für Inhalte ausgeführt, die The Machine erstellt hat, etwa einen Entwurf einer Routine.

Jeder Lauf bleibt im Bereich der Nachrichten, durch die er gestartet wurde: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Einfache Prüfungen stehen an erster Stelle: die Art der Nachricht, wer sie gesendet hat und ihr Bereich. Nur wenn deine Formulierung eine Beurteilung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Stapeln und mit einem täglichen Limit, damit es günstig bleibt.

Nachrichten aus derselben Unterhaltung starten einen Lauf. Eine Unterhaltung, die bereits einen Lauf gestartet hat, startet 12 Stunden lang keinen weiteren. Eine Direktnachricht in Slack zählt als eine Unterhaltung, ein Channel wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht und wird vom kleinen Modell gelesen. Wenn ein Lauf noch wartet, berücksichtigt er die neuen Nachrichten.

Auf der Karte steht, wie viele Läufe pro Tag gestartet werden: bis zu 50, sofern du keine andere Zahl auswählst. Unter **Zeitpunkt ändern** kannst du bei „Läufe pro Tag“ 20, 50, 100 oder „Unbegrenzt“ einstellen. Wenn das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort fortgesetzt.

Auch bei „Unbegrenzt“ gelten das tägliche Limit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem hat jede Routine ihr eigenes tägliches Nutzungslimit. Ist es aufgebraucht, wird sie bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem regelmäßigen Rhythmus und der Formulierung „immer wenn …“. **Pausieren** beendet die Prüfung. Nach **Fortsetzen** berücksichtigt die Routine wieder eingehende Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden und Entdeckungen einmal pro Woche und Abos und Testphasen einmal pro Monat. Auf der Karte steht die Formulierung wie bei jeder Routine. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen deaktiviert ist, also mindestens 25 in einer Woche von mindestens 5 Absendern, erscheint über deinen Aufgaben eine Zeile. Darin steht, wie viele Newsletter eingegangen sind und was die Routine tun würde. Du kannst sie mit **Einschalten** aktivieren oder mit **Nein danke** ablehnen.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie hier mit **Hinzufügen** hinzugefügt. Wenn du **Nein danke** wählst, wird sie nicht erneut angeboten. Eine Vorlage, die du schon einmal hattest, wird ebenfalls nie wieder angeboten.

**Newsletter aufräumen** erstellt für jeden Bereich, Arbeit und privat, eine Aufgabe mit den Newslettern des letzten Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden wird der Abmeldelink der Mailingliste verwendet oder, wenn das Senden aktiviert ist, eine Abmeldemail von deiner Adresse. Andernfalls meldet The Machine dich über die Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, eine CAPTCHA-Prüfung lösen oder eine Auswahl treffen musst, bist du selbst gefragt. In der Zeile steht der Grund und die Option **Abmeldeseite öffnen**.

Möchtest du keine Aufgaben von einer bestimmten Liste, aber ihre Mails behalten? Schreib in den Chat zu einer ihrer Mails: „Aus dieser Liste muss nichts zu einer Aufgabe werden.“

Belege, Bestellungen und Zahlungsmitteilungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen des Verfassers aufgeführt. Du wirst dadurch nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt für jeden Bereich eine Aufgabe mit Mails unbekannter Absender, die wie Spam aussehen. Für jede Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner und Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, damit Spam meist erkannt wird, bevor du ihn siehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie noch offen ist.

Wenn Gmail nur mit Leseberechtigung verbunden ist, wie bei einer gehosteten Machine, können Mails nicht in den Spam verschoben werden. In diesem Fall führt **Spam** zu einem Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein Mailkonto verbunden, steht in der Vorlage **Mail verbinden** statt **Hinzufügen**.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in diesem Thread selbst geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen des Verfassers gezählt, nie unter dem der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht erneut abgefragt. Wenn eine Mail von einem Absender, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach eingeht, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

**Spam** verschiebt nur diese Mail, nie den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen ebenfalls dabei, ähnliche Mails zu erkennen.

Nichts ändert sich, bis du es in der Aufgabe bestätigst oder im Chat unter [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und nichts ändert sich. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Web nicht geladen, damit der Absender nicht sehen kann, dass du die Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam eingehen, wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du für alle Absender eine Entscheidung getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist. Dort findest du dann auch **Als erledigt markieren**.

**Tägliche Zusammenfassung** wählt einmal täglich in einer Aufgabe die wenigen Newsletter-Beiträge aus, die deine Zeit wert sind. Bei jedem steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, nie Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls nie berücksichtigt. Wenn nichts heraussticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand dessen, was du öffnest, markierst oder ungelesen archivierst, und anhand von **Mehr davon** und **Weniger davon** bei jeder Auswahl. Die ausgewählten Themen findest du auf der Routinenkarte unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie sendet nie eine Benachrichtigung.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage, mit einem Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du den Zeitpunkt fest. Sobald du die Formulierung änderst, läuft sie wie jede Routine anhand deiner Angaben.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Dazu zählen Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person gibt es einen kurzen Grußentwurf in dem Chat, in dem ihr normalerweise miteinander sprecht, zum Beispiel im WhatsApp-Chat oder im Mailverlauf, und zwar in der Sprache der Person. Die Nachricht wird erst gesendet, wenn du sie selbst abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: aus Geburtstagsereignissen und dem Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie aus dem Geburtstagskalender von Outlook. Außerdem kommen sie aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn in keiner dieser Quellen ein Geburtstag zu finden ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jedes Freundes aus. Sie zeigt an, wie viele Geburtstage gefunden wurden und bei wem sie anhand des Vor- und Nachnamens eine Übereinstimmung mit Personen in deinem Graph gefunden hat. Wenn es mehrere Personen mit demselben Namen gibt, wird der Eintrag übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten übernommen, und zwar auf der Seite jeder Person: der Geburtstag und, wenn noch kein Foto vorhanden ist, das Facebook-Profilbild. Ein Geburtstag oder Foto, das du dort festgelegt hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Routine liest die Daten nicht selbstständig erneut aus. Das kannst du über **Erneut importieren** in der Aufgabe tun. Du musst im Browser bei Facebook angemeldet sein. Wenn du es nicht bist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbst aus. The Machine meldet dich nie selbst an.

Freunde, die niemand in deinem Graph hat, werden mit einigen Namen gezählt. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie werden nie mit einer Work Fleet geteilt. Ein Name, den bereits jemand in deinem Graph hat, oder den eine Person hatte, die du dauerhaft gelöscht hast, wird übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nachdem du **Erneut importieren** ausgewählt hast.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsmitteilungen und listet deine Abos in einer Aufgabe auf. Für jedes Abo stehen die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Für ein Abo, das du behalten möchtest, wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. **Kündigen** führt dich zur Kündigungsseite des Anbieters oder erstellt einen Entwurf mit der Bitte um Kündigung. Die Nachricht wird erst gesendet, wenn du sie selbst abschickst. Zwischen den monatlichen Durchläufen prüft die Routine jeden Tag, ob innerhalb von 7 Tagen eine Testphase oder Verlängerung endet. Dann erstellt sie eine Aufgabe.

Wenn die Routine etwas auf der Website des Anbieters erledigen soll, zum Beispiel zu einem kostenlosen Tarif wechseln, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung. The Machine führt sie in ihrem Browser aus. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Infos findest du unter [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich von Zeit zu Zeit daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Grund gibt. Wähle auf der Karte aus einer kurzen Liste von Personen, mit denen du selbst seit Monaten regelmäßig in beide Richtungen schreibst. Mit **Jemand anderes** kannst du alle anderen Personen in deinem Graph über Namen oder Adresse suchen. Mit der Eingabetaste fügst du den obersten Treffer hinzu, mit Esc schließt du die Liste. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne Personen mit ×.

Eine Erinnerung wird nur erstellt, wenn du dich deutlich länger als sonst nicht gemeldet hast und es einen konkreten Anlass gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Datum anhand der neuesten Nachrichten erneut. Sie erstellt eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf in dem Chat, in dem ihr normalerweise miteinander sprecht, und zwar in der Sprache der Person. Die Nachricht wird erst gesendet, wenn du sie selbst abschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und höchstens eine pro Person und Monat. Personen, mit denen du dich kürzlich unterhalten hast, werden nicht berücksichtigt. Mit **Nicht nötig** sorgst du dafür, dass die Routine bei dieser Person länger wartet. Mit jeder weiteren Auswahl wartet sie noch länger.

Die Routine sendet nie eine Benachrichtigung und bleibt in Personal. Sie wird nie mit einer Work Fleet geteilt, greift nie auf Arbeitsinhalte zurück, also auf Inhalte in deinen Work-Konten oder auf Versprechen und Fakten zur Arbeit, und erstellt einen Entwurf außerhalb der Arbeit, wenn du dort mit der Person sprichst.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du weitere Filter in eigenen Worten hinzufügen, etwa „unter 300, höchstens 30 km entfernt, kein ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Füge sie also für die nächste Suche erneut hinzu.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand sowie anhand von Bewertungen, Rezensionen und Alter des Kontos den Verkäufer. Gute Angebote werden in einer Aufgabe gesammelt. Zu jedem gehören Foto, Titel, Preis und eine kurze Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, der Zähler erhöht und du erneut benachrichtigt, denn gute Angebote sind schnell weg. Wenn du die Aufgabe als erledigt markierst, beginnt für das nächste Fundstück eine neue. Wenn bei einem Lauf nichts Gutes dabei ist, ändert sich nichts.

Die Routine arbeitet ressourcenschonend: pro Lauf wird die Suche einmal gelesen, höchstens 6 Angebote werden geöffnet, mit einer Pause dazwischen, und über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Bei jeder Prüfung stellt die Routine deiner KI eine kurze Frage und zeigt ihr ein Foto. Beim ersten Lauf werden die neuesten Angebote geprüft und der Rest als bereits gesehen erfasst. Bei späteren Läufen werden nur neue Angebote berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Bot-Prüfung anzeigt oder das Auslesen blockiert, erklärt eine Aufgabe das. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Lauf wird die Seite erneut gelesen. The Machine meldet sich nie für dich an und löst keine Prüfungen. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Routinenkarte kannst du eine neue Adresse oder Filter festlegen. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus einstellen, etwa „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Onlineshops in deiner Mail und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich wieder Zeit für einen Kauf ist, erstellt die Routine eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem Datum des letzten Kaufs.

Mit **Im Geschäft zur Kasse gehen** wird [der Bezahlvorgang des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, sofern The Machine eine Übereinstimmung bestätigen kann. Andernfalls wird die Artikelseite geöffnet. Prüfe deine Bestellung und bezahle auf der Seite des Shops. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Ein einmaliger Kauf oder ein ungewöhnlich großer Abstand führt daher zu keiner Aufgabe. Zurzeit liest sie Shops, die Shopify verwenden. Deine KI liest nur neue Bestellmails von diesen Shops. Pro Lauf stellt sie eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Aufgaben, die erst erkennbar werden, wenn verschiedene Threads zusammen betrachtet werden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung, oder ein Familientermin fällt mit einer Buchung zusammen.

Die Routine erstellt höchstens vier Aufgaben pro Woche. Jede zitiert die zusammengehörigen Nachrichten und enthält einen fertigen Entwurf oder Plan. Arbeit und Personal werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe dasselbe abdeckt, wird keine Aufgabe erstellt. Einmal zusammengeführte Threads werden nicht erneut zusammengeführt. Wenn es in einer Woche nichts Eindeutiges gibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut. Daher benötigt die Routine pro Woche nur einige kurze Anfragen an deine KI. Mit **Jetzt ausführen** startet sie sofort. Mit **Ausprobieren** unter **Bearbeiten** siehst du, was sie erstellen würde, ohne dass Aufgaben angelegt werden.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die deine Arbeit verändern könnten: nach einer Förderung oder Frist, die zu deiner Arbeit passt, nach einer Regel, die sich auf ein Projekt auswirkt, oder nach einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Routine berücksichtigt deine Projekte, tagelang offene Aufgaben, ihre Erkenntnisse über dich und deine Interessen an Zusammenfassungen. Oft findet sie nichts. Dann wird keine Aufgabe erstellt.

Arbeit und Personal werden getrennt betrachtet. Jede Entdeckung wird dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen angezeigt. Dieselbe Sache wird nie zweimal in einer Woche gesucht und dieselbe Seite wird dir nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Entdeckungen zum selben Thema beenden die Suche danach. **Ausführen** liest eine Entdeckung nur aus und erstellt Entwürfe. Eine Anmeldung oder das Senden wartet auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Wörter aus deinen Themen für Zusammenfassungen und das aktuelle oder nächste Jahr gesendet, etwa „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach die Routine sucht. Sie läuft aber weiterhin mit ihrem eigenen Code. Die Formulierungen ändern nie, was eine Suche senden darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Lauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Wenn es erreicht ist, wird der Lauf beendet.

Solange die Routine einer Vorlage deren Formulierungen verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. Spam aufräumen listet neue Mails unbekannter Absender zuerst mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. In Kontakt bleiben fragt nur nach den ein oder zwei ausgewählten Personen. Ein neuer Name ändert daran nichts. Sobald du die Formulierung änderst, läuft die Routine wie jede andere anhand deiner Angaben.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, aber keine eigene Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprüngliche Formulierung wieder her.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine die benötigten Inhalte, etwa deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite Routinen an. Für jedes Ergebnis steht **Bereit**, **Nichts Neues** mit Begründung oder **Hat nicht geklappt** mit Begründung. Ein Lauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als abgeschlossen.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder über eine Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine Adresse, die erstellt wurde, um gelesene Inhalte zu übermitteln. Nur eine Vorlage ändert Mails, und auch dann nur, wenn du es in ihrer Aufgabe bestätigst.

Wenn die Aufgabe einer Routine mit einem Beitrag oder einer Nachricht enden soll, führt sie alle Schritte bis dahin aus und zeigt den Entwurf, etwa **Würde auf X veröffentlichen:**. Nach einem echten Lauf wird daraus eine Aufgabe, die du bestätigen kannst. Bei einem Testlauf wird der Entwurf nur angezeigt.

Der Name beschreibt, worum es geht und wo es erscheint. Über **Aus deiner Routine** darunter kannst du die Routine öffnen. Die Schaltfläche benennt den Schritt, etwa **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die Seite, auf der du es tun kannst.

Die Aufgabe beginnt im Bereich des Kontos, über das sie gesendet wird, etwa Work für das X-Konto deines Unternehmens. Daher musst du sie nie verschieben.

Ein Lauf kann deinen aktivierten [Skills](skills.md) folgen, die anhand der Aufgabe der Routine ausgewählt werden. Nur passende Skills werden vollständig gelesen. Das Ergebnis führt sie unter **Verwendet:** auf. Ein Skill lässt eine Routine nie etwas senden oder ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb etwaiger Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen darauf öffnest du das ganze Ergebnis.

Jeder Lauf kennt das letzte Ergebnis und kann deshalb sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Lauf kann deine Machine ein Rezept für wiederkehrende Leseschritte erstellen, etwa welche Mails oder GitHub-Änderungen berücksichtigt werden sollen. Bei den nächsten Läufen werden diese Schritte zuerst mit einfachem Code erledigt. Die KI wählt dann nur noch die relevanten Inhalte aus und formuliert das Ergebnis. So werden weniger Tokens verwendet. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine die Inhalte selbst und repariert es. Das Rezept wird im Menü ⋯ unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Läufe nicht gesammelt. Nur der neueste Lauf wird einmal ausgeführt. Jeder Termin wird nur einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn dein KI-Tarif nur wenig Nutzung zulässt, wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** startest du die Routine sofort, noch vor den geplanten Läufen. Sobald das Ergebnis bereit ist, erscheint es auf der Karte. Wenn ein Lauf hängen bleibt oder an dem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Lauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du ihren Namen und ihre Aufgabe. Der Zeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten festlegen, etwa „jeden Werktag um 8 Uhr“. Bei beiden Optionen kannst du **Speichern** oder **Abbrechen** wählen. Am Computer kannst du auch mit Esc oder einem Klick außerhalb des Fensters abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Bis du **Speichern** auswählst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Läufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Versäumte Läufe werden nach dem Pausieren nicht nachgeholt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können höchstens 20 Routinen vorhanden sein, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder im Chat darum bittest und deine Anmerkung für alle künftigen Läufe gedacht ist, etwa „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Du siehst, was sich an der Formulierung der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Für eine Änderung nur an diesem Entwurf wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine findet den Rest heraus.

Für fortgeschrittene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn eine Routine Skriptschritte hat. Mit **Daten holen** wird zuerst ein Befehl im zugehörigen Ordner ausgeführt. Ist kein Ordner angegeben, wird der Basisordner verwendet. Die Ausführung dauert höchstens so viele Sekunden, wie festgelegt sind. Die Ausgabe wird an den Lauf weitergegeben. Wenn kein Text angegeben ist, wird die Ausgabe zum Ergebnis.

Mit **Prüfung** wird das Ergebnis nach dem Lauf als Eingabe verwendet. Wenn der Befehl mit einem Fehler endet, zeigt der Lauf **Hat nicht geklappt** und die Meldung der Prüfung an. Ein fehlgeschlagener Befehl unter Daten holen wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt. Es gibt also keine Pipes oder Variablen. Skriptschritte werden von dir festgelegt und sind nur auf deinem Dashboard verfügbar. Bei einem Testlauf und bei **Ausprobieren** wird auch Daten holen ausgeführt, worauf hingewiesen wird. Dabei wird weiterhin nichts gesendet oder gespeichert. Routinen senden nie etwas. Ein Skriptschritt sollte deshalb nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du zuvor geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Jobs, die sich als Routinen eignen, werden unter **Vorgeschlagen** angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Korrekturen am Job bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder die von einem Skript gesammelten Inhalte gelesen hat, wird das Skript als Daten holen übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nicht erneut angeboten. Ein Job, der dich an etwas erinnert hat, wird stattdessen unter Aufgaben als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ ändern. Mit **Erneut ausführen** startest du ihn mit seiner aktuellen Formulierung sofort, um neuere Ergebnisse zu sehen, zum Beispiel nach einem ruhigen Wochenende. Der Job liest nur, wird pro Tippen einmal ausgeführt und ersetzt das alte Ergebnis durch das neue.

Es warten höchstens drei Vorschläge gleichzeitig. Nach einer Woche erfolgreicher Läufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch wiederkehrende Aufgaben und bietet sie unter **Vorgeschlagen** als Routine an, auch ohne OpenClaw. Sie sucht nach Folgendem:

- derselben Anfrage mindestens dreimal hintereinander, etwa „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer Mail, die du regelmäßig sendest, etwa einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche eingehen;
- einem belebten Slack-Channel, in dem andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, etwa einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, etwa „Viermal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk an eine Zusammenfassung fürs Team, eine kurze Vorbereitung für einen wöchentlichen Anruf, eine Support- oder Dev-Zusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Es werden nur Vorschläge gemacht, die genau zu dir passen und klar nützlich sind: Eine Nachrichtenzusammenfassung bezieht sich nur auf deine eigenen Newsletter, nie auf allgemeine Nachrichten. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und fügt höchstens einen neuen Vorschlag pro Woche hinzu. Sie sendet keine Benachrichtigung. Mit **Nein danke** wird dieser Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden. Work und Personal werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine ist eine Aufgabe, die deine Machine selbst erledigt und dir anschließend zeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag sagen, welche Deals eingeschlafen sind“.
