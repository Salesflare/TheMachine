---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 6a600b66594e1c12
---
## Eine Routine erstellen

Öffne in der Seitenleiste „**Routinen**“ und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die E-Mails auflisten, auf die ich noch antworten muss“. Klicke dann auf „**Hinzufügen**“.

Ohne Zeitangabe wird sie um 8:00 Uhr ausgeführt. Die Uhrzeit richtet sich nach der Uhr deiner Machine. Beim ersten Durchlauf erhält sie einen kurzen Namen.

Mit „**Hinzufügen**“ wird zuerst ein Testlauf gestartet. So siehst du das Ergebnis, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Mit „**Hinzufügen**“ läuft sie dann regelmäßig. Mit „**Ändern**“ kannst du andere Formulierungen oder einen neuen Namen ausprobieren. Mit „**Abbrechen**“ verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und schreibe, was zu tun ist: „immer wenn ein Kunde einen Fehler meldet, auf GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in meine Tabelle eintragen“.

Der Testlauf heißt „**Anhand des Verlaufs testen**“: Er listet die Nachrichten der letzten 14 Tage auf, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft sie die letzten paar Hundert Nachrichten und sagt, wie weit sie zurückreicht. Beginnen deine Nachrichten erst später, zum Beispiel weil du gerade erst ein Postfach verbunden hast, sagt sie dir, ab wann Nachrichten vorliegen. Mit „**Anhand des Verlaufs testen**“ auf der Karte kannst du den Test wiederholen. Auf der Karte stehen statt eines Rhythmus „**Wann**“ und die Beschreibung der Routine.

Mit „**Teste es mit dem neuesten Eintrag**“ wird sie dann tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis, was sie gelesen und was sie ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit „**Probier es beim nächsten aus**“ wird eine weitere Nachricht verwendet.

Wenn du eine Skill auf diese Weise ausführen möchtest, wähle unter Lernen > Skills die Option „**Ausführen, wenn …**“. Auf der Karte steht der Name der Skill.

Die Routine berücksichtigt E-Mails und Chats, es sei denn, du nennst einen Dienst („auf Slack“, „per E-Mail“) oder Besprechungen („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle von acme.com“), wenn sie nur diese überwachen soll. Nenne ein Unternehmen, Work oder Personal, um sie auf diesen Bereich zu beschränken.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie wird nie für importierten Verlauf ausgeführt, für Inhalte, die beim erstmaligen Verbinden eines Kontos importiert werden, für deine eigenen Nachrichten oder für Inhalte, die The Machine erstellt hat, etwa den Entwurf einer Routine.

Jeder Durchlauf bleibt in dem Bereich der Nachrichten, die ihn gestartet haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst kommen einfache Prüfungen: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Bewertung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Es prüft sie in Stapeln und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einer Unterhaltung starten einen Durchlauf. Eine Unterhaltung, die bereits einen Durchlauf gestartet hat, kann 12 Stunden lang keinen weiteren starten. Eine Slack-Direktnachricht gilt als eine Unterhaltung, bei einem Channel zählen die Threads. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung gilt als neue Nachricht, und das kleine Modell liest diese Antwort. Wenn ein Durchlauf noch wartet, werden die neuen Nachrichten mit einbezogen.

Auf der Karte steht, wie viele Durchläufe die Routine pro Tag starten kann: bis zu 50, außer du wählst eine andere Zahl. Unter „**Zeitpunkt ändern**“ findest du „Durchläufe pro Tag“ mit den Optionen 20, 50, 100 oder „Unbegrenzt“. Wenn das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und es wird angezeigt, wie viele Nachrichten ausgelassen wurden. Mit einem höheren Limit wird sie sofort wieder gestartet.

Auch bei „Unbegrenzt“ gelten weiterhin das Tageslimit für Nachrichten, die das kleine Modell prüft, dein Nutzungslimit und das tägliche Nutzungslimit der jeweiligen Routine. Ist das Limit einer Routine erreicht, wird sie bis morgen pausiert.

Mit „**Zeitpunkt ändern**“ wechselst du zwischen einem Rhythmus und einer Formulierung mit „immer wenn …“. Mit „**Pausieren**“ wird die Routine angehalten. Nach „**Fortsetzen**“ beginnt sie mit den Nachrichten, die danach eingehen.

## Vorlagen

Unter „**Vorlagen**“ am unteren Rand von Routinen kannst du mit „**Hinzufügen**“ eine fertige Routine aktivieren. Sie wird einmal sofort und anschließend jeden Morgen um 7:30 Uhr ausgeführt. „Spam aufräumen“ läuft jede Stunde, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“, „Was hat sich geändert?“ und „Entdeckungen“ einmal pro Woche und „Abos und Testphasen“ einmal pro Monat. Auf der Karte steht wie bei jeder Routine ihre Beschreibung. Mit „**Bearbeiten**“ kannst du die Formulierung oder den Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist, erscheint über deinen Aufgaben eine Zeile mit der Anzahl und der Beschreibung der Aktion. Das passiert ab 25 Newslettern pro Woche von mindestens 5 Absendern. Dort findest du „**Einschalten**“ und „**Nein danke**“.

„Spam aufräumen“ wird genauso angeboten, wenn du innerhalb einer Woche mindestens 5 E-Mails manuell als Spam markiert hast. Mit „**Einschalten**“ wird die Routine wie hier mit „**Hinzufügen**“ hinzugefügt. Mit „**Nein danke**“ wird sie nicht noch einmal angeboten. Das gilt auch für eine Vorlage, die du zuvor schon einmal hattest.

„**Newsletter aufräumen**“ erstellt pro Bereich, also für Arbeit und Persönliches, eine Aufgabe mit den Newslettern des vergangenen Tages. Für jeden gibt es die Optionen „**Behalten**“ und „**Abmelden**“. Zum Abmelden wird der Ein-Klick-Link des Newsletters verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-E-Mail von deiner Adresse. Andernfalls meldet The Machine dich über die Website des Newsletters in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, bist du selbst gefragt. In der Zeile steht der Grund sowie „**Abmeldeseite öffnen**“.

Möchtest du keine Aufgaben aus einer Liste, aber ihre E-Mails behalten? Schreib in den Chat zu einer dieser E-Mails: „Aus dieser Liste muss nichts zur Aufgabe werden“.

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. E-Mails, die über eine Gruppenadresse wie Google Groups eingegangen sind, werden unter dem Namen der Person aufgeführt, die sie geschrieben hat. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile „**Selbst abmelden**“.

„**Spam aufräumen**“ erstellt pro Bereich eine Aufgabe mit E-Mails unbekannter Absender, die wie Spam aussehen. Für jede gibt es die Optionen „**Spam**“ und „**Kein Spam**“. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, daher ist Spam normalerweise schon da, bevor du nachsiehst. Solange die Aufgabe offen ist, kommen neue Spam-E-Mails dazu.

Wenn Gmail nur mit Leseberechtigung verbunden ist, wie auf einer gehosteten Machine, können E-Mails nicht in den Spam-Ordner verschoben werden. Dort führt „**Spam**“ zu einem Link, über den du die E-Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein E-Mail-Konto verbunden, wird in der Vorlage statt „**Hinzufügen**“ die Option „**Mail verbinden**“ angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ gilt nur dann als Unterhaltung, wenn du in diesem Thread geschrieben hast. E-Mails, die über eine Gruppenadresse wie Google Groups eingehen, werden der Person zugeordnet, die sie geschrieben hat, nicht der Gruppe.

Für einen Absender, den du als „**Kein Spam**“ markiert hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine E-Mail eines Absenders, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, erneut dort eingeht, kommt sie in die nächste Aufgabe. Sie ist als „**Schon einmal als Spam markiert**“ gekennzeichnet und „**Spam**“ ist bereits ausgewählt. Einmal tippen genügt zur Bestätigung.

Mit „**Spam**“ wird nur diese E-Mail verschoben, nie der Rest der Unterhaltung. E-Mails, die über eine Gruppe oder Mailingliste kommen, werden jedes Mal neu geprüft. E-Mails, die du selbst in den Spam-Ordner verschoben hast, helfen der Routine außerdem, ähnliche E-Mails zu erkennen.

Es wird nichts geändert, bevor du es in der Aufgabe bestätigst oder im [Chat](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die E-Mail zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während die Bilder geladen werden. Beim Aufräumen von Spam werden Bilder aus dem Internet nicht geladen. Der Absender erfährt also nicht, dass du die E-Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht noch einmal abgefragt. Wenn an einem Tag keine Newsletter oder Spam-E-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du für alle Absender entschieden hast, ist die Aufgabe abgeschlossen und enthält „**Als erledigt markieren**“.

„**Tägliche Zusammenfassung**“ wählt einmal täglich in einer Aufgabe die wenigen Newsletter-Beiträge aus, die deine Zeit wert sind. Jeder Beitrag enthält eine kurze Erklärung, warum er für dich wichtig ist. Tippe darauf, um die E-Mail zu lesen, oder wähle „**In deiner Mail öffnen**“. Die Routine berücksichtigt nur Newsletter, nie E-Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene E-Mails werden ebenfalls ausgelassen. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Routine lernt anhand der E-Mails, die du öffnest, markierst oder ungelesen archivierst, und anhand der Optionen „**Mehr davon**“ und „**Weniger davon**“ bei jeder Auswahl, was dich interessiert. Die Themen, nach denen sie auswählt, findest du auf der Karte der Routine unter „**Mehr zu**“ und „**Weniger zu**“. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die noch offene. Sie sendet nie eine Benachrichtigung.

Sie liest nur den Absender, den Betreff und den Anfang jedes neuen Newsletters. Außerdem stellt sie deiner KI dazu eine kurze Frage, mit einem Tageslimit, damit es günstig bleibt. Mit „**Zeitpunkt ändern**“ legst du die Uhrzeit fest. Sobald du die Beschreibung änderst, wird sie wie jede andere Routine anhand deiner Formulierung ausgeführt.

„**Geburtstage**“ erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Dazu zählen Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Zu jeder Person gibt es einen kurzen Grußentwurf in dem Chat oder E-Mail-Thread, den du normalerweise mit ihr nutzt, zum Beispiel im WhatsApp-Chat oder in deinem E-Mail-Verlauf, und zwar in ihrer Sprache. Der Gruß wird erst gesendet, wenn du ihn abschickst. Wenn niemand Geburtstag hat, wird keine Aufgabe erstellt.

Geburtstage werden aus deinen Kalendern übernommen: aus Geburtstagsereignissen und dem Geburtstagskalender von Google, die jeden Morgen ausgelesen werden, auch wenn sie nicht synchronisiert sind, sowie aus dem Geburtstagskalender von Outlook. Außerdem kommen sie aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn bisher kein Geburtstag eingetragen ist, steht im Ergebnis „**Noch keine Geburtstagsinfos**“ und es wird erklärt, wie du welche hinzufügen kannst.

„**Geburtstage aus Facebook importieren**“: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf „**Importieren**“. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Sie zeigt, wie viele Geburtstage sie gefunden hat und welche Personen im Graph anhand von Vor- und Nachnamen zugeordnet wurden. Wenn es mehrere Personen mit demselben Namen gibt, werden sie übersprungen und aufgelistet.

Nur mit „**Speichern**“ werden die Geburtstage auf der Seite der jeweiligen Person eingetragen. Außerdem wird das Facebook-Profilbild übernommen, wenn die Person noch kein Foto hat. Ein Geburtstag oder Bild, das du dort einträgst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Mit „**Erneut importieren**“ in der Aufgabe kannst du das tun. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe in der Aufgabe auf „Bei Facebook anmelden“ und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nie an.

Freunde, die niemandem in deinem Graph zugeordnet sind, werden gezählt und einige Namen werden angezeigt. Mit „**… als persönliche Kontakte hinzufügen**“ kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Die Kontakte erhalten jeweils ihren Namen und Geburtstag und werden nie mit einer Work Fleet geteilt. Personen, deren Namen bereits jemand in deinem Graph hat oder die du dauerhaft gelöscht hast, werden übersprungen. Geburtstage werden weiterhin nur für Personen erinnert, denen du selbst schreibst.

Mit „**Rückgängig**“ in der Aufgabe werden genau diese Personen wieder entfernt, auch nach „**Erneut importieren**“.

„**Abos und Testphasen**“ liest einmal im Monat Belege, Rechnungen und Verlängerungsbenachrichtigungen und fasst deine Abos in einer Aufgabe zusammen: die Kosten, die nächste Abbuchung und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo „**Behalten**“ oder „**Kündigen**“. Ein Abo, das du behalten möchtest, wird nicht noch einmal abgefragt, es sei denn, der Preis ändert sich. Mit „**Kündigen**“ erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Er wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine jeden Tag, ob innerhalb der nächsten 7 Tage eine Testphase oder Verlängerung abgerechnet wird. In diesem Fall erstellt sie eine Aufgabe.

Wenn die Kündigung auf der Website erledigt werden soll, zum Beispiel durch den Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung. The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Siehe [Ausführen](do-it.md).

„**In Kontakt bleiben**“ erinnert dich von Zeit zu Zeit daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Grund gibt. Auf der Karte kannst du aus einer kurzen Liste auswählen, mit wem du regelmäßig selbst in beide Richtungen schreibst. Oder tippe auf „**Jemand anderes**“, um eine andere Person in deinem Graph nach Namen oder Adresse zu suchen. Mit der Eingabetaste wird der erste Treffer hinzugefügt, mit Esc wird die Suche geschlossen. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne eine Person mit ×.

Eine Erinnerung kommt nur, wenn du deutlich länger als sonst nicht mit der Person gesprochen hast und es einen konkreten Gesprächsanlass gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird kurz nach diesem Tag erneut geprüft und die neuesten Nachrichten werden berücksichtigt. Die Aufgabe nennt den Grund und enthält einen kurzen Nachrichtenentwurf in dem Chat, den du normalerweise mit der Person nutzt, und zwar in ihrer Sprache. Die Nachricht wird erst gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und höchstens eine pro Person und Monat. An Personen, mit denen du dich vor Kurzem unterhalten hast, wird keine gesendet. Mit „**Nicht nötig**“ bei einer Erinnerung wartest du für diese Person länger. Jedes Mal wird die Wartezeit verlängert.

Die Routine sendet nie eine Benachrichtigung und bleibt im persönlichen Bereich: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf der Arbeit, also auf Inhalten aus deinen Work-Konten oder einem Versprechen oder Fakt über die Arbeit, und der Entwurf wird in einer Unterhaltung außerhalb der Arbeit erstellt, sofern du eine hast.

„**Gebrauchte Fundstücke**“ beobachtet eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach „**Hinzufügen**“ ein. Wenn du möchtest, kannst du eigene Filter hinzufügen, zum Beispiel „unter 300, höchstens 30 km entfernt, kein ‚Ersatzteilspender‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Anzeigen, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jede neue passende Anzeige wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand sowie anhand von Bewertungen, Bewertungspunktzahl und Kontodauer den Verkäufer. Die guten Treffer kommen in eine Aufgabe. Zu jedem gehören das Foto, der Titel, der Preis und ein kurzes Urteil. Tippe auf einen Treffer, um die Anzeige im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Treffer oben hinzugefügt, die Anzahl wird erhöht und du wirst erneut benachrichtigt, denn gute Angebote sind schnell weg. Wenn du die Aufgabe als erledigt markierst, beginnt der nächste Treffer eine neue Aufgabe. Ein Durchlauf ohne gute Treffer ändert nichts.

Die Routine arbeitet sparsam und rücksichtsvoll: pro Durchlauf wird die Suche einmal ausgelesen, höchstens 6 Anzeigen werden mit einer Pause dazwischen geöffnet und über alle deine Suchen hinweg höchstens 40 Anzeigen pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI und einem Foto. Beim ersten Durchlauf werden die neuesten Anzeigen geprüft und die übrigen als gesehen erfasst. Bei späteren Durchläufen werden nur neue Anzeigen berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, weist eine Aufgabe darauf hin. Mit „**Öffnen**“ kannst du die Seite im Browser von The Machine ansehen. Melde dich selbst an oder löse die Prüfung dort. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie an und löst keine Prüfung für dich. Sie kontaktiert, überbietet oder kauft nie für dich.

Mit „**Suche ändern**“ auf der Karte der Routine kannst du eine neue Adresse oder Filter festlegen. Mit „**Zeitpunkt ändern**“ kannst du einen anderen Rhythmus einstellen, zum Beispiel „alle 6 Stunden“.

„**Nachbestellungen**“ liest Bestellbestätigungen von Onlineshops in deinen E-Mails und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich wieder Zeit für einen Kauf ist, erstellt die Routine eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem Datum deines letzten Kaufs.

Mit „**Im Geschäft zur Kasse gehen**“ wird [der Bezahlvorgang des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine einen passenden Treffer bestätigen kann. Andernfalls öffnet sie dort die Artikelseite. Prüfe deine Bestellung und bezahle auf der Website des Shops. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in regelmäßigem Abstand. Ein einmaliger Kauf oder ein ungewöhnlich langer Abstand führt daher zu keiner Aufgabe. Zurzeit liest sie Bestellungen aus Shops, die Shopify verwenden. Deine KI liest nur neue Bestell-E-Mails dieser Shops, mit einer kurzen Frage pro Durchlauf. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

„**Punkte verbinden**“ liest einmal pro Woche aktuelle Unterhaltungen nebeneinander und sucht nach Aufgaben, die erst sichtbar werden, wenn man mehrere Unterhaltungen zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler und in einer anderen Unterhaltung steht die Lösung. Oder ein Familientermin überschneidet sich mit einer Buchung.

Die Routine erstellt höchstens vier Aufgaben pro Woche. Jede zitiert die Nachrichten, die sie miteinander verknüpft, und enthält einen fertigen Entwurf oder Plan. Work und Personal werden nie miteinander vermischt. Bei einer schwachen Verbindung, einem bereits vergangenen Datum oder wenn eine Aufgabe dasselbe schon abdeckt, wird keine Aufgabe erstellt. Unterhaltungen, die sie bereits einmal verknüpft hat, werden nicht erneut verknüpft. Wenn es in einer Woche nichts Eindeutiges gibt, steht dort „**Nichts Neues**“.

Jede Unterhaltung wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. So fallen pro Woche nur ein paar kurze Fragen an deine KI an. Mit „**Jetzt ausführen**“ wird die Routine sofort gestartet. Mit „**Ausprobieren**“ unter „**Bearbeiten**“ kannst du sehen, was sie erstellen würde, ohne dass Aufgaben erstellt werden.

„**Was hat sich geändert?**“ vergleicht jede Woche neue Nachrichten mit älteren in deinen E-Mails und Chats, darunter Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X und Intercom. Die Routine vergleicht auch Nachrichten aus verschiedenen Diensten miteinander: Eine WhatsApp-Nachricht kann ändern, was in einer E-Mail vor Monaten stand. Work und Personal werden nie miteinander verglichen. Die Routine ist noch nicht für alle verfügbar. Sie wird nur auf Machines angezeigt, auf denen sie aktiviert wurde.

Ein von dir veröffentlichtes Feature könnte den Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr gilt.

Eine Aufgabe erklärt klar, was sich geändert hat und womit es verglichen wird, zum Beispiel „Acme sagt jetzt, der Export sei verfügbar. In ihrer E-Mail vom März stand, er fehle noch“ oder „deine WhatsApp-Nachricht vom März“. Sie enthält beide Nachrichten und einen Entwurf oder Vergleich.

Es wird nichts automatisch gesendet. Check-ins, Jahrestage, Newsletter und Neuigkeiten ohne Veränderung führen zu keiner Aufgabe. Mit „**Nicht nötig**“ wird die frühere Unterhaltung ausgeschlossen, auch wenn ein weiteres Update eingeht. Die Routine prüft eine Stichprobe und erstellt höchstens vier Aufgaben pro Woche. Deshalb kann sie einen Treffer übersehen. Mit „**Stoppen**“ wird die Prüfung beendet.

„**Entdeckungen**“ sucht einmal pro Woche im Web nach Dingen, die deine Arbeit beeinflussen könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Suche nutzt deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Zusammenfassungsthemen. Häufig wird nichts gefunden. Dann gibt es keine Aufgabe.

Work und Personal werden getrennt betrachtet. Jeder Treffer wird als unaufdringliche Aufgabe im jeweiligen Bereich angezeigt, mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Information wird innerhalb einer Woche nie zweimal gesucht und dieselbe Seite wird dir nie zweimal angezeigt. Mit „**Nicht nötig**“ und einer Begründung kannst du die Suche steuern. Zwei Treffer zum selben Thema beenden sie. Mit „**Ausführen**“ bei einem Treffer wird nur etwas gelesen und ein Entwurf erstellt. Für eine Anmeldung oder zum Senden braucht es deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Wörter aus deinen Zusammenfassungsthemen und dieses oder das nächste Jahr gesendet, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen, darunter Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Wenn du die Beschreibung änderst, beeinflusst das die Suche. Sie läuft aber weiterhin mit eigenem Code, und die Änderungen bestimmen nie, was eine Suche senden darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gilt ein Limit für Suchanfragen und KI-Nutzung. Sobald es erreicht ist, wird die Suche beendet.

Solange die Routine einer Vorlage deren Formulierung beibehält, wird sie mit eigenem Code und ohne deinen KI-Tarif ausgeführt. „Spam aufräumen“ listet neue E-Mails unbekannter Absender zuerst mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn solche E-Mails vorhanden sind. „In Kontakt bleiben“ fragt nur nach einer oder zwei ausgewählten Personen. Sobald du die Formulierung änderst, wird die Routine wie jede andere anhand deiner Formulierung ausgeführt.

„Newsletter aufräumen“ und „Spam aufräumen“ enden weiterhin mit einer Aufgabe, in der du für jede E-Mail eine Auswahl triffst. Bei einer bearbeiteten Routine für „Geburtstage“ wird das Ergebnis mit höchstens einem Entwurf angezeigt, nicht mit einer Aufgabe pro Person. Mit „**Zurück zur Vorlage**“ unter „**Bearbeiten**“ kannst du die ursprüngliche Formulierung wiederherstellen.

## Was eine Routine macht

Zur festgelegten Zeit liest deine Machine, was sie braucht, etwa deine Nachrichten, Besprechungen und den Graph, und stellt das Ergebnis auf der Seite „Routinen“ bereit. Für jedes Ergebnis steht „**Bereit**“, „**Nichts Neues**“ mit einer Begründung oder „**Hat nicht geklappt**“ mit einer Begründung. Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als abgeschlossen.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Webadressen und bekannte Websites. Sie öffnen nie eine Adresse, die eigens erstellt wurde, um gelesene Inhalte zu übermitteln. Nur eine Vorlage kann E-Mails ändern, und auch nur dann, wenn du die Änderung in der Aufgabe bestätigst.

Wenn eine Routine etwas veröffentlichen oder eine Nachricht senden soll, erledigt sie alle Schritte bis dahin und zeigt den Entwurf, zum Beispiel „**Würde auf X veröffentlichen:**“. Nach einem echten Durchlauf erhältst du den Entwurf als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name der Aufgabe nennt ihr Thema und den Ort, an dem sie erscheint. Über „**Von deiner Routine**“ darunter kannst du die Routine öffnen. Die Schaltfläche benennt den Schritt, zum Beispiel „**Beitrag vorbereiten**“. Damit wird der Beitrag vorbereitet, aber nichts veröffentlicht. Du kannst ihn im Ergebnis selbst veröffentlichen. Wenn The Machine das nicht für dich übernehmen kann, öffnet die Schaltfläche dort die entsprechende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus sie verschickt wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Du wirst daher nie gefragt, ob du sie verschieben möchtest.

Ein Durchlauf kann deinen aktivierten [Skills](skills.md) folgen, die anhand der Aufgabe der Routine ausgewählt werden. Nur passende Skills werden vollständig gelesen. Im Ergebnis stehen sie unter „**Verwendet:**“. Eine Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter „**Deine Routinen**“, unter den Vorschlägen. Ein langes Ergebnis wird zu einer kurzen Vorschau eingeklappt. Mit „**Mehr anzeigen**“ oder durch Tippen darauf kannst du es öffnen.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt. So kann die Routine sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für wiederkehrende Leseschritte erstellen, zum Beispiel dafür, welche E-Mails oder Änderungen auf GitHub geprüft werden sollen. Bei den nächsten Durchläufen werden diese Schritte zuerst mit einfachem Code ausgeführt. Die KI wählt nur noch aus, was wichtig ist, und formuliert es. So werden weniger Tokens benötigt. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbst und behebt das Problem. Das Rezept wird im Menü ⋯ unter „**Erweitert: Skriptschritte**“ angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste wird einmal ausgeführt. Jedes Datum wird nur einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn die Nutzung deines KI-Tarifs knapp ist, wie bei allen Hintergrundaufgaben. Mit „**Jetzt ausführen**“ wird die Routine sofort und vor den geplanten Durchläufen ausgeführt. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit „**Bearbeiten**“ kannst du den Namen und die Aufgabe ändern. Der Ausführungszeitpunkt und bisherige Ergebnisse bleiben erhalten. Mit „**Zeitpunkt ändern**“ kannst du einen neuen Rhythmus in deinen eigenen Worten festlegen, zum Beispiel „jeden Werktag um 8 Uhr“. Bei beiden Optionen gibt es „**Speichern**“ und „**Abbrechen**“. Am Computer kannst du auch mit Esc oder einem Klick außerhalb abbrechen.

Unter „**Bearbeiten**“ wird mit „**Ausprobieren**“ die neue Formulierung einmal ausgeführt und das Ergebnis dort angezeigt. Bis du auf „**Speichern**“ tippst, bleibt die Routine unverändert.

Mit „**Pausieren**“ werden die Durchläufe angehalten, bis du auf der Karte „**Fortsetzen**“ auswählst. Pausierte Routinen warten unter „**Pausiert**“, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht ausgeführt. Mit „**Stoppen**“ wird eine Routine endgültig beendet.

Es können bis zu 20 Routinen hinzugefügt werden, einschließlich pausierter Routinen. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine „**Änderungen anfragen**“ verwendest oder im Chat der Routine schreibst und deine Anmerkung für jeden Durchlauf gilt, zum Beispiel „nie Emojis verwenden“, wird dir in der Aufgabe und im Chat unter der Antwort „**Auch die Routine ändern**“ angeboten. Dort siehst du, was sich an der Formulierung der Routine ändert. Die Änderung wird erst übernommen, wenn du auf „**Ändern**“ tippst. Mit „**So lassen**“ bleibt alles unverändert. Wenn du nur den Entwurf korrigieren möchtest, wird keine Option angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in deinen eigenen Worten, was eine Routine tun soll, und deine Machine erledigt den Rest.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ „**Erweitert: Skriptschritte**“. „**Bearbeiten**“ wird nur angezeigt, wenn die Routine bereits Skriptschritte enthält. „**Daten holen**“ führt zuerst einen Befehl in seinem Ordner aus, bei leerem Feld in deinem Home-Ordner, und zwar höchstens für die angegebene Anzahl Sekunden. Die Ausgabe wird an den Durchlauf übergeben. Wenn keine weitere Beschreibung angegeben ist, wird die Ausgabe als Ergebnis verwendet.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob eine Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite nicht gefunden wurde. Ist das der Fall, teilt sie es dir einmal mit und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Zeitüberschreitungen im Browser und „**Nichts Neues**“ halten eine Routine nicht an. „**Ausprobieren**“ zählt nicht zu den zwei fehlgeschlagenen Durchläufen.

„**Prüfung**“ übergibt das Ergebnis nach dem Durchlauf als Eingabe. Wenn der Befehl mit einem Fehler beendet wird, zeigt der Durchlauf „**Hat nicht geklappt**“ und die Meldung der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer einzelnen Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Skriptschritte werden von dir festgelegt und sind nur in deinem Dashboard eingerichtet. Bei einem Testlauf und bei „**Ausprobieren**“ wird auch „Daten holen“ ausgeführt und darauf hingewiesen. Es wird trotzdem nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter „**Vorgeschlagen**“ als Routinen angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Korrekturen am Job werden übernommen, gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder Inhalte gelesen hat, die von einem Skript gesammelt wurden, werden sie als „Daten holen“ übernommen. Mit „**Hinzufügen**“ wird daraus eine Routine. Mit „**Nein danke**“ wird dieser Job nie wieder angeboten. Wenn ein Job dich an eine Aufgabe erinnert hat, wird er stattdessen unter Aufgaben als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede Routine über „**Bearbeiten**“ und „**Zeitpunkt ändern**“ im Menü ⋯ ändern. Mit „**Erneut ausführen**“ wird er jetzt mit der aktuellen Formulierung ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Er liest nur, wird einmal pro Tippen ausgeführt und ersetzt das alte Ergebnis durch das neue.

Es können höchstens drei Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Durchläufe fragt die Routine: „**Den alten OpenClaw-Job ausschalten?**“ Sie wird nur ausgeschaltet, wenn du auf „**Ausschalten**“ tippst. Du kannst sie in OpenClaw wieder einschalten. Mit „**Behalten**“ laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie ohne OpenClaw als Routine unter „**Vorgeschlagen**“ vor. Sie sucht nach:

- derselben Anfrage mindestens drei Mal hintereinander, zum Beispiel „die offenen Support-Tickets zusammenfassen“ jeden Montag;
- einer E-Mail, die du regelmäßig sendest, zum Beispiel einem wöchentlichen Bericht an dein Team;
- Newslettern und Aktualisierungs-E-Mails, die jede Woche eingehen;
- einem geschäftigen Slack-Channel, in dem andere jede Woche schreiben;
- E-Mails, die du einzeln an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsnachrichten an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, zum Beispiel einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, etwa „4-mal hintereinander angefragt“ oder „6 E-Mails in 3 Wochen an Sam weitergeleitet“. Der Vorschlag wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Support- oder Entwicklungszusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung der Newsletter, die du erhältst.

Vorgeschlagen werden nur Aufgaben, die speziell für dich relevant und eindeutig nützlich sind. Eine Nachrichtenzusammenfassung berücksichtigt nur deine eigenen Newsletter, nie eine allgemeine Auswahl. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Sie sendet keine Benachrichtigung. Mit „**Nein danke**“ wird der Vorschlag nicht noch einmal angezeigt. Weiterleitungen und Antworten bleiben dem Konto zugeordnet, von dem sie gesendet wurden. Work und Personal werden daher nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine ist eine Aufgabe, die deine Machine selbst erledigt und dir anzeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag sagen, welche Deals eingeschlafen sind“.
