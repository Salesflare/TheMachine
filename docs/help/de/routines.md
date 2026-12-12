---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities
translated: 87fe1cee596fb9c3
---
## Erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann erledigen soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Uhrzeit läuft sie um 8:00 Uhr. Die Uhrzeit richtet sich nach der Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig. **Ändern** probiert andere Formulierungen oder einen neuen Namen aus, und mit **Abbrechen** wird sie verworfen.

## Vorlagen

Unter **Vorlagen** am Ende der Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr (Spam aufräumen jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden einmal pro Woche, Abos und Testphasen einmal pro Monat). Auf ihrer Karte siehst du wie bei jeder Routine ihre Formulierung. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen deaktiviert ist (25 oder mehr pro Woche von mindestens 5 Absendern), steht über deinen Aufgaben, wie viele eingegangen sind und was die Routine damit machen würde. Dazu gibt es **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie mit **Hinzufügen** aktiviert. Bei **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du schon einmal hattest, wird ebenfalls nicht erneut angeboten.

Mit **Newsletter aufräumen** wird für jeden Bereich (Arbeit und Privat) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jeden Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden wird der Ein-Klick-Link des Newsletters verwendet. Wenn das Senden aktiviert ist, kann The Machine auch eine Abmelde-Mail von deiner Adresse aus senden. Andernfalls meldet The Machine dich auf der Seite des Newsletters in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, bleibt das dir überlassen. In der Zeile steht warum, und es gibt die Option **Abmeldeseite öffnen**.

Möchtest du keine Aufgaben aus einer bestimmten Mailingliste, ihre Mails aber behalten? Schreib in den Chat zu einer Mail aus der Liste: „Aus dieser Liste muss nichts zu einer Aufgabe werden“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst dadurch nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird pro Bereich eine Aufgabe mit Mails von unbekannten Absendern erstellt, die wie Spam aussehen. Für jede Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner und Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, damit Spam normalerweise schon angezeigt wird, bevor du selbst nachsiehst. Solange die Aufgabe offen ist, kommen neue Spam-Mails dazu.

Gmail, das wie auf einer gehosteten Machine nur lesend verbunden ist, kann Mails nicht in den Spam-Ordner verschieben. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in diesem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden der schreibenden Person zugeordnet, nicht der Gruppe.

Absender, für die du **Kein Spam** ausgewählt hast, werden in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach landet, erscheint sie auf der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt deine Auswahl.

Mit **Spam** wird nur diese eine Mail verschoben, nicht der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine außerdem, ähnliche Mails zu erkennen.

Es wird erst etwas geändert, wenn du es auf der Aufgabe bestätigst oder in [Chat](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die Mail zu lesen. Sie bleibt ungelesen, und es wird nichts geändert. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Internet nicht geladen. So kann der Absender nicht sehen, dass du die Mail geöffnet hast.

Zu Absendern, über die du bereits entschieden hast, wirst du nicht erneut gefragt. Wenn es an einem Tag keine Newsletter oder Spam-Mails gibt, wird keine Aufgabe erstellt. Diese Aufgaben senden keine Benachrichtigung.

Sobald du zu allen Absendern eine Entscheidung getroffen hast, ist die Aufgabe abgeschlossen und **Als erledigt markieren** wird angezeigt.

Mit **Tägliche Zusammenfassung** werden einmal täglich die interessantesten Newsletter-Beiträge in einer Aufgabe gesammelt. Bei jedem Beitrag steht in einem Satz, warum er für dich relevant ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, keine Mails von Personen, Quittungen oder Mails von Absendern, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Routine lernt aus dem, was du öffnest, markierst oder ungelesen archivierst, und aus deinen Angaben über **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Auf der Karte der Routine stehen die Themen, nach denen sie sucht, unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene Themen hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Es werden keine Benachrichtigungen gesendet.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage pro Tag, bis zu einem Tageslimit, damit die Kosten niedrig bleiben. Mit **Zeitpunkt ändern** kannst du die Uhrzeit ändern. Sobald du die Formulierung änderst, läuft sie wie jede Routine mit deinen Vorgaben.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Für jede Person wird ein kurzer Gruß in der Sprache der Person vorbereitet, und zwar dort, wo du üblicherweise mit ihr sprichst, zum Beispiel in ihrem WhatsApp-Chat oder in deinem E-Mail-Thread. Der Gruß wird erst gesendet, wenn du ihn selbst abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Geburtstagsereignisse und der Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie der Geburtstagskalender von Outlook), aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch kein Geburtstag gefunden wurde, steht im Ergebnis **Noch keine Geburtstagsinfos** mit einer Erklärung, wie du welche hinzufügen kannst.

Mit **Geburtstage aus Facebook importieren** kannst du, sobald Geburtstage aktiviert ist, eine Aufgabe erstellen lassen, die Facebooks Geburtstagsseite ausliest. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage deiner Freunde aus. Sie zeigt, wie viele Geburtstage gefunden wurden und welche Personen anhand von Vor- und Nachnamen mit Personen in deinem Graph übereinstimmen. Namen, die mehr als eine Person hat, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten übernommen, und zwar auf der Seite jeder Person: der Geburtstag und das Facebook-Profilbild, wenn die Person noch kein Foto hat. Ein Geburtstag oder Bild, das du dort einträgst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Das geht über **Erneut importieren** in der Aufgabe. Du musst im Browser bei Facebook angemeldet sein. Falls nicht, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nicht für dich an.

Freunde, die noch niemand in deinem Graph hat, werden gezählt und mit einigen Namen aufgelistet. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Jeder Kontakt erhält den Namen und Geburtstag und wird nie mit einem Work Fleet geteilt. Namen, die bereits jemand in deinem Graph hat oder die jemand hatte, den du dauerhaft gelöscht hast, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal pro Monat Quittungen, Rechnungen und Verlängerungsbenachrichtigungen aus deinen Mails und sammelt deine Abos in einer Aufgabe. Dort stehen die Kosten, der nächste Zahlungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behalten möchtest, wird nicht noch einmal nachgefragt, solange sich der Preis nicht ändert. Mit **Kündigen** erhältst du die Kündigungsseite des Anbieters oder einen Entwurf mit der Bitte um Kündigung. Er wird erst gesendet, wenn du ihn selbst abschickst. Zwischen den monatlichen Durchläufen prüft die Routine jeden Tag, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird, und erstellt in diesem Fall eine Aufgabe.

Wenn die Routine etwas auf der Website des Anbieters erledigen soll, zum Beispiel den Wechsel zu einem kostenlosen Tarif, bitte sie im Chat der Aufgabe darum. Damit gibst du dein Einverständnis. The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

Mit **In Kontakt bleiben** erinnert dich die Routine von Zeit zu Zeit daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste auswählen, mit welchen Personen die Routine arbeiten soll. Das sind Personen, mit denen du über Monate hinweg selbst Nachrichten in beide Richtungen austauschst. Entferne eine Person mit ×.

Eine Erinnerung gibt es nur, wenn du deutlich länger als sonst keinen Kontakt hattest und es etwas Konkretes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, zum Beispiel einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Datum noch einmal die neuesten Nachrichten. Dafür wird eine Aufgabe mit dem Grund und einer kurzen Nachricht erstellt, die in der Sprache der Person dort vorbereitet wird, wo du normalerweise mit ihr sprichst. Die Nachricht wird erst gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und höchstens eine pro Person und Monat. Personen, mit denen du kürzlich gesprochen hast, werden nicht berücksichtigt. Mit **Nicht nötig** wird die nächste Erinnerung an diese Person weiter hinausgeschoben. Bei jeder weiteren Auswahl wird die Wartezeit länger.

Die Routine sendet keine Benachrichtigungen und bleibt privat: Sie wird nie mit einem Work Fleet geteilt, beruht nie auf Arbeitsinhalten (Nachrichten in deinen Work-Konten oder Versprechen und Fakten über die Arbeit) und entwirft Nachrichten, wenn möglich, in einer Unterhaltung außerhalb der Arbeit.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Gebrauchtwarenplattform wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, ergänze Filter in eigenen Worten, zum Beispiel „unter 300, innerhalb von 30 km, kein ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht kennt. Preis, Entfernung und Begriffe, die du ausgeschlossen hast, werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung und den Verkäufer anhand von Bewertungen, Rezensionen und Kontodauer. Gute Angebote kommen in eine gemeinsame Aufgabe. Zu jedem Angebot gibt es ein Foto, den Titel, den Preis und eine kurze Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl wird aktualisiert und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Wenn du die Aufgabe als erledigt markierst, wird für den nächsten Fund ein neuer Eintrag erstellt. Ein Durchlauf ohne passende Angebote ändert nichts.

Die Routine arbeitet sparsam und rücksichtsvoll: Sie liest die Suche einmal pro Durchlauf und öffnet höchstens 6 Angebote pro Durchlauf, mit einer Pause dazwischen. Über alle deine Suchen hinweg prüft sie höchstens 40 Angebote pro Tag. Jede Prüfung ist eine kurze Frage an deine KI mit einem Foto. Beim ersten Durchlauf prüft sie die neuesten Angebote und markiert den Rest als bereits gesehen. Bei späteren Durchläufen werden nur neue Angebote berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, steht es in einer Aufgabe. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich selbst an oder löse dort die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nicht an und löst keine Prüfungen für dich. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder andere Filter eingeben. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus festlegen, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Onlineshops in deinen Mails und erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein weiterer Kauf wahrscheinlich bald ansteht, wird eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** wird [der Checkout des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine den passenden Artikel bestätigen kann. Andernfalls öffnet sie die Produktseite im Shop. Sieh dir die Bestellung an und bezahle auf der Website des Shops. The Machine kauft nichts für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Bei einem Einzelkauf oder einer ungewöhnlich langen Pause wird daher keine Aufgabe erstellt. Derzeit liest sie Bestellungen aus Shops, die Shopify verwenden. Deine KI liest pro Durchlauf in einer kurzen Frage nur neue Bestellmails dieser Shops. Diese Aufgaben senden keine Benachrichtigungen. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Unterhaltungen nebeneinander und sucht nach Zusammenhängen, die erst sichtbar werden, wenn man verschiedene Threads zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler, während ein anderer Thread die Lösung enthält, oder ein Familientermin fällt mit einer Buchung zusammen.

Es werden höchstens vier Aufgaben pro Woche erstellt. Jede enthält die verbundenen Nachrichten sowie einen passenden Entwurf oder Plan. Arbeit und private Inhalte werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn eine Aufgabe das Thema schon abdeckt, wird keine Aufgabe erstellt. Threads, die bereits einmal verbunden wurden, werden nicht erneut zusammengeführt. Wenn es in einer Woche nichts Eindeutiges gibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. So benötigt die Routine pro Woche nur ein paar kurze Fragen an deine KI. Mit **Jetzt ausführen** startet sie sofort. **Ausprobieren** in **Bearbeiten** zeigt, was die Routine erstellen würde, ohne Aufgaben anzulegen.

Solange eine Routinen-Vorlage ihre ursprüngliche Formulierung verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. (Spam aufräumen listet zuerst neue Mails unbekannter Absender mit Code auf und fragt deine KI nur dann einmal kurz, wenn es welche gibt. In Kontakt bleiben fragt nur nach den ein oder zwei ausgewählten Personen.) Ein neuer Name ändert daran nichts. Sobald du die Formulierung änderst, läuft die Routine wie jede andere mit deinen Vorgaben.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl pro Mail. Eine bearbeitete Geburtstagsroutine zeigt ihr Ergebnis und höchstens einen Entwurf, aber keine Aufgabe pro Person. Mit **Zurück zur Vorlage** in **Bearbeiten** wird die ursprüngliche Formulierung wiederhergestellt.

## Was eine Routine macht

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Termine und den Graph, und stellt das Ergebnis auf der Routinen-Seite bereit. Jedes Ergebnis hat den Status **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, niemals als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder über eine Suche gefunden haben, also einfache Webadressen und bekannte Websites. Sie öffnen niemals eine Adresse, die so erstellt wurde, dass sie gelesene Inhalte weitergibt. Nur eine Vorlage kann Mails ändern, und auch das nur, wenn du es auf der dazugehörigen Aufgabe bestätigst.

Wenn eine Routine einen Beitrag oder eine Nachricht erstellen soll, erledigt sie alles bis zu diesem Schritt und zeigt dir den Entwurf, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf wird daraus eine Aufgabe, die du bestätigen kannst. Bei einem Testlauf wird sie nur angezeigt.

Der Name beschreibt das Thema und den Ort, an dem das Ergebnis erscheint. Über **Von deiner Routine** darunter kannst du die Routine öffnen. Der Button benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet der Button dort die entsprechende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, über das etwas verschickt wird. Zum Beispiel erscheint eine Aufgabe für das X-Konto deines Unternehmens unter Arbeit. Sie muss deshalb nicht verschoben werden.

Ein Durchlauf kann deinen aktivierten [Skills](skills.md) folgen. Welche Skills ausgewählt werden, hängt von der Aufgabe der Routine ab. Nur passende Skills werden vollständig gelesen. Im Ergebnis werden sie unter **Verwendet:** aufgeführt. Ein Skill sorgt nie dafür, dass eine Routine etwas sendet oder ändert.

Deine Routinen stehen unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zunächst als kurze Vorschau angezeigt. Mit **Mehr anzeigen** oder durch Tippen darauf öffnest du das vollständige Ergebnis.

Jeder Durchlauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für gleichbleibende Lesevorgänge erstellen, zum Beispiel dafür, welche Mails oder Änderungen in GitHub geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis. So werden weniger Tokens benötigt. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest der Durchlauf die Inhalte selbst und korrigiert das Rezept. Es wird unter **Erweitert: Skriptschritte** im Menü ⋯ angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste wird einmal ausgeführt. Jeder Tag wird höchstens einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn das Nutzungslimit deines KI-Tarifs fast erreicht ist, wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** startest du eine Routine sofort. Das Ergebnis erscheint auf der Karte, sobald es bereit ist.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe ändern. Wann sie läuft und ihre bisherigen Ergebnisse bleiben dabei erhalten. Mit **Zeitpunkt ändern** kannst du in eigenen Worten einen neuen Rhythmus festlegen, zum Beispiel „jeden Werktag um 8 Uhr“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb des Fensters abbrechen.

Unter **Bearbeiten** kannst du mit **Ausprobieren** die neue Formulierung einmal ausführen und dir das Ergebnis dort ansehen. Die Routine bleibt unverändert, bis du auf **Speichern** tippst.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Was während der Pause verpasst wird, wird später nicht nachgeholt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen angelegt werden, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** auswählst oder im Chat der Routine schreibst und deine Anmerkung für jeden Durchlauf gelten soll, zum Beispiel „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint auf der Aufgabe und im Chat unter der Antwort. Es wird angezeigt, was sich an der Formulierung der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles unverändert. Bei einer Korrektur, die nur diesen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in eigenen Worten, was eine Routine tun soll. Deine Machine findet den Rest heraus.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine bereits Skriptschritte enthält. **Daten holen** führt zuerst einen Befehl aus, im angegebenen Ordner (oder im Home-Ordner, wenn kein Ordner angegeben ist) und höchstens für die angegebene Anzahl Sekunden. Die Ausgabe des Befehls wird an den Durchlauf weitergegeben. Ohne weitere Anweisungen wird die Ausgabe zum Ergebnis.

Mit **Prüfung** wird die Ausgabe nach dem Durchlauf als Eingabe weitergegeben. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** und die Fehlermeldung der Prüfung. Ein fehlgeschlagener Befehl zum Datenholen wird auf dieselbe Weise angezeigt.

Ein Befehl muss aus einer einzigen Zeile bestehen und wird ohne Shell ausgeführt. Es sind keine Pipes oder Variablen möglich. Skriptschritte legst nur du selbst im Dashboard fest. Bei einem Testlauf und bei **Ausprobieren** wird auch der Befehl zum Datenholen ausgeführt und das angezeigt. Dabei wird trotzdem nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten daher nur Daten lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Deine Änderungen am Job werden übernommen, gesendete oder veröffentlichte Inhalte dagegen ausgelassen. Wenn ein Job ein Skript ausgeführt oder die Ergebnisse eines Skript-Jobs gelesen hat, wird das als **Daten holen** übernommen. Mit **Hinzufügen** wird daraus eine Routine. Bei **Nein danke** wird nicht noch einmal nach diesem Job gefragt. Jobs, die dich an eine Aufgabe erinnern sollten, werden stattdessen unter Aufgaben als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag übernimmst, kannst du ihn wie jede andere Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen. Mit **Erneut ausführen** wird er jetzt mit der aktuellen Formulierung ausgeführt, damit du neuere Ergebnisse sehen kannst, zum Beispiel nach einem ruhigen Wochenende. Die Routine liest nur, läuft einmal pro Tippen und ersetzt das alte Ergebnis durch das neue.

Es können höchstens drei Vorschläge gleichzeitig offen sein. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Der Job wird erst ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinem Verhalten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie achtet auf:

- dieselbe Anfrage, die du mindestens dreimal hintereinander stellst, zum Beispiel „die offenen Support-Tickets zusammenfassen“ jeden Montag;
- eine Mail, die du regelmäßig verschickst, zum Beispiel einen wöchentlichen Bericht an dein Team;
- Newsletter und Update-Mails, die jede Woche eingehen;
- einen aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Die Routine wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Routinen, die auf dich zugeschnitten und eindeutig nützlich sind. Eine Nachrichtenzusammenfassung würde zum Beispiel nur deine eigenen Newsletter berücksichtigen, keine allgemeinen Nachrichten. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal täglich und bringt höchstens einen neuen Vorschlag pro Woche, ohne eine Benachrichtigung zu senden. Mit **Nein danke** wird ein Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem sie gesendet wurden. Arbeit und private Inhalte werden nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu erledigen. Eine Routine erledigt eine Aufgabe selbstständig auf deiner Machine und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „Miete am Ersten zahlen“ und eine Routine für „jeden Freitag melden, welche Deals eingeschlafen sind“.
