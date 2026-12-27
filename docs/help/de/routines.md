---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel eine Zusammenfassung deiner offenen Deals am Montag. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, machine/routines/routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 43aa386c76410362
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was die Routine tun und wann sie es tun soll: „Fasse jeden Montag um 9 Uhr meine offenen Deals zusammen“ oder „Liste jeden Morgen an Werktagen die Mails auf, auf die ich noch antworten muss“. Wähle dann **Hinzufügen**.

Wenn du keine Uhrzeit angibst, wird die Routine um 8:00 Uhr ausgeführt. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält die Routine einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** wird die Routine anschließend regelmäßig ausgeführt, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Im Chat danach fragen

Frag einfach im Chat einer Aufgabe, im Chat mit The Machine oder in [Talk](talk-live.md): „Können wir das jede Woche wiederholen?“, „Behalte das im Blick“, „Mach das bis zum 15. Juni jeden ersten Montag“. Die Routine wird sofort eingerichtet, ohne Testlauf. Im Chat werden ihr Name, ihr Rhythmus und der nächste Ausführungszeitpunkt angezeigt, dazu **Öffnen** und **Ändern**.

Eine Routine, die du für eine Aufgabe anforderst, baut auf ihr auf: Bei jedem Durchlauf liest sie das Ergebnis der Aufgabe und sieht nach, wem du schon geschrieben hast. So bekommt niemand dieselbe Nachricht zweimal. Bei der Aufgabe steht dann „Wird jeden Mittwoch wiederholt“, auch wenn sie bereits erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Durchlauf Nachrichten geschrieben werden müssen, erhältst du bis zu drei davon zusammen in einer Aufgabe, fertig zum Lesen und **Senden**. Es wird nichts selbstständig verschickt. Ein Ergebnis ohne Nachricht erhältst du als Benachrichtigung. Findet ein Durchlauf nichts Neues, bleibt er still.

Frag genauso nach ihnen: „Was erledigst du jede Woche für mich?“, „Mach das um 9 Uhr“, „Pausiere sie“, „Führe sie jetzt aus“, „Wiederhole das nicht mehr“. Wenn eine Antwort sagt, dass etwas geplant ist, stimmt das auch: The Machine gleicht die Antwort mit deinen Routinen ab, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch ausgeführt werden, wenn eine Nachricht eintrifft. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und ergänze, was zu tun ist: „Immer wenn ein Kunde einen Fehler meldet, prüfe GitHub auf bestehende Meldungen und bereite eine Nachfassnachricht vor“. Füge mit „nur wenn“ eine Bedingung hinzu: „Immer wenn eine Rechnung eintrifft, füge sie nur dann zu meiner Tabelle hinzu, wenn sie über 1.000 liegt“.

Beim Testlauf wird **Anhand des Verlaufs testen** ausgeführt: Es wird aufgelistet, welche Nachrichten der letzten 14 Tage die Routine ausgelöst hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die neuesten paar Hundert Nachrichten geprüft und es wird angezeigt, wie weit zurück die Prüfung reicht. Wenn deine Nachrichten erst später beginnen, etwa weil du ein Postfach gerade erst verbunden hast, wird angezeigt, ab wann sie berücksichtigt werden. Über **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine anschließend wirklich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was gelesen und ausgelassen wurde. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle unter „Learning“ > „Skills“ dafür **Ausführen, wenn …**. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, es sei denn, du nennst einen Dienst („auf Slack“, „per Mail“) oder Besprechungen („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle von acme.com“), um nur diese zu beobachten. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzuschränken.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen der Routine eintreffen. Importierte Verläufe, Nachrichten, die beim erstmaligen Verbinden eines Kontos eingehen, deine eigenen Nachrichten und Inhalte von The Machine, etwa der Entwurf einer Routine, lösen sie nie aus.

Jeder Durchlauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder anderen Routine in einer Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Stapeln und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einem Gespräch lösen gemeinsam einen Durchlauf aus. Ein Gespräch, das bereits einen Durchlauf ausgelöst hat, kann 12 Stunden lang keinen weiteren auslösen. Eine Direktnachricht auf Slack zählt als ein Gespräch, ein Kanal wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einem Intercom-Gespräch zählt als neue Nachricht, und das kleine Modell liest diese Antwort.

Wenn ein Durchlauf noch läuft, werden neue Nachrichten aus demselben Gespräch darin berücksichtigt. Treffen Nachrichten gleichzeitig in mehreren Gesprächen ein, erhält jedes seinen eigenen Durchlauf, nacheinander.

Auf der Karte steht, wie viele Durchläufe die Routine pro Tag startet: bis zu 50, sofern du keine andere Zahl auswählst. Unter „Zeitpunkt ändern“ findest du „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sind die Tagesdurchläufe aufgebraucht, steht auf der Karte „Für heute pausiert“ und es wird gezählt, wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, läuft die Routine sofort wieder.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem gilt das tägliche Nutzungslimit jeder Routine: Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung wie „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** beginnt sie mit den nächsten eintreffenden Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie wird sofort einmal ausgeführt und danach jeden Morgen um 7:30 Uhr. „Spam aufräumen“ wird stündlich ausgeführt, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“, „Was hat sich geändert?“ und „Entdeckungen“ einmal pro Woche und „Abos und Testphasen“ einmal im Monat. Auf der Karte steht die Formulierung der Routine, wie bei jeder anderen. Über **Bearbeiten** kannst du die Formulierung oder den Namen ändern.

Wenn GitHub oder Stripe verbunden ist, beginnt die Liste mit einem Beispiel für eine Routine, die bei einem Ereignis ausgeführt wird:

- „Immer wenn eine Prüfung auf main in GitHub fehlschlägt, sag mir, was und warum schiefgelaufen ist“
- „Immer wenn eine Stripe-Zahlung fehlschlägt, entwirf eine freundliche Mail an den Kunden“

Mit **Hinzufügen** wird zuerst der Verlauf getestet. Wenn du dort **Hinzufügen** wählst, wird die Routine übernommen. Was sie dir mitteilt, steht auf der Karte und in einer Benachrichtigung. Ein Entwurf wartet in einer Aufgabe auf dich. Das Beispiel verschwindet, sobald eine deiner Routinen auf diesem Dienst ausgeführt wird.

Wenn viele Newsletter eintreffen und „Newsletter aufräumen“ deaktiviert ist (mindestens 25 pro Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben eine Zeile mit der Anzahl und der vorgeschlagenen Aktion. Dort findest du **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn innerhalb einer Woche mindestens 5 Mails manuell als Spam markiert wurden. Mit **Einschalten** wird die Routine so hinzugefügt wie über **Hinzufügen** hier. Mit **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du bereits hattest, wird nie erneut angeboten.

Mit **Newsletter aufräumen** wird für jeden Bereich (Arbeit und Persönliches) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jede Mail gibt es **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-Mail von deiner Adresse aus verschickt. Andernfalls meldet The Machine dich auf der Seite der Mailingliste in ihrem eigenen Browser ab. Eine Anmeldung, ein Captcha oder dortige Auswahlmöglichkeiten musst du selbst erledigen. In der Zeile steht warum, mit **Abmeldeseite öffnen**.

Möchtest du nur verhindern, dass eine Liste Aufgaben auslöst, aber ihre Mails behalten? Schreib im Chat zu einer ihrer Mails: „Aus dieser Liste muss nichts zu einer Aufgabe werden“.

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie Google Groups eingegangen sind, werden unter dem Namen der Person aufgeführt, die sie geschrieben hat. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldeoption hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit Mails von unbekannten Absendern erstellt, die wie Spam aussehen. Für jede Mail gibt es **Spam** oder **Kein Spam**. Outlook verschiebt Spam nach Junk, Gmail markiert ihn als Spam. Die Prüfung erfolgt stündlich, sodass Spam in der Regel schon erkannt wird, bevor du ihn siehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Wenn Gmail nur zum Lesen verbunden ist, wie bei einer gehosteten Machine, können Mails nicht als Spam markiert werden. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein Mailkonto verbunden, wird in der Vorlage anstelle von **Hinzufügen** die Option **Mail verbinden** angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Gespräch, wenn du selbst in dem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie Google Groups eingegangen sind, zählen unter dem Namen der Person, die sie geschrieben hat, nicht unter dem Namen der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht noch einmal berücksichtigt. Wenn eine Mail eines Absenders, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, erneut in diesem Postfach eingeht, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt es.

**Spam** verschiebt nur diese Mail, nie den Rest des Gesprächs. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst als Spam markiert hast, helfen ebenfalls dabei, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du es in der Aufgabe bestätigst oder in [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen, damit der Absender nicht erfährt, dass du die Mail geöffnet hast.

Absender, für die du dich entschieden hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du für jeden Absender eine Entscheidung getroffen hast, steht in der Aufgabe, dass sie abgeschlossen ist. Dort findest du **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wenigen Newsletter-Beiträge, die deine Zeit wert sind, in einer Aufgabe zusammengestellt. Bei jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, niemals Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Wenn nichts besonders relevant ist, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand von Inhalten, die du öffnest, markierst oder ungelesen archivierst, sowie über **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Die ausgewählten Themen stehen auf der Routinenkarte unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters. Sie stellt deiner KI dazu eine kurze Frage pro Newsletter, mit einem Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierung änderst, wird die Routine wie jede andere anhand deiner Formulierung ausgeführt.

Mit **Geburtstage** wird für jede Person, die dir nahesteht und heute Geburtstag hat, eine Aufgabe erstellt. Berücksichtigt werden Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person wird ein kurzer Gruß in dem Chat- oder Mailverlauf entworfen, in dem du normalerweise mit ihr sprichst, zum Beispiel im WhatsApp-Chat oder in deinem Mailverlauf, und zwar in ihrer Sprache. Der Gruß wird nur gesendet, wenn du ihn verschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: Googles Geburtstagstermine und dem Kalender „Geburtstage“, der jeden Morgen ausgelesen wird, auch wenn er nicht synchronisiert ist, sowie dem Kalender „Geburtstage“ in Outlook. Sie stammen auch aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens „Birthday“ bei einer Person im Graph. Wenn noch kein Geburtstag gefunden wurde, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet dir eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite im eigenen Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jeder Person aus. Anschließend wird angezeigt, wie viele Geburtstage gefunden wurden und welche Personen anhand ihres Vor- und Nachnamens Personen in deinem Graph zugeordnet werden konnten. Namen, die mehreren Personen zugeordnet werden können, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der jeweiligen Personenseite übernommen: der Geburtstag und das Facebook-Profilbild für Personen, die noch kein Foto haben. Ein dort eingetragener Geburtstag oder ein Foto bleibt erhalten. Ein bereits vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Das kannst du über **Erneut importieren** in der Aufgabe tun. Im Browser musst du bei Facebook angemeldet sein. Falls du es nicht bist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nie selbst an.

Personen, die niemand in deinem Graph kennt, werden mit einigen Namen gezählt. Über **Alle als persönliche Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern: jeweils mit Name und Geburtstag, nie geteilt mit einer Work Fleet. Namen, die schon einer Person in deinem Graph gehören oder dauerhaft zu einer gelöschten Person gehörten, werden übersprungen. Geburtstagserinnerungen erhältst du weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen aus und fasst deine Abos in einer Aufgabe zusammen: die Kosten, das Datum der nächsten Abbuchung und einen Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wird nichts gefunden, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf, in dem du um die Kündigung bittest. Er wird erst gesendet, wenn du ihn verschickst. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgebucht wird. Dann wird eine Aufgabe erstellt.

Wenn die Kündigung auf der Website des Anbieters erledigt werden soll, etwa der Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es im Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich hin und wieder daran, dich bei einer Person zu melden, die dir nahesteht, aber nur, wenn es einen echten Grund gibt. Wähle auf der Karte aus einer kurzen Liste von Personen, mit denen du über mehrere Monate hinweg selbst Nachrichten austauschst. Oder tippe auf **Jemand anderes**, um über Namen oder Adresse eine andere Person in deinem Graph zu finden. Mit Enter wird der oberste Treffer hinzugefügt, mit Esc wird die Suche geschlossen. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne jemanden mit ×.

Eine Erinnerung wird nur erstellt, wenn du deutlich länger als üblich nicht mit der Person gesprochen hast und es etwas Konkretes zu sagen gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei datierten Neuigkeiten, etwa einem Umzug im nächsten Monat, wird die Situation kurz nach dem entsprechenden Tag mit den neuesten Nachrichten erneut geprüft. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf erstellt, dort, wo du normalerweise mit der Person sprichst, und in ihrer Sprache. Die Nachricht wird nur gesendet, wenn du sie verschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Pro Woche werden höchstens zwei Erinnerungen erstellt, höchstens eine pro Person im Monat und keine für Personen, mit denen du vor Kurzem gesprochen hast. Mit **Nicht nötig** wartest du bei einer Erinnerung für diese Person länger. Jedes Mal wird die Wartezeit verlängert.

Die Routine löst nie eine Benachrichtigung aus und bleibt Personal: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit (Nachrichten in deinen Work-Konten oder Versprechen und Fakten über die Arbeit) und erstellt Entwürfe, wenn möglich, in einem privaten Gespräch außerhalb der Arbeit.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Gebrauchtwarenplattform wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten hinzufügen, zum Beispiel „unter 300, im Umkreis von 30 km, kein ‚Ersatzteilspender‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Anzeigen, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Wörter werden zuerst mit einfachem Code geprüft.

Jede neue Anzeige, die diese Prüfung besteht, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung und den Verkäufer anhand seiner Bewertungen, seines Ratings und des Alters seines Kontos. Die guten Treffer kommen in eine Aufgabe, jeder mit Foto, Titel, Preis und einer einzeiligen Einschätzung. Tippe auf einen Treffer, um die Anzeige im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl wird erhöht und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück eine neue Aufgabe startet. Ein Durchlauf ohne gute Treffer ändert nichts.

Die Routine bleibt ressourcenschonend: ein Aufruf der Suche pro Durchlauf, höchstens 6 geöffnete Anzeigen pro Durchlauf mit einer Pause dazwischen und höchstens 40 geprüfte Anzeigen pro Tag über alle deine Suchen hinweg. Jede Prüfung besteht aus einer kurzen Frage an deine KI mit einem Foto. Beim ersten Durchlauf werden die neuesten paar Anzeigen geprüft und alle übrigen als bereits gesehen erfasst. So werden bei späteren Durchläufen nur neue Anzeigen berücksichtigt.

Wenn die Website dich auffordert, dich anzumelden, eine Roboterprüfung anzeigt oder das Auslesen verhindert, wird eine Aufgabe erstellt. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich selbst an oder löse dort die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie selbst an, löst nie eine Prüfung für dich und kontaktiert, überbietet oder kauft nie bei einem Verkäufer.

Mit **Suche ändern** auf der Routinenkarte kannst du eine neue Adresse oder neue Filter eingeben. Über **Zeitpunkt ändern** kannst du einen anderen Rhythmus festlegen, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Onlineshops in deinen Mails aus und erkennt, was du regelmäßig erneut kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich wieder so weit ist, wird eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** wird [der Bezahlvorgang des Geschäfts](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine den passenden Artikel sicher bestimmen kann. Andernfalls wird dort die Produktseite geöffnet. Prüfe deine Bestellung und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Damit eine Aufgabe erstellt wird, muss derselbe Artikel mindestens drei Mal in gleichmäßigen Abständen bestellt worden sein. Ein einmaliger Kauf oder eine ungewöhnliche Pause führt zu keiner Aufgabe. Derzeit werden Shops berücksichtigt, die Shopify verwenden. Deine KI liest nur neue Bestell-Mails von diesen Shops aus, mit einer kurzen Frage pro Durchlauf. Diese Aufgaben lösen keine Benachrichtigungen aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Zusammenhängen, die erst sichtbar werden, wenn man verschiedene Threads zusammennimmt. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Familientermin fällt mit einer Buchung zusammen.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die zusammengeführten Nachrichten und enthält einen fertigen Entwurf oder Plan. Arbeit und Persönliches werden nie vermischt. Ein schwacher Zusammenhang, ein bereits vergangener Termin oder etwas, das bereits in einer Aufgabe behandelt wird, führt zu keiner neuen Aufgabe. Threads, die bereits einmal zusammengeführt wurden, werden nicht erneut verbunden. Wenn es in einer Woche nichts Eindeutiges gibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eintrifft. So sind pro Woche nur wenige kurze Fragen an deine KI nötig. Mit **Jetzt ausführen** wird die Routine sofort ausgeführt. **Ausprobieren** unter **Bearbeiten** zeigt, was sie erstellen würde, ohne Aufgaben anzulegen.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren, in deinen Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und mehr), auch über verschiedene Dienste hinweg: Eine WhatsApp-Nachricht kann den Inhalt einer Mail von vor Monaten verändern. Arbeit und Persönliches werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar. Sie wird nur auf Machines, auf denen sie aktiviert wurde, unter „Vorlagen“ angezeigt.

Ein ausgeliefertes Feature könnte den Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine von dir erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr gilt.

In einer Aufgabe wird klar erklärt, was sich geändert hat und womit es verglichen wird, etwa „Acme sagt jetzt, dass der Export verfügbar ist. In ihrer Mail vom März stand, dass er fehlte“ oder „deine WhatsApp-Nachricht vom März“. Dazu werden beide Nachrichten und ein Entwurf oder Vergleich angezeigt.

Es wird nichts automatisch versendet. Regelmäßige Rückfragen, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn eine weitere Aktualisierung eintrifft. Die Routine prüft nur eine Stichprobe und erstellt höchstens vier Aufgaben pro Woche. Daher kann ihr ein passender Treffer entgehen. Mit **Stoppen** wird die Prüfung beendet.

**Entdeckungen** sucht einmal pro Woche im Web nach Informationen, die deine Arbeit beeinflussen könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regelung, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Suche berücksichtigt deine Projekte, seit Tagen offene Aufgaben, Erkenntnisse über dich und deine Interessen in der Zusammenfassung. Oft wird nichts gefunden. Dann wird keine Aufgabe erstellt.

Arbeit und Persönliches werden getrennt betrachtet. Jeder Fund erscheint als unauffällige Aufgabe im jeweiligen Bereich, mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird nie zweimal in einer Woche gesucht und dieselbe Seite wird dir nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Funde zum selben Thema beenden sie. Mit **Ausführen** bei einem Fund werden nur Informationen gelesen und Entwürfe erstellt. Eine Anmeldung oder ein Versand wartet auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Begriffe aus deinen Themen der Zusammenfassung und das aktuelle oder nächste Jahr übermittelt, etwa „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Suche läuft aber weiterhin mit eigenem Code, und die Formulierungen ändern nie, was sie übermitteln darf.

Die Suchen laufen über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Wird es erreicht, endet der Durchlauf.

Solange die Routine einer Vorlage deren Formulierung verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. „Spam aufräumen“ listet zuerst neue Mails unbekannter Absender mithilfe von Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es welche gibt. „In Kontakt bleiben“ fragt nur nach den ein oder zwei ausgewählten Personen. Wenn du den Namen der Routine änderst, bleibt das so. Sobald du ihre Formulierung änderst, läuft sie wie jede andere Routine anhand deiner Formulierung.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl pro Mail. Eine bearbeitete Routine „Geburtstage“ zeigt ihr Ergebnis und höchstens einen Entwurf an, keine Aufgabe pro Person. Über **Zurück zur Vorlage** unter **Bearbeiten** wird die ursprüngliche Formulierung wiederhergestellt.

## Was eine Routine macht

Zum geplanten Zeitpunkt liest deine Machine, was sie braucht, etwa deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Adressen, die erfunden wurden, um gelesene Inhalte zu übermitteln, werden nie geöffnet. Nur eine Vorlage kann Mails ändern, und auch nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine mit einem Beitrag oder einer Nachricht enden soll, führt sie alle Schritte bis dahin aus und zeigt den Entwurf an, etwa **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf erhältst du ihn als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name sagt, worum es geht und wo das Ergebnis erscheint. Über **Aus deiner Routine** darunter wird die Routine geöffnet. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die Seite, auf der du es selbst tun kannst.

Die Aufgabe wird im Bereich des Kontos erstellt, über das sie versendet wird, etwa in Work für das X-Konto deines Unternehmens. Du musst sie also nie verschieben.

Ein Durchlauf kann passende aktive [Skills](skills.md) berücksichtigen, je nachdem, was die Routine tut. Nur Skills, die dazu passen, werden vollständig gelesen. Im Ergebnis stehen sie unter **Verwendet:**. Ein Skill kann eine Routine nie dazu bringen, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb der Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau zusammengeklappt. Mit **Mehr anzeigen** oder durch Tippen auf das Ergebnis wird es geöffnet.

Jeder Durchlauf kennt das letzte Ergebnis und kann deshalb sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine ein Rezept für wiederkehrende Lesevorgänge erstellen, etwa dafür, welche Mails oder Änderungen auf GitHub geprüft werden sollen. Bei späteren Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt nur noch aus, was wichtig ist, und formuliert es. Das verbraucht weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbstständig und korrigiert es. Das Rezept steht im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Durchläufe nicht nachgeholt. Stattdessen wird nur der neueste Durchlauf einmal ausgeführt. Jedes Datum wird nur einmal ausgeführt, auch nach einem Neustart.

Eine Routine startet ungefähr innerhalb einer Minute nach dem geplanten Zeitpunkt. Wenn mehrere Routinen gleichzeitig starten sollen, werden sie nacheinander ausgeführt. Wie bei allen Hintergrundaufgaben warten sie, wenn dein KI-Tarif nur noch wenig Nutzung übrig hat.

Auf einem kleinen Computer mit OpenClaw muss eine Routine möglicherweise erst warten, bis die Prüfung deiner Nachrichten abgeschlossen ist. Das kann bis zu einer halben Stunde dauern.

Mit **Jetzt ausführen** wird die Routine sofort ausgeführt, vor den geplanten Durchläufen. Das Ergebnis erscheint auf der Karte, sobald es fertig ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Durchlauf wird es erneut versucht.

Wenn ein Durchlauf durch einen Neustart, einen Verbindungsabbruch oder einen überlasteten KI-Dienst unterbrochen wird, versucht deine Machine noch am selben Tag, ihn erneut auszuführen: nach 1, 10, 30 und 120 Minuten sowie, sobald wieder Kapazität verfügbar ist, an der Nutzungsgrenze deines KI-Tarifs. Auf der Karte steht, wann. Es bleibt der eine Durchlauf für dieses Datum. Du erhältst also nie zwei Ergebnisse. Möchtest du nicht warten? Wähle **Jetzt ausführen**.

Wenn es weiterhin nicht klappt oder der Tag vorbei ist, steht auf der Karte warum. Über **Jetzt ausführen** kannst du den Durchlauf erneut starten. Bei einer Routine, die bei einem Ereignis ausgeführt wird, heißt die Schaltfläche **Erneut ausführen**.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe ändern. Der Ausführungszeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Über **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten festlegen, etwa „jeden Werktag um 8 Uhr“. Beide Optionen bieten **Speichern** und **Abbrechen**. Auf einem Computer kannst du auch mit Esc oder durch Klicken außerhalb des Fensters abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Bis du **Speichern** wählst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** wählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht nachgeholt. Mit **Stoppen** wird die Routine endgültig beendet.

Es können höchstens 20 Routinen eingerichtet werden, auch wenn manche pausiert sind. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe der Routine **Änderungen anfragen** verwendest oder in ihrem Chat eine Nachricht schreibst, die für jeden Durchlauf gelten soll, etwa „Verwende nie Emojis“, wird dir **Auch die Routine ändern** angeboten. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Es wird angezeigt, was sich an der Formulierung der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Bei einer Korrektur, die nur den jeweiligen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe mit eigenen Worten, was eine Routine tun soll. Deine Machine findet den Rest heraus.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. Über **Bearbeiten** kannst du die Schritte erst sehen, wenn die Routine welche hat. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, in seinem Ordner oder, falls kein Ordner angegeben ist, in deinem Home-Ordner. Die Ausführung ist auf die angegebene Anzahl Sekunden begrenzt. Die ausgegebene Zeile wird an den Durchlauf übergeben. Wenn keine weitere Formulierung vorhanden ist, wird die Ausgabe als Ergebnis verwendet.

Nachdem zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite nicht gefunden wird. Falls ja, wirst du einmal informiert und die Routine wartet. Öffne sie, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Durchläufen.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe verwendet. Wird der Befehl mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Ein fehlgeschlagener Befehl zum Datenholen wird auf dieselbe Weise angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Es sind keine Pipes oder Variablen erlaubt. Die Skriptschritte gehören dir und werden nur in deinem Dashboard eingerichtet. Bei einem Testlauf und bei **Ausprobieren** wird auch der Befehl zum Datenholen ausgeführt und darauf hingewiesen. Es wird trotzdem nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Ein Skriptschritt sollte also nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw eingerichtet hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder Inhalte gelesen hat, die ein Skript-Job gesammelt hat, wird es als Schritt zum Datenholen übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wirst du nicht mehr nach diesem Job gefragt. Ein Job, der dich an etwas erinnert hat, wird stattdessen auf der Seite „Aufgaben“ als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede andere Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen. Mit **Erneut ausführen** wird er mit der aktuellen Formulierung sofort ausgeführt, damit du neuere Ergebnisse siehst, etwa nach einem ruhigen Wochenende. Dabei wird nur gelesen. Jeder Tipp führt einen Durchlauf aus, dessen Ergebnis das alte ersetzt.

Wenn der Chat einer Aufgabe früher einen solchen Job für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten, mit einem Link zu dieser Aufgabe. Wenn du dann **Hinzufügen** wählst, wird der alte Job gleichzeitig ausgeschaltet, damit nichts doppelt ausgeführt wird.

Gleichzeitig warten höchstens drei weitere Vorschläge. Nach einer Woche mit erfolgreichen Durchläufen fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Ausgeschaltet wird er erst, wenn du **Ausschalten** wählst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinem Arbeitsalltag

Deine Machine erkennt auch Arbeiten, die du regelmäßig erledigst, und schlägt sie als Routine unter **Vorgeschlagen** vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens drei Mal hintereinander, zum Beispiel „Fasse jeden Montag die offenen Support-Tickets zusammen“;
- eine Mail, die du regelmäßig sendest, etwa einen Wochenbericht an dein Team;
- Newsletter und Update-Mails, die jede Woche wiederkommen;
- einen aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deinen Partner: Eine wöchentliche Zusammenfassung für diese Person erspart dir das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, etwa eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag beschreibt, was erkannt wurde, etwa „4 Mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst. Denk an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die speziell für dich und klar nützlich sind: Eine Nachrichtenzusammenfassung umfasst nur deine eigenen Newsletter, nie allgemeine Nachrichten. Wenn nichts passt, wird kein Vorschlag angezeigt.

Die Routine prüft höchstens einmal am Tag und zeigt höchstens einen neuen Vorschlag pro Woche an, ohne Benachrichtigung. Mit **Nein danke** wird derselbe Vorschlag nie erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem sie gesendet wurden, damit Work und Personal getrennt bleiben. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Entscheidend ist, wer die Arbeit jedes Mal erledigt. Du erledigst sie selbst: Eine [wiederkehrende Aufgabe](recurring.md) erscheint erneut. Deine Machine erledigt sie: eine Routine, auch wenn du ihre Entwürfe noch freigibst. Wenn du im Chat danach fragst, wird die passende Option ausgewählt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „Sag mir jeden Freitag, welche Deals eingeschlafen sind“.
