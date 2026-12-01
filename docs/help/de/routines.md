---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel eine Zusammenfassung deiner offenen Deals am Montag. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: e2ba7f2d13f62b18
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf „**Hinzufügen**“.

Wenn du keine Uhrzeit angibst, läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit „**Hinzufügen**“ wird zuerst ein Probelauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit „**Hinzufügen**“ läuft sie danach regelmäßig, mit „**Ändern**“ kannst du andere Worte oder einen neuen Namen ausprobieren und mit „**Abbrechen**“ verwirfst du sie.

## Vorlagen

Unter „**Vorlagen**“ am Ende der Routinen kannst du mit „**Hinzufügen**“ eine fertige Routine einschalten. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Abos und Testphasen einmal im Monat). Auf ihrer Karte stehen wie bei jeder Routine ihre Worte. Mit „**Bearbeiten**“ kannst du sie oder ihren Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen ausgeschaltet ist (mindestens 25 in einer Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben ein Hinweis mit der Anzahl und der vorgeschlagenen Aktion. Dazu gibt es die Optionen „**Einschalten**“ und „**Nein danke**“.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du in einer Woche mindestens 5 Mails von Hand in den Spam verschoben hast. Mit „**Einschalten**“ wird die Routine wie mit „**Hinzufügen**“ hier hinzugefügt. Mit „**Nein danke**“ wird sie nicht wieder angeboten. Das gilt auch für eine Vorlage, die du schon einmal hattest.

Mit „**Newsletter aufräumen**“ wird für jeden Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des vergangenen Tages erstellt. Für jeden gibt es die Optionen „**Behalten**“ oder „**Abmelden**“. Zum Abmelden wird der Ein-Klick-Link des Newsletters verwendet. Wenn das Senden aktiviert ist, kann sich die Machine auch über deine Adresse per E-Mail abmelden. Andernfalls meldet sich The Machine über die Seite des Newsletters in ihrem eigenen Browser ab. Falls du dich dort anmelden, ein Captcha lösen oder etwas auswählen musst, ist das deine Sache. In der Zeile steht warum. Dort gibt es auch die Option „**Abmeldeseite öffnen**“.

Wenn du nur verhindern möchtest, dass eine Liste Aufgaben erstellt, ihre Mails aber behalten willst, schreib im Chat zu einer ihrer Mails: „Aus dieser Liste muss nichts zu einer Aufgabe werden“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie Google Groups eingehen, werden unter dem Namen der schreibenden Person aufgeführt und melden dich nie von der Gruppe ab. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile „**Selbst abmelden**“.

Mit „**Spam aufräumen**“ wird für jeden Bereich eine Aufgabe mit Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede Mail gibt es die Optionen „**Spam**“ oder „**Kein Spam**“. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass der Spam normalerweise schon dort ist, bevor du nachsiehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Bei einem schreibgeschützt verbundenen Gmail-Konto, wie auf einer gehosteten Machine, können Mails nicht in den Spam verschoben werden. Dort führt „**Spam**“ zu einem Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein Mailkonto verbunden, steht in der Vorlage statt „**Hinzufügen**“ die Option „**Mail verbinden**“.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in diesem Thread selbst geschrieben hast. Wenn wieder eine Mail von einem Absender durchkommt, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, erscheint sie in der nächsten Aufgabe mit dem Hinweis „**Schon einmal als Spam markiert**“. Mails, die du selbst in den Spam verschoben hast, helfen der Machine außerdem, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du es in der Aufgabe bestätigst. Tippe auf einen Absender, um die Mail zuerst zu lesen. Sie bleibt ungelesen und es ändert sich nichts. Bei Spam aufräumen werden Bilder aus dem Internet nicht geladen. Der Absender kann also nicht sehen, dass du die Mail geöffnet hast. Zu Absendern, über die du schon entschieden hast, wirst du nicht erneut gefragt. An einem Tag ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du für alle Absender entschieden hast, zeigt die Aufgabe an, dass sie abgeschlossen ist. Außerdem gibt es dort die Option „**Als erledigt markieren**“.

Mit „**Tägliche Zusammenfassung**“ werden einmal am Tag die interessantesten Newsletter-Beiträge in einer Aufgabe zusammengestellt. Zu jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe auf einen Beitrag, um die Mail zu lesen, oder verwende „**In deiner Mail öffnen**“. Es werden nur Newsletter berücksichtigt, nie Mails von Personen, Quittungen oder Absender, von denen du dich abgemeldet hast, und nie bereits gelesene Inhalte. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Machine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, markierst oder ungelesen archivierst, sowie über „**Mehr davon**“ und „**Weniger davon**“ bei einzelnen Empfehlungen. Die Themen, nach denen sie sucht, findest du auf der Karte der Routine unter „**Mehr zu**“ und „**Weniger zu**“. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Machine selbst gelernt. Eine neue Zusammenfassung ersetzt die noch offene. Sie sendet nie eine Benachrichtigung.

Die Machine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Das tägliche Limit hält die Kosten niedrig. Mit „**Zeitpunkt ändern**“ legst du die Uhrzeit fest. Sobald du die Routine bearbeitest, läuft sie mit deinen Worten wie jede andere Routine.

Mit „**Geburtstage**“ wird für jeden engen Kontakt, dessen Geburtstag heute ist, eine Aufgabe erstellt. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Für jede Person gibt es einen kurzen Grußentwurf in dem Kanal, über den ihr normalerweise sprecht, etwa im WhatsApp-Chat oder in eurem E-Mail-Verlauf, und in der Sprache der Person. Der Gruß wird erst gesendet, wenn du ihn abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Geburtstagsereignisse von Google und der Kalender „Geburtstage“, der jeden Morgen ausgelesen wird, auch wenn er nicht synchronisiert ist, sowie der Outlook-Kalender „Geburtstage“), aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn in keiner dieser Quellen ein Geburtstag gespeichert ist, steht im Ergebnis „**Noch keine Geburtstagsinfos**“ und es wird erklärt, wie du welche hinzufügen kannst.

„**Geburtstage aus Facebook importieren**“: Wenn Geburtstage eingeschaltet sind, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf „**Importieren**“. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage deiner Freunde aus. Sie zeigt an, wie viele Geburtstage sie gefunden hat und welche Personen im Graph anhand ihres Vor- und Nachnamens zugeordnet wurden. Namen, die mehr als eine Person hat, werden übersprungen und aufgelistet.

Nur mit „**Speichern**“ werden die Daten auf der Seite jeder Person übernommen: der Geburtstag und, wenn die Person noch kein Foto hat, ihr Facebook-Profilbild. Ein Geburtstag oder Bild, das du dort selbst festgelegt hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts geändert.

Die Seite wird nicht automatisch erneut ausgelesen. Das geht über „**Erneut importieren**“ in der Aufgabe. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe in der Aufgabe auf „**Bei Facebook anmelden**“ und melde dich dort an. Sobald du angemeldet bist, liest die Machine die Seite selbst aus. The Machine meldet dich nicht an.

Freunde, die niemand in deinem Graph kennt, werden gezählt und mit einigen Namen angezeigt. Mit „**Alle als persönliche Kontakte hinzufügen**“ kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen, aber nie mit einer Work Fleet geteilt. Personen, deren Namen bereits jemand im Graph hat oder die du endgültig gelöscht hast, werden übersprungen. Geburtstags-Erinnerungen erhältst du weiterhin nur für Personen, denen du schreibst.

Mit „**Rückgängig**“ in der Aufgabe werden genau diese Personen wieder entfernt, auch nach „**Erneut importieren**“.

„**Abos und Testphasen**“ liest einmal im Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen und sammelt deine Abos in einer Aufgabe: die Kosten, den nächsten Abbuchungstermin sowie einen Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Machine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo „**Behalten**“ oder „**Kündigen**“. Bei einem Abo, das du behalten möchtest, wirst du nicht noch einmal gefragt, außer der Preis ändert sich. Mit „**Kündigen**“ erhältst du entweder einen Link zur Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Er wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft. Wenn eine Testphase oder Verlängerung innerhalb von 7 Tagen abgebucht wird, erstellt die Machine eine Aufgabe.

Wenn du möchtest, dass die Machine etwas auf der Website erledigt, etwa zu einem kostenlosen Tarif wechselt, bitte im Chat der Aufgabe darum. Deine Anfrage gilt als Zustimmung: The Machine führt die Aktion in ihrem Browser aus. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

Mit „**In Kontakt bleiben**“ erinnert dich die Machine ab und zu daran, dich bei jemandem zu melden, der dir nahesteht, aber nur, wenn es einen konkreten Anlass gibt. Wähle auf der Karte aus einer kurzen Liste von Personen, mit denen du über Monate selbst in beide Richtungen geschrieben hast, wen du einbeziehen möchtest. Mit × entfernst du Personen.

Eine Erinnerung kommt nur, wenn du viel länger als sonst nicht mit der Person gesprochen hast und es einen konkreten Gesprächsanlass gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug nächsten Monat, prüft die Machine direkt nach diesem Datum erneut die neuesten Nachrichten. Die Erinnerung erscheint in einer Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf in dem Kanal, über den ihr normalerweise sprecht, und in der Sprache der Person. Die Nachricht wird erst gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Machine sendet höchstens zwei Erinnerungen pro Woche, eine pro Person und Monat und keine an Personen, mit denen du kürzlich gesprochen hast. Mit „**Nicht nötig**“ wartest du bei dieser Person länger, und mit jedem weiteren Mal wird die Wartezeit länger.

Die Machine sendet nie eine Benachrichtigung. Die Routine bleibt privat: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf beruflichen Inhalten (also nicht auf dem, was in deinen Work-Konten eingegangen ist, oder auf einem Versprechen oder einer Tatsache zur Arbeit) und wird, wenn möglich, außerhalb der Arbeit verfasst.

„**Gebrauchte Fundstücke**“ beobachtet eine Suche auf einer Secondhand-Seite wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisseite und füge sie nach „**Hinzufügen**“ ein. Wenn du möchtest, kannst du in eigenen Worten weitere Filter angeben, zum Beispiel „unter 300, im Umkreis von 30 km, kein ‚Ersatzteil‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Machine die Suche in ihrem eigenen Browser und sucht nach Anzeigen, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jede neue Anzeige, die diese Filter besteht, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung sowie den Verkäufer anhand von Bewertungen, Rezension und Kontoalter. Gute Angebote landen in einer Aufgabe mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um die Anzeige im Browser der Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Sobald du die Aufgabe als erledigt markierst, kommt das nächste Fundstück in eine neue Aufgabe. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine arbeitet sparsam und rücksichtsvoll: pro Durchlauf wird die Suche einmal ausgelesen und es werden höchstens 6 Anzeigen geöffnet, mit einer Pause dazwischen. Über alle deine Suchen hinweg werden höchstens 40 Anzeigen am Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI und einem Foto. Beim ersten Durchlauf werden die neuesten Anzeigen geprüft und die übrigen als bereits gesehen markiert. Bei späteren Durchläufen kommen daher nur neue Anzeigen dazu.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, informiert dich eine Aufgabe darüber. Mit „**Öffnen**“ kannst du die Seite im Browser der Machine ansehen. Melde dich selbst an oder löse dort die Prüfung. Beim nächsten Durchlauf liest die Machine die Seite erneut aus. The Machine meldet dich nicht an, löst keine Prüfungen für dich und kontaktiert, beitet oder kauft nie etwas bei Verkäufern.

Mit „**Suche ändern**“ auf der Karte der Routine kannst du eine neue Adresse oder neue Filter angeben. Mit „**Zeitpunkt ändern**“ kannst du den Rhythmus ändern, zum Beispiel auf „alle 6 Stunden“.

„**Nachbestellungen**“ liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, welche Artikel du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn ein Artikel wahrscheinlich wieder fällig ist, erstellt die Machine eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem Datum deines letzten Kaufs. Mit „**Im Store öffnen**“ gelangst du zur Produktseite und kannst den Artikel selbst kaufen. Für dich wird nichts gekauft.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in regelmäßigem Abstand. Ein einmaliger Kauf oder ein ungewöhnlich langer Abstand führt deshalb nicht zu einer Aufgabe. Zurzeit liest sie Bestellungen von Shops, die Shopify verwenden. Deine KI liest pro Durchlauf nur neue Bestellmails dieser Shops und stellt dazu eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Solange eine Vorlagenroutine die ursprünglichen Worte der Vorlage verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. Spam aufräumen listet zum Beispiel zuerst neue Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. In Kontakt bleiben fragt nur nach den ein oder zwei Personen, die die Routine ausgewählt hat. Sobald du die Worte änderst, läuft sie wie jede andere Routine mit deinen Worten.

Newsletter aufräumen und Spam aufräumen enden weiterhin mit derselben Aufgabe und einer Auswahl für jede Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf, statt eine Aufgabe pro Person zu erstellen. Mit „**Zurück zur Vorlage**“ in „**Bearbeiten**“ setzt du die ursprünglichen Vorlagenworte wieder ein.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine die benötigten Inhalte aus, etwa deine Nachrichten, Termine und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Jedes Ergebnis ist mit „**Bereit**“, „**Nichts Neues**“ (mit Begründung) oder „**Hat nicht geklappt**“ (mit Begründung) gekennzeichnet. Ein Durchlauf, der ohne Ergebnis endet, gilt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden keine Nachrichten, antworten nicht, posten nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Webadressen und bekannte Websites. Sie öffnen nie eine Adresse, die ausgelesene Inhalte enthält. Nur eine Vorlage ändert Mails, und auch nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine etwas posten oder senden soll, erledigt sie alles bis zu diesem Schritt und zeigt dir den Entwurf, zum Beispiel **„Würde auf X posten:“**. Nach einem echten Durchlauf erhältst du dafür eine Aufgabe, die du bestätigen kannst. Bei einem Probelauf wird der Entwurf nur angezeigt.

Der Name beschreibt, worum es geht und wo das Ergebnis erscheint. Mit **„Aus deiner Routine“** darunter öffnest du die Routine. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine nicht für dich posten kann, öffnet die Schaltfläche die Seite, auf der du es selbst tun kannst.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus etwas gesendet wird, zum Beispiel unter „Arbeit“ für das X-Konto deines Unternehmens. Du musst sie also nicht verschieben.

Ein Durchlauf kann deinen aktivierten [Skills](skills.md) folgen, passend zu seiner Aufgabe. Nur geeignete Skills werden vollständig gelesen. Die verwendeten Skills stehen im Ergebnis unter **„Verwendet:“**. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter „**Deine Routinen**“, unterhalb aller Vorschläge. Lange Ergebnisse werden zunächst als kurze Vorschau angezeigt. Mit „**Mehr anzeigen**“ oder durch Tippen darauf öffnest du das ganze Ergebnis.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt, damit die Routine sagen kann, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für gleichbleibende Leseaufgaben erstellen, etwa dafür, welche Mails oder GitHub-Änderungen sie prüfen soll. Bei den nächsten Durchläufen liest sie diese Inhalte zuerst mit einfachem Code aus. Die KI wählt nur noch aus, was wichtig ist, und formuliert das Ergebnis. So werden weniger Tokens benötigt. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine die Inhalte selbst aus und behebt das Problem. Das Rezept findest du im Menü ⋯ unter „**Erweitert: Skriptschritte**“.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Durchläufe nicht nachgeholt. Es läuft nur der neueste Durchlauf, und zwar einmal. Jeder Kalendertag wird höchstens einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander. Wenn das Kontingent deines KI-Tarifs knapp ist, warten sie, wie alle Hintergrundaufgaben. Mit „**Jetzt ausführen**“ startest du die Routine sofort. Sobald das Ergebnis bereit ist, erscheint es auf der Karte.

## Routine ändern oder beenden

Die Optionen findest du im Menü ⋯ der Routine. Mit „**Bearbeiten**“ änderst du den Namen und die Aufgabe. Der Zeitplan und bisherige Ergebnisse bleiben erhalten. Mit „**Zeitpunkt ändern**“ legst du einen neuen Rhythmus in eigenen Worten fest, zum Beispiel „jeden Werktag um 8“. Bei beiden Optionen gibt es „**Speichern**“ und „**Abbrechen**“. Am Computer kannst du auch mit Esc oder einem Klick außerhalb des Fensters abbrechen.

Unter „**Bearbeiten**“ kannst du mit „**Ausprobieren**“ die neuen Worte einmal ausführen und das Ergebnis anzeigen lassen. Bis du auf „**Speichern**“ tippst, bleibt die Routine unverändert.

Mit „**Pausieren**“ hältst du die Durchläufe an, bis du auf der Karte „**Fortsetzen**“ wählst. Pausierte Routinen stehen unter „**Pausiert**“, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden danach nicht ausgeführt. Mit „**Stoppen**“ beendest du eine Routine endgültig.

Insgesamt sind bis zu 20 Routinen möglich, auch wenn einige pausiert sind. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine „**Änderungen anfragen**“ verwendest oder in ihrem Chat schreibst und deine Anmerkung für jeden Durchlauf gelten soll, etwa „nie Emojis verwenden“, bietet dir die Aufgabe „**Auch die Routine ändern**“ an. Die Option steht auch im Chat der Routine unter der Antwort. Die Machine zeigt dir, was sich in den Worten der Routine ändert. Geändert wird sie erst, wenn du auf „**Ändern**“ tippst. Mit „**So lassen**“ bleibt sie unverändert. Wenn du nur den Entwurf anpassen möchtest, wird diese Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ „**Erweitert: Skriptschritte**“. „**Bearbeiten**“ wird erst angezeigt, wenn die Routine Skriptschritte enthält. Mit „**Daten holen**“ wird zuerst ein Befehl im zugehörigen Ordner ausgeführt, bei leerem Ordner in deinem Benutzerordner. Die Ausführung ist auf die angegebene Anzahl Sekunden begrenzt. Die Ausgabe des Befehls wird an den Durchlauf weitergegeben. Wenn keine weiteren Worte angegeben sind, ist die Ausgabe das Ergebnis.

Mit „**Prüfung**“ wird das Ergebnis nach dem Durchlauf als Eingabe verwendet. Wenn der Befehl mit einem Fehler beendet wird, zeigt der Durchlauf „**Hat nicht geklappt**“ und die Rückmeldung der Prüfung. Scheitert ein Befehl mit „**Daten holen**“, wird das genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Skriptschritte legst du selbst fest und sie sind nur auf deinem Dashboard verfügbar. Bei Probeläufen und mit „**Ausprobieren**“ wird auch „**Daten holen**“ ausgeführt. Darauf wirst du hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten deshalb nur Inhalte auslesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter „**Vorgeschlagen**“ als Routinen angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Korrekturen am Job bleiben erhalten. Inhalte, die der Job gesendet oder veröffentlicht hat, werden ausgelassen. Wenn der Job ein Skript ausgeführt oder die Ausgabe eines Skripts gelesen hat, wird es als „Daten holen“ übernommen. Mit „**Hinzufügen**“ wird der Job zu einer Routine. Mit „**Nein danke**“ wird nicht mehr nach diesem Job gefragt. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen unter Aufgaben als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über „**Bearbeiten**“ und „**Zeitpunkt ändern**“ im Menü ⋯ wie jede Routine anpassen. Mit „**Erneut ausführen**“ startest du ihn sofort mit den aktuellen Worten, um neuere Ergebnisse zu sehen, zum Beispiel nach einem ruhigen Wochenende. Die Routine liest nur, läuft einmal pro Tipp und ersetzt das alte Ergebnis durch das neue.

Es können höchstens drei Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Durchläufe fragt die Routine: „**Den alten OpenClaw-Job ausschalten?**“ Ausgeschaltet wird er erst, wenn du auf „**Ausschalten**“ tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit „**Behalten**“ laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Arbeitsabläufe, die du regelmäßig erledigst, und schlägt sie unter „**Vorgeschlagen**“ als Routine vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens dreimal hintereinander, etwa „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine Mail, die du regelmäßig sendest, zum Beispiel einen wöchentlichen Bericht an dein Team;
- Newsletter und Update-Mails, die jede Woche wiederkommen;
- einen aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, etwa eine monatliche Freigabe für dieselbe Person.

Jeder Vorschlag beschreibt, was die Machine erkannt hat, etwa „Viermal hintereinander angefragt“ oder „Sechs Mails in drei Wochen an Sam weitergeleitet“. Der Vorschlag wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Termin, eine Support- oder Dev-Zusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen wird nur, was für dich spezifisch und klar nützlich ist: eine Nachrichtenzusammenfassung nur aus deinen eigenen Newslettern, nie eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Machine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Du erhältst keine Benachrichtigung. Mit „**Nein danke**“ wird der Vorschlag nicht erneut angezeigt. Weitergeleitete und beantwortete Mails bleiben bei dem Konto, von dem aus du sie gesendet hast. Arbeit und Privates werden also nicht vermischt. Alles bleibt auf deiner Machine. Aufgaben, die du regelmäßig abschließt, werden stattdessen als wiederkehrende Aufgaben angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu erledigen. Eine Routine ist eine Aufgabe, die deine Machine selbst ausführt und dir das Ergebnis zeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals nicht mehr vorankommen“.
