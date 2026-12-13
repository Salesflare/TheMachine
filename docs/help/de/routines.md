---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: a1715788e2c97eb0
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktag morgens die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie danach regelmäßig weiter, mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus und mit **Abbrechen** verwirfst du sie.

## Vorlagen

Unter **Vorlagen** am Ende der Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat). Auf ihrer Karte steht wie bei jeder Routine, was sie tut. Mit **Bearbeiten** kannst du den Text oder Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist (mindestens 25 pro Woche von mindestens 5 Absendern), steht über deinen Aufgaben, wie viele eingegangen sind und was die Routine tun würde. Daneben gibt es **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise vorgeschlagen, wenn du innerhalb einer Woche mindestens 5 Mails von Hand als Spam markiert hast. Mit **Einschalten** wird die Routine wie hier mit **Hinzufügen** hinzugefügt. **Nein danke** bedeutet, dass sie nicht noch einmal vorgeschlagen wird. Auch eine Vorlage, die du schon einmal hattest, wird nicht erneut vorgeschlagen.

Mit **Newsletter aufräumen** wird für jeden Bereich (Arbeit und Privat) eine Aufgabe mit den Newslettern des vergangenen Tages erstellt. Für jeden gibt es die Optionen **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet. Alternativ wird von deiner Adresse eine Abmelde-Mail gesendet, sofern das Senden aktiviert ist. Andernfalls meldet The Machine dich über die Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, bist du selbst dafür zuständig. In der Zeile steht, warum, und es gibt die Option **Abmeldeseite öffnen**.

Willst du keine Aufgaben zu einer Mailingliste, aber ihre Mails behalten? Schreib im Chat zu einer ihrer Mails: „Aus dieser Liste muss nichts zu einer Aufgabe werden“.

Quittungen, Bestellungen und Zahlungsmitteilungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group kommen, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst dadurch nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede Mail gibt es die Optionen **Spam** und **Kein Spam**. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, deshalb ist Spam meist schon erkannt, bevor du nachsiehst. Neue Spam-Mails kommen zur selben Aufgabe hinzu, solange sie offen ist.

Wenn Gmail nur lesend verbunden ist, wie auf einer gehosteten Machine, kann die Routine Mails nicht als Spam markieren. In diesem Fall führt **Spam** zu einem Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein Mailkonto verbunden, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in diesem Thread schon selbst geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group kommen, werden der schreibenden Person zugeordnet, nicht der Gruppe.

Zu einem Absender, den du als **Kein Spam** markiert hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach landet, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. Die Option **Spam** ist bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

**Spam** verschiebt nur diese eine Mail, nicht den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine außerdem dabei, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du es in der Aufgabe bestätigst oder in [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die Mail zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Internet nicht geladen. So kann der Absender nicht sehen, dass du die Mail geöffnet hast.

Zu Absendern, zu denen du dich entschieden hast, wirst du nicht erneut gefragt. Gibt es an einem Tag keine Newsletter oder Spam-Mails, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du dich zu allen Absendern entschieden hast, zeigt die Aufgabe an, dass sie abgeschlossen ist. Darin gibt es dann **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wenigen Newsletter-Inhalte ausgewählt, die deine Zeit wert sind, und in einer Aufgabe zusammengefasst. Zu jedem Inhalt steht in einem Satz, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder nutze **In deiner Mail öffnen**. Es geht nur um Newsletter, nie um Mails von Personen, Quittungen oder Absendern, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Routine lernt aus den Inhalten, die du öffnest, markierst oder ungelesen archivierst, und aus **Mehr davon** und **Weniger davon** bei den einzelnen Vorschlägen. Die Themen, nach denen sie sucht, stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst erkannt. Eine neue Zusammenfassung ersetzt die offene. Benachrichtigungen werden nie gesendet.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage pro Tag, bis zu einem Tageslimit. So bleiben die Kosten niedrig. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du den Text änderst, läuft sie wie jede andere Routine mit deinen Formulierungen.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt. Dazu gehören Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jeden Kontakt gibt es einen kurzen Grußentwurf in der Sprache der Person, dort, wo ihr normalerweise miteinander schreibt, zum Beispiel im WhatsApp-Chat oder im E-Mail-Thread. Der Gruß wird erst gesendet, wenn du ihn abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Google-Geburtstagsereignissen und dem Geburtstagskalender, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie dem Geburtstagskalender von Outlook), deinen Google-Kontakten auf einer selbst gehosteten Machine und einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgends ein Geburtstag hinterlegt ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du Geburtstage hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Danach siehst du, wie viele Geburtstage gefunden wurden und bei welchen Personen im Graph Vor- und Nachname übereinstimmen. Namen, die mehreren Personen zugeordnet werden könnten, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der Personen gespeichert. Auch das Facebook-Profilbild wird übernommen, wenn jemand noch kein Foto hat. Ein Geburtstag oder Bild, das du dort einträgst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Das geht über **Erneut importieren** in der Aufgabe. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nicht selbst an.

Freunde, die niemand im Graph hat, werden mit einigen Namen gezählt. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nachdem du auf **Speichern** getippt hast. Für jeden werden Name und Geburtstag gespeichert, aber nichts wird mit einer Work Fleet geteilt. Ein Name wird übersprungen, wenn ihn bereits jemand im Graph hat oder eine Person, die du dauerhaft gelöscht hast. Erinnerungen an Geburtstage erhältst du weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nach **Erneut importieren**.

Mit **Abos und Testphasen** werden einmal im Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen gelesen. Deine Abos erscheinen in einer Aufgabe mit den Kosten, dem nächsten Abbuchungsdatum und einem Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Routine sicher ist. Wenn nichts gefunden wird, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Zu einem behaltenen Abo wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Er wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob innerhalb der nächsten 7 Tage eine Testphase oder Verlängerung abgerechnet wird. Ist das der Fall, erstellt sie eine Aufgabe.

Soll etwas auf der Website des Anbieters erledigt werden, etwa der Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

Mit **In Kontakt bleiben** wirst du von Zeit zu Zeit daran erinnert, dich bei jemandem zu melden, der dir nahesteht, aber nur, wenn es dafür einen konkreten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du selbst seit Monaten regelmäßig hin und her schreibst. Entferne Personen mit ×.

Eine Erinnerung kommt nur, wenn du viel länger als sonst nicht mit der Person gesprochen hast und es etwas Konkretes zu sagen gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Neuigkeiten mit einem Datum in der Zukunft, etwa ein Umzug im nächsten Monat, werden kurz nach diesem Tag zusammen mit den neuesten Nachrichten noch einmal geprüft. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf erstellt, in der Sprache der Person und dort, wo ihr normalerweise miteinander schreibt. Die Nachricht wird erst gesendet, wenn du sie abschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen gesendet, höchstens eine pro Person im Monat und keine an Personen, mit denen du dich erst kürzlich unterhalten hast. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine länger, bevor sie dich für diese Person wieder erinnert. Jedes Mal verlängert sich die Wartezeit.

Die Routine sendet nie eine Benachrichtigung und bleibt privat. Sie wird nie mit einer Work Fleet geteilt, greift nie auf Arbeit zurück (also auf Inhalte aus deinen Work-Konten oder auf ein Versprechen oder eine Tatsache zur Arbeit) und erstellt den Entwurf außerhalb der Arbeit, wenn es dort eine Unterhaltung mit der Person gibt.

Mit **Gebrauchte Fundstücke** wird eine Suche auf einer Gebrauchtwaren-Website beobachtet, zum Beispiel Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, ergänze Filter in eigenen Worten, etwa „unter 300, höchstens 30 km entfernt, keine Angebote ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie erneut hinzufügen.

Alle 3 Stunden wird die Suche im eigenen Browser von The Machine geöffnet. Die Routine sucht nach Anzeigen, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jede neue Anzeige, die diese Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand des Artikels und anhand von Bewertungen, Sternebewertung und Alter des Kontos den Verkäufer. Gute Angebote kommen in eine Aufgabe mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um die Anzeige im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, kommen neue Fundstücke oben hinzu. Die Anzahl steigt und du bekommst erneut eine Benachrichtigung, denn gute Angebote sind oft schnell weg. Markiere die Aufgabe als erledigt, um mit dem nächsten Fundstück eine neue Aufgabe zu beginnen. Ein Durchlauf ohne passende Angebote ändert nichts.

Die Routine bleibt schonend und günstig: pro Durchlauf wird die Suche einmal gelesen und es werden höchstens 6 Anzeigen geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Anzeigen pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI und einem Foto. Beim ersten Durchlauf werden die neuesten Anzeigen geprüft und die übrigen als gesehen verbucht. Spätere Durchläufe zeigen deshalb nur Neues.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen blockiert, steht das in einer Aufgabe. Mit **Öffnen** kannst du die Seite im Browser von The Machine aufrufen. Melde dich selbst an oder löse die Prüfung dort. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nicht an und löst keine Prüfung für dich. Sie kontaktiert auch keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder Filter festlegen. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus einstellen, zum Beispiel „alle 6 Stunden“.

Mit **Nachbestellungen** werden Bestellbestätigungen von Onlineshops in deinen Mails gelesen. Die Routine erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein erneuter Kauf wahrscheinlich ansteht, erstellt sie eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem Datum deines letzten Kaufs.

Mit **Im Geschäft zur Kasse gehen** wird [der Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, sofern The Machine eine Übereinstimmung bestätigen kann. Andernfalls wird die Seite des Artikels geöffnet. Prüfe deine Bestellung und bezahle auf der Seite des Shops. The Machine kauft nie etwas für dich.

Dafür braucht die Routine mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Ein einmaliger Kauf oder eine ungewöhnlich lange Pause führt also zu keiner Aufgabe. Zurzeit werden Shops unterstützt, die Shopify verwenden. Deine KI liest pro Durchlauf nur neue Bestellmails dieser Shops und stellt dazu eine kurze Frage. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Mit **Punkte verbinden** werden einmal pro Woche deine aktuellen Threads nebeneinander gelesen. Die Routine sucht nach Dingen, die erst sichtbar werden, wenn man mehrere Threads zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Termin in der Familie fällt mit einer Buchung zusammen.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die Nachrichten, die sie miteinander verknüpft, und enthält einen fertigen Entwurf oder Plan. Arbeit und Privates werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine neue Aufgabe erstellt. Threads, die einmal verknüpft wurden, werden nicht erneut miteinander verknüpft. Wenn in einer Woche nichts Eindeutiges gefunden wird, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut geprüft. Eine Woche kostet deine KI deshalb nur ein paar kurze Fragen. Mit **Jetzt ausführen** wird die Routine sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt dir, was sie erstellen würde, ohne Aufgaben anzulegen.

Mit **Entdeckungen** wird einmal pro Woche im Web nach Dingen gesucht, die deine Arbeit beeinflussen könnten: einem passenden Förderprogramm oder einer Frist, einer Regel, die sich auf ein Projekt auswirkt, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Routine nutzt deine Projekte, Aufgaben, die seit Tagen offen sind, Informationen, die sie über dich gelernt hat, und deine Interessen aus der Zusammenfassung. Häufig wird nichts gefunden. Dann wird keine Aufgabe erstellt.

Arbeit und Privates werden getrennt betrachtet. Jede Entdeckung erscheint dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen. Innerhalb einer Woche wird nie zweimal nach demselben gesucht und dir wird nie zweimal dieselbe Seite angezeigt. **Nicht nötig** mit einer Begründung hilft der Routine, dazuzulernen. Zwei Entdeckungen zum selben Thema verhindern weitere. Mit **Ausführen** bei einer Entdeckung wird nur gelesen und ein Entwurf erstellt. Anmeldungen oder Nachrichten warten auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Begriffe aus deinen Zusammenfassungsthemen und das laufende oder nächste Jahr übermittelt, etwa „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Routine verwendet trotzdem ihren eigenen Code und die Formulierungen ändern nie, welche Informationen eine Suche übermitteln darf.

Die Suchen laufen über die Websuche, die auf deiner Machine bereits eingerichtet ist. Für jeden Durchlauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Sobald es erreicht ist, wird der Durchlauf beendet.

Solange die Routine einer Vorlage den Text der Vorlage verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. (Bei „Spam aufräumen“ werden neue Mails unbekannter Absender zuerst mit Code aufgelistet. Nur wenn welche gefunden werden, stellt die Routine deiner KI eine kurze Frage. „In Kontakt bleiben“ fragt nur nach den ein oder zwei Personen, die sie ausgewählt hat.) Ein neuer Name ändert daran nichts. Sobald du den Text änderst, läuft die Routine wie jede andere mit deinen Formulierungen.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Routine „Geburtstage“ zeigt ihr Ergebnis und höchstens einen Entwurf, statt für jede Person eine Aufgabe anzulegen. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du den ursprünglichen Text wieder her.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Termine und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen und nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten und veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Webseitenadressen und bekannte Websites. Nie öffnen sie eine Adresse, die eigens erstellt wurde, um gelesene Inhalte zu übermitteln. Nur eine Vorlage ändert Mails, und auch das nur, wenn du es in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine mit einem Beitrag oder einer Nachricht enden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Durchlauf erhältst du dazu eine Aufgabe, in der du den Entwurf bestätigen kannst. Ein Testlauf zeigt ihn nur an.

Der Name sagt, worum es geht und wo das Ergebnis landet. Mit **Aus deiner Routine** darunter öffnest du die Routine. Der Button benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du kannst ihn im Ergebnis veröffentlichen. Wenn The Machine das nicht für dich erledigen kann, öffnet der Button dort die Seite, auf der du es tun kannst.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus etwas gesendet wird, zum Beispiel unter „Arbeit“ für das X-Konto deines Unternehmens. Deshalb musst du sie nie in einen anderen Bereich verschieben.

Ein Durchlauf kann deine [Skills](skills.md) verwenden, sofern sie aktiviert sind. Welche Skills ausgewählt werden, richtet sich nach der Aufgabe der Routine. Nur passende Skills werden vollständig gelesen. Im Ergebnis stehen sie unter **Verwendet:**. Ein Skill kann eine Routine nie dazu bringen, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau zusammengeklappt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau öffnest du das vollständige Ergebnis.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt. So kann die Routine sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für Arbeitsschritte schreiben, die jedes Mal gleich sind, zum Beispiel, welche Mails oder Änderungen in GitHub geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt nur noch aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine die Inhalte selbst und repariert es. Das Rezept steht im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Es läuft nur der neueste Durchlauf, einmal. Jedes Datum wird genau einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander. Wenn dein KI-Tarif nur noch wenig Nutzung übrig hat, warten sie wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** wird eine Routine sofort gestartet, noch vor den geplanten Durchläufen. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Der nächste Durchlauf versucht es erneut.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe ändern. Der Zeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du in eigenen Worten einen neuen Rhythmus festlegen, zum Beispiel „jeden Werktag um 8 Uhr“. Beide Ansichten bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht nachgeholt. Mit **Stoppen** beendest du eine Routine dauerhaft.

Es können höchstens 20 Routinen gleichzeitig eingerichtet sein, auch pausierte zählen dazu. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** auswählst oder in ihrem Chat schreibst und deine Nachricht für alle Durchläufe gelten soll, zum Beispiel „nie Emojis verwenden“, wird **Auch die Routine ändern** angeboten. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Es wird angezeigt, was sich am Text der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles unverändert. Wenn du nur den aktuellen Entwurf ändern möchtest, wird keine Option angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine findet heraus, was zu tun ist.

Für fortgeschrittene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn eine Routine Skriptschritte enthält. **Daten holen** führt zuerst einen Befehl aus, und zwar in dessen Ordner (oder, wenn keiner angegeben ist, in deinem Home-Verzeichnis) und höchstens für die angegebene Anzahl von Sekunden. Die Ausgabe wird dem Durchlauf zur weiteren Verarbeitung übergeben. Ohne Text wird die Ausgabe selbst zum Ergebnis.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe übernommen. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Meldung der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl muss aus einer Zeile bestehen und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Skriptschritte legst du selbst fest, nur auf deinem Dashboard. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt und das entsprechend angezeigt. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas, deshalb sollten Skriptschritte nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw eingerichtet hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Änderungen am Job bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder Daten gelesen hat, die ein Skript-Job gesammelt hat, werden sie als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nie wieder vorgeschlagen. Ein Job, der dich an etwas erinnert hat, wird stattdessen unter „Aufgaben“ als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen, wie jede andere Routine. Mit **Erneut ausführen** startest du ihn sofort mit dem aktuellen Text, um neuere Ergebnisse zu sehen, zum Beispiel nach einem ruhigen Wochenende. Dabei wird nur gelesen. Pro Tippen erfolgt ein Durchlauf, dessen Ergebnis das alte ersetzt.

Es können höchstens drei Vorschläge gleichzeitig ausstehen. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Der Job wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie sucht nach:

- derselben Anfrage mindestens drei Mal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer Mail, die du regelmäßig sendest, zum Beispiel einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche wiederkommen;
- einem aktiven Slack-Kanal, in den andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner: Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, zum Beispiel einer monatlichen Genehmigung für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „Viermal hintereinander angefragt“ oder „In drei Wochen sechs Mails an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die speziell für dich und eindeutig nützlich sind: eine Nachrichtenzusammenfassung nur zu deinen eigenen Newslettern, nie eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine sucht höchstens einmal täglich und erstellt höchstens einen neuen Vorschlag pro Woche, ohne Benachrichtigung. Mit **Nein danke** wird derselbe Vorschlag nie wieder angezeigt. Weitergeleitete Mails und Antworten bleiben beim Konto, von dem aus sie gesendet wurden. Arbeit und Privates werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig erledigst und schließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine ist eine Aufgabe, die deine Machine selbst erledigt und dir anschließend zeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals eingeschlafen sind“.
