---
title: Routinen
area: cards
summary: Arbeiten, die deine Machine regelmäßig selbst erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify
translated: cd4980d1ae0b0c1e
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Es gilt die Uhr deiner Machine. Nach dem ersten Lauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine speicherst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie dann regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Vorlagen

Unter **Vorlagen** am Ende von Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden und Abos und Testphasen einmal im Monat. Auf der Karte stehen ihre Formulierungen wie bei jeder Routine. Mit **Bearbeiten** kannst du die Formulierungen oder den Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen ausgeschaltet ist, erscheint über deinen Aufgaben ein Hinweis mit der Anzahl und dem, was die Routine tun würde. Das passiert bei mindestens 25 Newslettern von mindestens 5 Absendern innerhalb einer Woche. Dort findest du **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails von Hand in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie hier über **Hinzufügen** aktiviert. Mit **Nein danke** wird sie nicht noch einmal angeboten. Das gilt auch für Vorlagen, die du schon einmal hattest.

**Newsletter aufräumen** erstellt eine Aufgabe pro Bereich, Arbeit und privat, mit den Newslettern des vergangenen Tages. Für jeden gibt es die Optionen **Behalten** und **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Liste verwendet oder eine Abmelde-Mail von deiner Adresse gesendet, wenn das Senden aktiviert ist. Andernfalls meldet The Machine dich auf der Seite der Liste in ihrem eigenen Browser ab. Falls du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, erfährst du den Grund in der Zeile. Dort findest du auch **Abmeldeseite öffnen**.

Du möchtest von einer Liste keine Aufgaben erhalten, aber ihre Mails behalten? Schreib im Chat zu einer ihrer Mails: „Von dieser Liste muss nichts zu einer Aufgabe werden“.

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgelistet. Du wirst niemals von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt eine Aufgabe pro Bereich mit Mails von unbekannten Absendern, die nach Spam aussehen. Für jede gibt es die Optionen **Spam** und **Kein Spam**. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde. Spam ist also meistens schon da, bevor du selbst nachsiehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie noch offen ist.

Wenn Gmail nur lesend verbunden ist, wie bei einer gehosteten Machine, kann die Mail nicht in den Spam-Ordner verschoben werden. Stattdessen enthält **Spam** einen Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender dann als Spam. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt heißt, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in diesem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, zählen unter dem Namen der schreibenden Person, niemals unter dem Namen der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht noch einmal abgefragt. Wenn eine Mail von einem Absender, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach landet, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen reicht zur Bestätigung.

**Spam** verschiebt nur diese Mail, niemals den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Auch Mails, die du selbst in den Spam verschoben hast, helfen der Routine, ähnliche Mails zu erkennen.

Es wird erst etwas geändert, wenn du es in der Aufgabe bestätigst oder im [Chat](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die Mail zu lesen. Sie bleibt ungelesen und es wird nichts geändert. Bei Spam aufräumen werden Bilder aus dem Web nicht geladen. So erfährt der Absender nicht, dass du die Mail geöffnet hast. Absender, zu denen du eine Entscheidung getroffen hast, werden nicht noch einmal abgefragt. An einem Tag ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du für alle Absender eine Entscheidung getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist. Außerdem wird **Als erledigt markieren** angezeigt.

**Tägliche Zusammenfassung** wählt einmal täglich die wenigen Newsletter-Beiträge aus, die deine Zeit wert sind, und fasst sie in einer Aufgabe zusammen. Zu jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder nutze **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, niemals Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand dessen, was du öffnest, markierst oder ungelesen archivierst, und anhand von **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Die Themen, nach denen sie sucht, stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene Themen hinzufügen. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu täglich eine kurze Frage. So bleiben die Kosten niedrig. Mit **Zeitpunkt ändern** kannst du die Uhrzeit festlegen. Sobald du die Formulierungen änderst, läuft sie wie jede andere Routine mit deinen Formulierungen.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Zu jedem Geburtstag gibt es einen kurzen Glückwunsch als Entwurf, und zwar dort, wo du normalerweise mit der Person sprichst, etwa in ihrem WhatsApp-Chat oder in deinem Mailverlauf. Der Glückwunsch wird erst verschickt, wenn du ihn sendest. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: Geburtstagsereignisse und der Geburtstagskalender von Google werden jeden Morgen ausgelesen, auch wenn sie nicht synchronisiert sind. Dazu kommen der Geburtstagskalender von Outlook, deine Google-Kontakte auf einer selbst gehosteten Machine und ein Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgends ein Geburtstag gespeichert ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, wird in einer Aufgabe angeboten, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jedes Freundes aus. Sie zeigt, wie viele Geburtstage gefunden wurden und welche Personen anhand ihres Vor- und Nachnamens mit Personen in deinem Graph übereinstimmen. Namen, die mehr als eine Person haben, werden übersprungen und aufgelistet.

Erst mit **Speichern** werden die Geburtstage auf den jeweiligen Personenseiten gespeichert. Auch das Facebook-Profilbild wird übernommen, wenn die Person noch kein Foto hat. Ein Geburtstag oder Foto, das du dort festgelegt hast, bleibt erhalten. Vorhandene Fotos werden nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Das geht über **Erneut importieren** in der Aufgabe. Du musst im Browser bei Facebook angemeldet sein. Falls du es nicht bist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich niemals selbst an.

Freunde, die niemand in deinem Graph kennt, werden gezählt und einige Namen werden angezeigt. Mit **Alle als persönliche Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern. Für jeden werden Name und Geburtstag übernommen. Sie werden niemals mit einer Work Fleet geteilt. Personen mit einem Namen, den bereits jemand in deinem Graph hat, oder mit einem Namen, den eine dauerhaft gelöschte Person hatte, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsmitteilungen und fasst deine Abos in einer Aufgabe zusammen: mit dem Preis, dem nächsten Abbuchungstermin und einem Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen die Routine sicher ist. Wenn sie keine findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht noch einmal gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite des Anbieters oder einen Entwurf mit der Bitte um Kündigung. Er wird erst gesendet, wenn du ihn selbst sendest. Zwischen den monatlichen Durchläufen prüft die Routine jeden Tag, ob eine Testphase oder Verlängerung innerhalb der nächsten 7 Tage abgerechnet wird. In diesem Fall erstellt sie eine Aufgabe.

Damit die Kündigung auf der Website des Anbieters erledigt wird, etwa um zu einem kostenlosen Abo zu wechseln, bitte im Chat der Aufgabe darum. Deine Bitte gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung. Siehe [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich gelegentlich daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste auswählen, mit welchen Personen die Routine arbeiten soll. Sie berücksichtigt Personen, mit denen du selbst über mehrere Monate hinweg regelmäßig hin und her schreibst. Mit × kannst du jemanden entfernen.

Eine Erinnerung kommt nur, wenn du viel länger als sonst nicht mit der Person gesprochen hast und es etwas Konkretes gibt, das du sagen kannst: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Neuigkeiten mit einem Datum in der Zukunft, etwa ein Umzug nächsten Monat, werden kurz nach diesem Tag mit den neuesten Nachrichten erneut geprüft. Es wird eine Aufgabe mit dem Grund und einem kurzen Entwurf in der Sprache der Person erstellt, und zwar dort, wo du normalerweise mit ihr sprichst. Die Nachricht wird erst gesendet, wenn du sie sendest. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. An Personen, mit denen du kürzlich gesprochen hast, wird keine Erinnerung gesendet. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine bei dieser Person länger bis zur nächsten. Jedes Mal wird der Abstand länger.

Die Routine löst nie eine Benachrichtigung aus und bleibt privat. Sie wird niemals mit einer Work Fleet geteilt, basiert nie auf Arbeit, also auf Inhalten aus deinen Work-Konten oder auf Versprechen und Fakten über die Arbeit, und erstellt den Entwurf in einer Unterhaltung außerhalb der Arbeit, sofern es eine gibt.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Gebrauchtwaren-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du in eigenen Worten weitere Filter hinzufügen, zum Beispiel „unter 300, im Umkreis von 30 km, keine ‚Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Anzeigen, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jede neue Anzeige, die diese Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand und anhand von Bewertungen, Bewertungspunktzahl und Alter des Kontos den Verkäufer. Die guten Angebote kommen in eine Aufgabe. Für jedes Angebot werden Foto, Titel, Preis und ein kurzes Urteil angezeigt. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl steigt und du wirst erneut benachrichtigt, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück eine neue Aufgabe startet. Ein Durchlauf ohne passende Angebote ändert nichts.

Die Routine arbeitet sparsam und respektvoll: Pro Durchlauf wird die Suche einmal gelesen und höchstens 6 Anzeigen werden geöffnet, mit einer Pause zwischen den Anzeigen. Über alle deine Suchen hinweg werden höchstens 40 Anzeigen am Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI mit einem Foto. Beim ersten Durchlauf werden die neuesten Anzeigen geprüft und die übrigen als bereits gesehen erfasst. Spätere Durchläufe zeigen deshalb nur neue Anzeigen.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, informiert dich eine Aufgabe darüber. Über **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie an und löst keine Prüfungen für dich. Sie kontaktiert niemals Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder andere Filter festlegen. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus wählen, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich ist, dass der nächste Kauf bald ansteht, erstellt die Routine eine Aufgabe mit dem Produkt, dem Shop, dem letzten Preis und dem Datum des letzten Kaufs. Mit **Im Store öffnen** gelangst du zur Produktseite und kannst selbst einkaufen. Es wird nichts für dich gekauft.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in regelmäßigen Abständen. Ein einmaliger Kauf oder ein ungewöhnlicher Abstand führt deshalb nicht zu einer Aufgabe. Zurzeit liest sie Shops, die Shopify verwenden. Deine KI liest pro Durchlauf nur neue Bestellmails dieser Shops und stellt dazu eine kurze Frage. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Solange eine Routine aus einer Vorlage die Formulierungen der Vorlage beibehält, läuft sie mit eigenem Code und ohne deinen KI-Tarif. Spam aufräumen listet zum Beispiel zuerst mit Code neue Mails von unbekannten Absendern auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. In Kontakt bleiben fragt nur nach einer oder zwei ausgewählten Personen. Wenn du die Formulierungen änderst, läuft die Routine wie jede andere mit deinen Formulierungen.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Routine für Geburtstage zeigt ihr Ergebnis und höchstens einen Entwurf statt einer Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** kannst du die ursprünglichen Formulierungen wiederherstellen.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, etwa deine Nachrichten, Termine und den Graph, und zeigt das Ergebnis auf der Seite Routinen an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** mit Begründung oder **Hat nicht geklappt** mit Begründung. Ein Durchlauf ohne Ergebnis gilt als fehlgeschlagen, niemals als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden oder beantworten nichts, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder über eine Suche gefunden haben, also einfache Webadressen und bekannte Websites. Sie öffnen niemals eine Adresse, die eigens dafür erstellt wurde, die gelesenen Inhalte weiterzugeben. Nur eine Vorlage kann Mails ändern, und auch dann nur, wenn du die Änderung in der Aufgabe bestätigst.

Wenn eine Routine als letzten Schritt einen Beitrag oder eine Nachricht erstellen soll, erledigt sie alles bis zu diesem Schritt und zeigt dir den Entwurf, zum Beispiel **Würde auf X posten:**. Nach einem echten Durchlauf erhältst du ihn als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name gibt an, worum es geht und wo das Ergebnis erscheint. Mit **Aus deiner Routine** darunter kannst du die Routine öffnen. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine das nicht für dich übernehmen kann, öffnet die Schaltfläche dort die Seite, auf der du es selbst tun kannst.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus etwas gesendet wird, zum Beispiel unter Arbeit für das X-Konto deines Unternehmens. Sie muss deshalb nie verschoben werden.

Ein Durchlauf kann deinen [Skills](skills.md) folgen, wenn sie aktiviert sind. Welche Skills verwendet werden, hängt von der Aufgabe der Routine ab. Nur passende Skills werden vollständig gelesen. Die verwendeten Skills stehen im Ergebnis unter **Verwendet:**. Ein Skill lässt eine Routine niemals etwas senden oder ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen auf das Ergebnis kannst du es öffnen.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt. So kann die Routine angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für immer gleiche Lesevorgänge schreiben, zum Beispiel dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch das Wichtige aus und formuliert es. Das spart Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbst und behebt den Fehler. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Es läuft nur der neueste Durchlauf, und zwar einmal. Jeder Durchlauf findet pro Datum nur einmal statt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn das Kontingent deines KI-Tarifs knapp ist, wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** startest du eine Routine sofort. Das Ergebnis erscheint auf der Karte, sobald es bereit ist.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe der Routine ändern. Wann sie läuft und ihre bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du in eigenen Worten einen neuen Rhythmus festlegen, zum Beispiel „jeden Werktag um 8“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb abbrechen.

Mit **Ausprobieren** unter **Bearbeiten** wird die neue Formulierung einmal ausgeführt und das Ergebnis dort angezeigt. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte der Routine **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Durchläufe, die während der Pause verpasst wurden, werden später nicht ausgeführt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen angelegt werden, einschließlich pausierter Routinen. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** verwendest oder in ihrem Chat schreibst und deine Anmerkung für jeden Durchlauf gelten soll, zum Beispiel „nie Emojis verwenden“, wird dir in der Aufgabe und im Chat unter der Antwort **Auch die Routine ändern** angeboten. Du siehst, was sich an den Formulierungen der Routine ändert. Geändert wird sie erst, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles unverändert. Wenn du nur den jeweiligen Entwurf korrigieren möchtest, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Fortgeschrittene können auf ihrer Machine auch eigene Befehle ausführen lassen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn eine Routine bereits Skriptschritte hat. Mit **Daten holen** wird zuerst ein Befehl im zugehörigen Ordner ausgeführt, bei einem leeren Feld im Home-Verzeichnis. Die Ausführung ist auf die angegebene Anzahl Sekunden begrenzt. Die Ausgabe wird an den Durchlauf weitergegeben. Wenn keine Formulierungen angegeben sind, ist die Ausgabe das Ergebnis.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe übergeben. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung. Ein fehlgeschlagener Befehl unter Daten holen wird genauso angezeigt.

Ein Befehl muss in eine Zeile passen und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Die Skriptschritte legst du selbst und nur über dein Dashboard fest. Bei einem Testlauf und bei **Ausprobieren** wird auch der Befehl unter Daten holen ausgeführt. Darauf wirst du hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet niemals etwas. Ein Skriptschritt sollte deshalb nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Korrekturen am Job werden übernommen. Was der Job gesendet oder veröffentlicht hat, wird ausgelassen. Wenn ein Job ein Skript ausgeführt oder die Ausgabe eines Skript-Jobs gelesen hat, wird es als Daten holen übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird der Job nicht noch einmal angeboten. Wenn ein Job dich daran erinnert hat, etwas zu tun, wird er stattdessen unter Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine anpassen. Mit **Erneut ausführen** wird er jetzt mit den aktuellen Formulierungen ausgeführt, damit du neuere Ergebnisse sehen kannst, etwa nach einem ruhigen Wochenende. Die Routine liest nur, läuft einmal pro Tippen und ersetzt das alte Ergebnis durch das neue.

Es können höchstens drei Vorschläge gleichzeitig ausstehen. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Ausgeschaltet wird er erst, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus dem, was du tust

Deine Machine erkennt auch Arbeit, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch wenn du OpenClaw nicht verwendest. Sie sucht nach:

- derselben Bitte mindestens drei Mal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer Mail, die du regelmäßig sendest, zum Beispiel einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche wiederkommen;
- einem aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, zum Beispiel einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Jeder Vorschlag wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk etwa an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Dev-Zusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen wird nur, was speziell für dich relevant und klar nützlich ist. Eine Nachrichtenzusammenfassung basiert zum Beispiel nur auf deinen eigenen Newslettern, niemals auf allgemeinen Nachrichten. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und macht höchstens einen neuen Vorschlag pro Woche. Sie löst keine Benachrichtigung aus. Mit **Nein danke** wird dieser Vorschlag nicht noch einmal angezeigt. Weiterleitungen und Antworten bleiben beim Konto, von dem aus sie gesendet wurden. Arbeit und Privates werden nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine erledigt Arbeit selbst und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag sagen, welche Deals nicht mehr vorankommen“.
