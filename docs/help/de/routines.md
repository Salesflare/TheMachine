---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel jeden Montag deine offenen Deals zusammenfassen. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: daa701b14e5e2599
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktag morgens die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe wird die Routine um 8:00 Uhr ausgeführt. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** probierst du andere Formulierungen oder einen neuen Namen aus und mit **Abbrechen** verwirfst du sie.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine einschalten. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Abos und Testphasen einmal im Monat). Auf ihrer Karte siehst du wie bei jeder Routine ihren Wortlaut. Mit **Bearbeiten** kannst du ihn oder ihren Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist (25 oder mehr in einer Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben eine Zeile mit der Anzahl und dem, was die Routine tun würde. Dort kannst du auf **Einschalten** oder **Nein danke** tippen.

„Spam aufräumen“ wird genauso vorgeschlagen, wenn du innerhalb einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie hier mit **Hinzufügen** hinzugefügt. Wenn du auf **Nein danke** tippst, wird sie nicht noch einmal vorgeschlagen. Das gilt auch für eine Vorlage, die du schon einmal hattest.

**Newsletter aufräumen** erstellt pro Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des letzten Tages. Für jeden gibt es die Optionen **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-Mail von deiner Adresse. Andernfalls meldet The Machine dich auf der Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, bist du selbst dran. In der Zeile steht der Grund, mit **Abmeldeseite öffnen**.

Möchtest du keine Aufgaben aus einer Mailingliste, aber ihre Mails behalten? Schreib im Chat zu einer dieser Mails: „Aus dieser Liste muss nichts zu einer Aufgabe werden.“

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst dadurch niemals von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldefunktion hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt pro Bereich eine Aufgabe mit Mails von unbekannten Absendern, die wie Spam aussehen. Für jede Mail gibt es die Optionen **Spam** oder **Kein Spam**. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, der Spam ist also meist schon da, bevor du dazu kommst. Solange die Aufgabe offen ist, werden neue Spam-Mails darin ergänzt.

Bei einer schreibgeschützt verbundenen Gmail-Adresse, wie auf einer gehosteten Machine, kann die Routine Mails nicht in den Spam verschieben. Dort führt **Spam** zu einem Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, erscheint in der Vorlage statt **Hinzufügen** die Option **Mail verbinden**.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in dem Thread selbst geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, zählen unter dem Namen der schreibenden Person, niemals unter dem der Gruppe.

Bei einem Absender, den du als **Kein Spam** markiert hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach landet, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist dann bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

Mit **Spam** wird nur diese Mail verschoben, niemals der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Auch Mails, die du selbst in den Spam verschoben hast, helfen der Routine dabei, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du es auf der Aufgabe bestätigst oder im [Chat](talk-live.md) Ja sagst. Tippe auf einen Absender, um zuerst die Mail zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen. Der Absender kann also nicht sehen, dass du die Mail geöffnet hast. Zu Absendern, über die du bereits entschieden hast, wirst du nicht noch einmal gefragt. Wenn an einem Tag keine Newsletter oder Spam-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du über alle Absender entschieden hast, ist die Aufgabe abgeschlossen und **Als erledigt markieren** erscheint darauf.

**Tägliche Zusammenfassung** sucht einmal täglich die wenigen Newsletter-Beiträge heraus, die deine Zeit wert sind, und fasst sie in einer Aufgabe zusammen. Bei jedem steht in einer Zeile, warum er für dich relevant ist. Tippe darauf, um die Mail zu lesen, oder nutze **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, niemals Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts besonders relevant ist, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Mails, die du öffnest, markierst oder ungelesen archivierst, und über **Mehr davon** und **Weniger davon** bei jedem Beitrag. Die Themen, nach denen sie sucht, stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst erkannt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage pro Newsletter. Dabei gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du den Wortlaut änderst, läuft sie wie jede andere Routine mit deinen Formulierungen.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Zu jeder Aufgabe gehört ein kurzer Glückwunsch-Entwurf, und zwar dort, wo du normalerweise mit der Person sprichst, zum Beispiel in ihrem WhatsApp-Chat oder in deinem E-Mail-Thread, und in ihrer Sprache. Er wird nur gesendet, wenn du ihn selbst abschickst. Wenn an einem Tag niemand Geburtstag hat, wird keine Aufgabe erstellt.

Die Geburtstage stammen aus deinen Kalendern (Geburtstagsereignisse und der Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie der Geburtstagskalender von Outlook), aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgendwo ein Geburtstag eingetragen ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook zu lesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Anschließend zeigt sie, wie viele Geburtstage sie gefunden hat und wer anhand von Vor- und Nachnamen Personen in deinem Graph entspricht. Namen, die mehr als eine Person haben, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der Seite der jeweiligen Person gespeichert: der Geburtstag und, wenn die Person noch kein Foto hat, ihr Facebook-Profilbild. Ein Geburtstag oder Bild, das du dort bereits eingetragen hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Routine liest die Seite nicht von selbst erneut. Dafür musst du auf der Aufgabe auf **Erneut importieren** tippen. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe auf der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite von selbst aus. The Machine meldet dich niemals selbst an.

Freunde, die niemand in deinem Graph hat, werden gezählt und mit einigen Namen angezeigt. Mit **… als persönliche Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Jeder Kontakt erhält einen Namen und Geburtstag und wird niemals mit einer Work Fleet geteilt. Namen von Personen, die bereits in deinem Graph sind oder dauerhaft gelöscht wurden, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** auf der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen und fasst deine Abos in einer Aufgabe zusammen. Darin stehen die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht noch einmal gefragt, außer der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Der Entwurf wird nur gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft. Wenn eine Testphase oder Verlängerung innerhalb von 7 Tagen kostenpflichtig wird, erstellt die Routine eine Aufgabe.

Soll etwas auf der Website des Anbieters erledigt werden, zum Beispiel der Wechsel zu einem kostenlosen Tarif, bitte darum im Chat der Aufgabe. Damit gibst du dein Okay: The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, muss von dir bestätigt werden (siehe [Ausführen](do-it.md)).

**In Kontakt bleiben** erinnert dich von Zeit zu Zeit daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du über Monate hinweg selbst und in beide Richtungen schreibst. Entferne jemanden mit ×.

Die Erinnerung kommt nur, wenn du deutlich länger als üblich keinen Kontakt hattest und es etwas Bestimmtes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine sie direkt nach diesem Datum erneut und berücksichtigt die neuesten Nachrichten der Person. Die Aufgabe enthält den Grund und einen kurzen Entwurf für eine Nachricht, dort, wo du normalerweise mit der Person sprichst, und in ihrer Sprache. Die Nachricht wird nur gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen gesendet und pro Person höchstens eine im Monat. An Personen, mit denen du vor Kurzem gesprochen hast, wird keine Erinnerung gesendet. Mit **Nicht nötig** wird bei dieser Person länger gewartet. Bei jedem weiteren Mal verlängert sich die Wartezeit.

Die Routine löst nie eine Benachrichtigung aus und bleibt privat: Sie wird niemals mit einer Work Fleet geteilt, basiert niemals auf Arbeit (also auf Inhalten, die in deinen Work-Konten eingegangen sind, oder auf einem Versprechen oder Fakt über die Arbeit) und erstellt, wenn möglich, Entwürfe in einer Unterhaltung außerhalb der Arbeit.

**Gebrauchte Fundstücke** überwacht eine Suche auf einer Gebrauchtwaren-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, ergänze Filter in eigenen Worten, zum Beispiel „unter 300, höchstens 30 km entfernt, kein ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du die Routine erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Anzeigen, die sie noch nicht kennt. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jede neue Anzeige, die die Filter erfüllt, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung und bewertet den Verkäufer anhand von Rezensionen, Bewertung und Kontodauer. Gute Angebote kommen in eine Aufgabe mit Foto, Titel, Preis und einem einzeiligen Urteil. Tippe auf ein Angebot, um die Anzeige im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Sobald du die Aufgabe als erledigt markierst, kommt das nächste Fundstück in eine neue Aufgabe. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine bleibt sparsam und rücksichtsvoll: Pro Durchlauf wird die Suche einmal gelesen und es werden höchstens 6 Anzeigen geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Anzeigen am Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI mit einem Foto. Beim ersten Durchlauf werden die neuesten Anzeigen geprüft und die übrigen als bereits gesehen eingetragen. Bei späteren Durchläufen werden daher nur neue Anzeigen berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, weist eine Aufgabe darauf hin. Tippe auf **Öffnen**, um die Seite im Browser von The Machine aufzurufen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut gelesen. The Machine meldet dich niemals selbst an und löst keine Prüfungen für dich. Sie kontaktiert, bietet oder kauft niemals etwas bei einem Verkäufer.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder andere Filter eingeben. Mit **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Onlineshops in deinen Mails und erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein Artikel voraussichtlich wieder fällig ist, erstellt die Routine eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem Datum deines letzten Kaufs.

Mit **Im Geschäft zur Kasse gehen** öffnet sich [der Warenkorb des Geschäfts](shop.md) mit demselben Artikel und derselben Menge, wenn The Machine eine Übereinstimmung bestätigen kann. Ist das nicht möglich, öffnet sie dort die Seite des Artikels. Prüfe die Bestellung und bezahle auf der Website des Geschäfts. The Machine kauft niemals etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in regelmäßigem Abstand. Ein einmaliger Kauf oder eine ungewöhnlich lange Pause führt daher zu keiner Aufgabe. Zurzeit liest die Routine Shops, die Shopify nutzen. Deine KI liest pro Durchlauf in einer kurzen Anfrage nur neue Bestellmails von diesen Shops. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Solange bei der Routine einer Vorlage der Wortlaut der Vorlage erhalten bleibt, läuft sie mit eigenem Code und ohne deinen KI-Tarif („Spam aufräumen“ listet neue Mails von unbekannten Absendern zuerst mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. „In Kontakt bleiben“ fragt nur nach der einen oder den zwei Personen, die sie ausgewählt hat). Ein neuer Name ändert daran nichts. Sobald du den Wortlaut änderst, läuft sie wie jede Routine mit deinen Formulierungen.

„Newsletter aufräumen“ und „Spam aufräumen“ enden weiterhin mit derselben Aufgabe und einer Auswahl für jede Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, statt eine Aufgabe pro Person zu erstellen. Mit **Zurück zur Vorlage** in **Bearbeiten** setzt du den ursprünglichen Wortlaut wieder ein.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Termine und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, gilt als fehlgeschlagen, niemals als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Sie öffnen niemals eine Adresse, die eigens dafür erstellt wurde, die gelesenen Inhalte zu übertragen. Nur eine Vorlage ändert Mails, und auch dann nur, was du auf der Aufgabe bestätigst.

Wenn eine Routine etwas veröffentlichen oder eine Nachricht senden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Durchlauf wird daraus eine Aufgabe, die du bestätigen kannst. Bei einem Testlauf wird der Entwurf nur angezeigt.

Der Name sagt, worum es geht und wo das Ergebnis landet. **Aus deiner Routine** darunter öffnet die Routine. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die Seite, auf der du es selbst tun kannst.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus die Nachricht oder der Beitrag versendet wird, zum Beispiel im Bereich „Arbeit“ für das X-Konto deines Unternehmens. Du musst sie also nie verschieben.

Ein Durchlauf kann deinen [Skills](skills.md) folgen, die aktiviert sind und zur Aufgabe der Routine passen. Nur passende Skills werden vollständig gelesen. Im Ergebnis werden sie unter **Verwendet:** aufgeführt. Ein Skill veranlasst eine Routine niemals dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder einem Tippen darauf öffnest du das ganze Ergebnis.

Jeder Durchlauf kennt das letzte Ergebnis und kann daher angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine ein Rezept für wiederkehrende Leseaufgaben erstellen, zum Beispiel dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen wird zuerst dieses Rezept mit einfachem Code ausgeführt. Die KI wählt nur aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbst und behebt den Fehler. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Es wird nur der neueste einmal ausgeführt. Jedes Datum wird genau einmal ausgeführt, auch nach einem Neustart.

Routinen werden nacheinander ausgeführt und warten, wenn dein KI-Tarif nur noch wenig Nutzung zulässt, wie alle Hintergrundaufgaben. **Jetzt ausführen** startet eine Routine sofort. Sobald das Ergebnis bereit ist, erscheint es auf der Karte.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Ausführungszeitpunkt und bisherige Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** legst du einen neuen Rhythmus in eigenen Worten fest, zum Beispiel „jeden Werktag um 8 Uhr“. Beide Ansichten bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb abbrechen.

In **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte auf **Fortsetzen** tippst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Was während der Pause verpasst wurde, wird später nicht nachgeholt. Mit **Stoppen** beendest du eine Routine dauerhaft.

Es können höchstens 20 Routinen angelegt werden, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** verwendest oder im Chat eine Notiz schreibst, die für jeden Durchlauf gelten soll, zum Beispiel „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option steht auf der Aufgabe und im Chat unter der Antwort. Du siehst, was sich am Wortlaut der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles unverändert. Bei einer Korrektur, die nur diesen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine findet den Rest heraus.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** zeigt die Schritte erst an, wenn die Routine welche hat. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, in dessen Ordner (oder, wenn dieser leer ist, in deinem Home-Ordner) und höchstens so lange, wie die angegebene Anzahl Sekunden. Die Ausgabe wird an den Durchlauf zur weiteren Verarbeitung übergeben. Wenn kein Wortlaut angegeben ist, wird die Ausgabe zum Ergebnis.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe übergeben. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** und die Fehlermeldung der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur in deinem Dashboard festgelegt. Bei einem Testlauf und mit **Ausprobieren** wird auch „Daten holen“ ausgeführt, und du wirst darauf hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas, also sollte ein Skriptschritt nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher in OpenClaw geplante Jobs erstellt hast, liest deine Machine sie aus, ändert sie aber niemals. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Vorschlag wurde einmal ausgeführt, du siehst also ein echtes Ergebnis.

Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Was der Job gesendet oder veröffentlicht hat, wird weggelassen. Wenn ein Job ein Skript ausgeführt oder die von einem Skript-Job gesammelten Daten gelesen hat, wird das als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wirst du zu diesem Job nicht noch einmal gefragt. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen unter „Aufgaben“ als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine anpassen. Mit **Erneut ausführen** startest du ihn sofort mit dem aktuellen Wortlaut, um neuere Ergebnisse zu sehen, zum Beispiel nach einem ruhigen Wochenende. Der Vorschlag liest nur und wird pro Tippen einmal ausgeführt. Das neue Ergebnis ersetzt das alte.

Es können höchstens drei Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus dem, was du tust

Deine Machine erkennt auch Arbeiten, die du regelmäßig erledigst, und bietet sie unter **Vorgeschlagen** als Routine an, auch ohne OpenClaw. Sie sucht nach Folgendem:

- derselben Bitte, mindestens dreimal hintereinander, zum Beispiel „jeden Montag die offenen Support-Tickets zusammenfassen“;
- einer Mail, die du regelmäßig sendest, zum Beispiel einem wöchentlichen Bericht an dein Team;
- Newslettern und Aktualisierungs-Mails, die jede Woche wiederkommen;
- einem aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, zum Beispiel einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander gefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“, und wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk etwa an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Support- oder Entwickler-Zusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Routinen, die für dich spezifisch und eindeutig nützlich sind: eine Nachrichten-Zusammenfassung nur über deine eigenen Newsletter, niemals eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal täglich und bringt höchstens einen neuen Vorschlag pro Woche, ohne Benachrichtigung. Mit **Nein danke** wird der Vorschlag nicht noch einmal angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem sie gesendet wurden. Arbeit und Privates werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig erledigst, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu erledigen. Eine Routine ist eine Aufgabe, die deine Machine selbst erledigt und dir anschließend zeigt. Nutze eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals ins Stocken geraten sind“.
