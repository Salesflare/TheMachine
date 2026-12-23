---
title: Routinen
area: cards
summary: Arbeit, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel eine Zusammenfassung deiner offenen Deals am Montag. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 5748955876c052a3
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was die Routine wann tun soll: „Fasse jeden Montag um 9 Uhr meine offenen Deals zusammen“ oder „Liste jeden Morgen unter der Woche die E-Mails auf, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft die Routine um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwerfen.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und sage, was die Routine tun soll: „Immer wenn ein Kunde einen Fehler meldet, prüfe GitHub auf vorhandene Meldungen und bereite eine Nachfassnachricht vor.“ Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „Immer wenn eine Rechnung eingeht, füge sie nur dann meiner Tabelle hinzu, wenn sie über 1.000 liegt.“

Der Testlauf heißt **Anhand des Verlaufs testen**: Er listet die Nachrichten der letzten 14 Tage auf, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft die Routine die letzten paar Hundert Nachrichten und gibt an, wie weit sie zurückgekommen ist. Wenn deine Nachrichten erst später beginnen, zum Beispiel bei einem neu verbundenen Postfach, gibt sie an, ab wann Nachrichten vorhanden sind. Mit **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Zeitplans.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine dann tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis sowie, was sie gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Wenn du auf diese Weise einen Skill ausführen möchtest, wähle unter Lernen > Skills dafür **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt E-Mails und Chats, sofern du nicht ausdrücklich einen Dienst („in Slack“, „per E-Mail“) oder Besprechungen („eine Besprechungseinladung“) nennst. Nenne eine Adresse oder Domain („jemand von acme.com“), damit nur diese berücksichtigt werden. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Die Routine berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie wird nie für importierten Verlauf, die ersten Nachrichten eines neu verbundenen Kontos, deine eigenen Nachrichten oder Inhalte ausgeführt, die The Machine erstellt hat, zum Beispiel den Entwurf einer Routine.

Jeder Durchlauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst kommen einfache Prüfungen: Art der Nachricht, Absender und Bereich. Nur wenn deine Formulierung eine Beurteilung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Gruppen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in derselben Unterhaltung starten einen Durchlauf. Eine Unterhaltung, die bereits einen Durchlauf gestartet hat, kann 12 Stunden lang keinen weiteren starten. Eine Direktnachricht in Slack gilt als eine Unterhaltung. In einem Channel werden die Threads einzeln betrachtet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung gilt als neue Nachricht, die das kleine Modell liest. Wenn ein Durchlauf noch läuft, werden die neuen Nachrichten darin berücksichtigt.

Auf der Karte steht, wie viele Durchläufe die Routine täglich startet: höchstens 50, sofern du keine andere Zahl auswählst. Unter „Zeitpunkt ändern“ kannst du bei „Durchläufe pro Tag“ 20, 50, 100 oder „Unbegrenzt“ auswählen. Sind alle Tagesdurchläufe aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Erhöhst du das Limit, läuft die Routine sofort wieder.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungsbudget. Außerdem gilt für jede Routine ein eigenes tägliches Nutzungsbudget. Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Zeitplan und Formulierungen wie „immer wenn …“. Mit **Pausieren** wird die Suche gestoppt. Nach **Fortsetzen** berücksichtigt die Routine wieder neu eingehende Nachrichten.

## Vorlagen

Unter **Vorlagen** am unteren Rand von Routinen kannst du mit **Hinzufügen** eine fertige Routine einschalten. Sie wird sofort einmal ausgeführt und anschließend jeden Morgen um 7:30 Uhr. Ausnahmen: Spam aufräumen läuft stündlich, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat. Auf der Karte steht wie bei jeder Routine, was sie tut. Mit **Bearbeiten** kannst du den Text oder den Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen deaktiviert ist, erscheint über deinen Aufgaben eine Zeile. Das passiert bei mindestens 25 Newslettern von mindestens 5 Absendern pro Woche. Die Zeile zeigt, wie viele Newsletter eingegangen sind und was die Routine tun würde. Dazu gibt es **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 E-Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie hier mit **Hinzufügen** hinzugefügt. Mit **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du bereits hattest, wird ebenfalls nicht erneut angeboten.

Mit **Newsletter aufräumen** wird für jeden Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des letzten Tages erstellt. Für jeden Newsletter gibt es die Optionen **Behalten** oder **Abmelden**. Zum Abmelden wird der Ein-Klick-Link des Newsletters verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-E-Mail von deiner Adresse. Andernfalls meldet The Machine dich über die Seite des Newsletters in ihrem eigenen Browser ab. Falls dort eine Anmeldung, ein Captcha oder eine Auswahl nötig ist, musst du dich darum kümmern. In der Zeile steht der Grund, dazu gibt es **Abmeldeseite öffnen**.

Wenn du für eine Mailingliste keine Aufgaben möchtest, aber ihre E-Mails behalten willst, schreibe im Chat zu einer der E-Mails: „Aus dieser Liste muss nichts zur Aufgabe werden.“

Quittungen, Bestellungen und Zahlungshinweise werden ausgelassen. E-Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit E-Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede E-Mail gibt es die Optionen **Spam** oder **Kein Spam**. Outlook verschiebt Spam in Junk, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam meist schon erkannt wird, bevor du ihn siehst. Solange die Aufgabe offen ist, werden neue Spam-E-Mails derselben Aufgabe hinzugefügt.

Wenn Gmail nur lesend verbunden ist, wie bei einer gehosteten Machine, kann die Routine E-Mails nicht in den Spam verschieben. In diesem Fall führt **Spam** zu einem Link, über den du die E-Mail in Gmail markierst. The Machine merkt sich den Absender als Spam. Wenn kein E-Mail-Konto verbunden ist, wird in der Vorlage anstelle von **Hinzufügen** die Option **Mail verbinden** angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in diesem Thread selbst geschrieben hast. E-Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden der schreibenden Person zugeordnet, nie der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht noch einmal abgefragt. Wenn eine E-Mail von einem Absender, den du in der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach eingeht, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen reicht zur Bestätigung.

Mit **Spam** wird nur diese E-Mail verschoben, nie der Rest der Unterhaltung. E-Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. E-Mails, die du selbst in den Spam verschoben hast, helfen der Routine ebenfalls, ähnliche E-Mails zu erkennen.

Nichts ändert sich, bis du es in der Aufgabe bestätigst oder im [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die E-Mail zuerst zu lesen: Sie bleibt ungelesen und nichts ändert sich. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Web nicht geladen. So erfährt der Absender nicht, dass die E-Mail geöffnet wurde.

Absender, über die du bereits entschieden hast, werden nicht erneut abgefragt. An einem Tag ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du über alle Absender entschieden hast, steht in der Aufgabe, dass sie abgeschlossen ist. Dort erscheint dann **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** werden einmal täglich die wenigen Newsletter-Beiträge ausgewählt, die deine Zeit wert sind. Sie erscheinen gemeinsam in einer Aufgabe. Zu jedem Beitrag steht in einer Zeile, warum er für dich relevant ist. Tippe darauf, um die E-Mail zu lesen, oder nutze **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, nie E-Mails von Personen, Quittungen oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Inhalte werden ebenfalls ausgelassen. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, mit einem Stern markierst oder ungelesen archivierst, sowie anhand von **Mehr davon** und **Weniger davon** bei den einzelnen Vorschlägen. Die ausgewählten Themen findest du auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst erkannt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du den Text änderst, läuft die Routine wie jede andere mit deinen Formulierungen.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt. Dazu zählen Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Zu jeder Person gibt es einen kurzen Gruß als Entwurf, und zwar dort, wo du normalerweise mit ihr sprichst, zum Beispiel im WhatsApp-Chat oder in deinem E-Mail-Thread, und in ihrer Sprache. Der Gruß wird erst verschickt, wenn du ihn sendest. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Google-Geburtstagsereignisse und der Geburtstagskalender, der jeden Morgen gelesen wird, auch wenn er nicht synchronisiert ist, sowie der Geburtstagskalender von Outlook), deinen Google-Kontakten auf einer selbst gehosteten Machine und einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn nirgends ein Geburtstag hinterlegt ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook zu lesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage der Freunde aus. Sie zeigt, wie viele Einträge gefunden wurden und welche Personen anhand von Vor- und Nachnamen mit Personen in deinem Graph übereinstimmen. Namen, die mehreren Personen zugeordnet werden könnten, werden ausgelassen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der jeweiligen Personenseite übernommen: der Geburtstag und das Facebook-Profilbild, wenn die Person noch kein Foto hat. Geburtstage und Bilder, die du dort einträgst, bleiben erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht von selbst erneut gelesen. Das geht über **Erneut importieren** in der Aufgabe. Der Browser muss bei Facebook angemeldet sein. Wenn das nicht der Fall ist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbstständig aus. The Machine meldet dich nie selbst an.

Freunde, die niemandem in deinem Graph zugeordnet werden können, werden mit einigen Namen gezählt. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie wird nie mit einer Work Fleet geteilt. Personen, deren Namen bereits bei jemandem in deinem Graph vorkommen oder die du dauerhaft gelöscht hast, werden ausgelassen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

Mit **Abos und Testphasen** werden einmal im Monat Quittungen, Rechnungen und Verlängerungshinweise gelesen und deine Abos in einer Aufgabe zusammengefasst. Angezeigt werden die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wird nichts gefunden, gibt es keine Aufgabe.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** wird die Kündigungsseite des Anbieters geöffnet oder ein Entwurf erstellt, in dem du um die Kündigung bittest. Er wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob innerhalb der nächsten 7 Tage eine Testphase endet oder eine Verlängerung ansteht. In dem Fall wird eine Aufgabe erstellt.

Wenn die Routine etwas auf der Website des Anbieters erledigen soll, zum Beispiel den Wechsel zu einem kostenlosen Tarif, bitte sie im Chat der Aufgabe darum. Deine Bitte gilt als Zustimmung: The Machine führt die Aktion in ihrem Browser aus. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung. Siehe [Ausführen](do-it.md).

Mit **In Kontakt bleiben** wirst du gelegentlich daran erinnert, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Grund dafür gibt. Auf der Karte kannst du aus einer kurzen Liste von Personen wählen, mit denen du über Monate hinweg regelmäßig selbst und in beide Richtungen schreibst. Tippe auf **Jemand anderes**, um über Name oder Adresse eine beliebige andere Person in deinem Graph zu finden. Mit der Eingabetaste fügst du den obersten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne jemanden mit ×.

Eine Erinnerung erscheint nur, wenn du schon deutlich länger als sonst nicht mit der Person gesprochen hast und es etwas Konkretes zu sagen gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Tag erneut und berücksichtigt die neuesten Nachrichten. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtenentwurf erstellt, und zwar dort, wo du normalerweise mit der Person sprichst, und in ihrer Sprache. Der Entwurf wird erst verschickt, wenn du ihn sendest. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Die Routine verschickt höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. Personen, mit denen du kürzlich gesprochen hast, werden nicht berücksichtigt. Mit **Nicht nötig** bei einer Erinnerung wird länger gewartet, bevor die Person erneut berücksichtigt wird. Bei jeder weiteren Auswahl wird die Wartezeit verlängert.

Die Routine löst nie eine Benachrichtigung aus und bleibt privat: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit (also auf Inhalten aus deinen Work-Konten oder einem Versprechen beziehungsweise Fakt zur Arbeit) und erstellt den Entwurf in einer Unterhaltung außerhalb der Arbeit, sofern es eine gibt.

Mit **Gebrauchte Fundstücke** wird eine Suche auf einer Gebrauchtwaren-Website beobachtet, zum Beispiel Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, ergänze Filter in eigenen Worten, etwa „unter 300, höchstens 30 km entfernt, nicht ‚als Ersatzteil‘“. Jede Suche ist eine eigene Routine. Füge die Routine für eine weitere Suche erneut hinzu.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach noch nicht gesehenen Inseraten. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Inserat, das diese Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand sowie anhand von Bewertungen, Rezensionen und Kontodauer den Verkäufer. Gute Angebote kommen gemeinsam in eine Aufgabe. Zu jedem gehören Foto, Titel, Preis und eine kurze Bewertung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, kommen neue Angebote oben hinzu, die Anzahl steigt und du erhältst erneut eine Benachrichtigung, weil gute Angebote schnell weg sind. Markierst du die Aufgabe als erledigt, beginnt das nächste Angebot eine neue Aufgabe. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine hält sich zurück und bleibt günstig: Pro Durchlauf wird die Suche einmal gelesen. Dabei werden höchstens 6 Inserate geöffnet, mit einer Pause zwischen den einzelnen Inseraten. Über alle deine Suchen hinweg werden höchstens 40 Inserate pro Tag geprüft. Bei jeder Prüfung wird deiner KI eine kurze Frage zu einem Foto gestellt. Beim ersten Durchlauf werden die neuesten Inserate geprüft und die übrigen als gesehen erfasst. Spätere Durchläufe zeigen nur neue Inserate.

Wenn die Website eine Anmeldung verlangt, eine Bot-Prüfung anzeigt oder das Auslesen blockiert, wird eine Aufgabe erstellt. Über **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut gelesen. The Machine meldet dich nie selbst an, löst keine Prüfungen für dich und kontaktiert, überbietet oder kauft nie für dich.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder Filter angeben. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus festlegen, zum Beispiel „alle 6 Stunden“.

Mit **Nachbestellungen** werden Bestellbestätigungen von Online-Shops in deinen E-Mails gelesen. Die Routine erkennt, was du regelmäßig nachkaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn ein Nachkauf wahrscheinlich ansteht, wird eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** wird [der Bezahlvorgang des Geschäfts](shop.md) mit demselben Artikel und derselben Menge geöffnet, sofern The Machine die Übereinstimmung bestätigen kann. Andernfalls wird die Produktseite des Artikels geöffnet. Prüfe die Angaben und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Ein einmaliger Kauf oder eine ungewöhnlich lange Pause führt deshalb zu keiner Aufgabe. Derzeit liest sie Bestellungen aus Shops, die Shopify verwenden. Deine KI liest nur neue Bestell-E-Mails dieser Shops und stellt pro Durchlauf eine kurze Frage. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

Mit **Punkte verbinden** werden einmal pro Woche deine aktuellen Threads nebeneinander gelesen. Dabei sucht die Routine nach Arbeit, die nur erkennbar wird, wenn separate Threads zusammen betrachtet werden. Zum Beispiel melden drei Kunden denselben Fehler und ein anderer Thread enthält die Lösung, oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die verknüpften Nachrichten und enthält einen Entwurf oder Plan. Arbeit und private Inhalte werden nie vermischt. Bei einem schwachen Zusammenhang, einem vergangenen Datum oder wenn eine Aufgabe das Thema bereits abdeckt, wird keine Aufgabe erstellt. Threads, die bereits einmal miteinander verknüpft wurden, werden nicht noch einmal zusammengeführt. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. So fallen pro Woche nur einige kurze Fragen an deine KI an. Mit **Jetzt ausführen** kannst du die Routine sofort starten. Mit **Ausprobieren** unter **Bearbeiten** siehst du, was sie erstellen würde, ohne dass Aufgaben erstellt werden.

Mit **Was hat sich geändert?** werden einmal pro Woche neue Nachrichten mit älteren verglichen, in deinen E-Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und mehr) und auch untereinander. Eine WhatsApp-Nachricht kann zum Beispiel ändern, was vor Monaten in einer E-Mail stand. Arbeit und private Inhalte werden nie miteinander verglichen. Die Routine ist noch nicht für alle verfügbar. Sie erscheint nur bei Machines, auf denen sie aktiviert wurde, unter Vorlagen.

Ein Feature, das du veröffentlicht hast, könnte den Einwand eines Käufers ausräumen. Eine Empfehlung könnte zu einem neuen Bedarf passen. Oder eine Entscheidung, die du erklärt hast, könnte auf einer Annahme beruhen, die nicht mehr zutrifft.

In einer Aufgabe steht klar, was sich im Vergleich wozu geändert hat, zum Beispiel „Acme sagt jetzt, dass der Export verfügbar ist. In der E-Mail vom März stand noch, dass er fehlte“ oder „deine WhatsApp-Nachricht vom März“. Dazu werden beide Nachrichten und ein Entwurf oder Vergleich angezeigt.

Nichts wird automatisch verschickt. Regelmäßige Rückfragen, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn ein weiteres Update eingeht. Die Routine prüft nur eine Auswahl und erstellt höchstens vier Aufgaben pro Woche. Daher kann sie einen Treffer übersehen. Mit **Stoppen** werden die Prüfungen beendet.

Mit **Entdeckungen** wird einmal pro Woche im Web nach Dingen gesucht, die deine Arbeit verändern könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Routine berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Interessen aus der Zusammenfassung. Dass nichts gefunden wird, kommt häufig vor. Dann gibt es keine Aufgabe.

Arbeit und private Inhalte werden getrennt betrachtet. Jeder Fund erscheint dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird innerhalb einer Woche nie zweimal nachgeschlagen und dieselbe Seite wird dir nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche beeinflussen. Bei zwei Funden zum selben Thema wird sie gestoppt. Mit **Ausführen** bei einem Fund werden nur Inhalte gelesen und Entwürfe erstellt. Eine Anmeldung oder das Versenden wartet auf deine Zustimmung.

Eine Suche übermittelt ausschließlich einfache englische Wörter, Wörter aus den Themen deiner Zusammenfassung sowie dieses oder nächstes Jahr, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach die Routine sucht. Sie läuft aber weiterhin mit eigenem Code und ändern nie, was eine Suche übermitteln darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gilt ein Limit für Suchanfragen und KI-Nutzung. Sobald es erreicht ist, wird der Durchlauf beendet.

Solange eine Routine aus einer Vorlage den Text der Vorlage verwendet, läuft sie mit eigenem Code und nicht über deinen KI-Tarif. (Spam aufräumen listet zuerst neue E-Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche E-Mails gibt. In Kontakt bleiben fragt nur nach den ein oder zwei Personen, die die Routine ausgewählt hat.) Sobald du den Text änderst, läuft sie wie jede andere Routine mit deinen Formulierungen.

Newsletter aufräumen und Spam aufräumen führen weiterhin zu derselben Aufgabe mit einer Auswahl pro E-Mail. Bei einer bearbeiteten Routine für Geburtstage wird ein Ergebnis und höchstens ein Entwurf erstellt, nicht je eine Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** kannst du den ursprünglichen Text wiederherstellen.

## Was eine Routine tut

Zum festgelegten Zeitpunkt liest deine Machine die benötigten Inhalte, zum Beispiel Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite Routinen an. Für jedes Ergebnis steht **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, deren Adressen sie in den gelesenen Inhalten oder einer Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine Adresse, die eigens dafür erstellt wurde, gelesene Inhalte zu übermitteln. Nur eine Vorlage kann E-Mails ändern, und auch dann nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine etwas veröffentlichen oder eine Nachricht senden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Durchlauf erhältst du den Entwurf als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name der Routine nennt ihr Thema und den Ort, an dem sie ausgeführt wird. Über **Von deiner Routine** darunter kannst du die Routine öffnen. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine nicht für dich posten kann, öffnet die Schaltfläche dort die entsprechende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, über das die Aktion ausgeführt wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Daher muss sie nie verschoben werden.

Ein Durchlauf kann deine aktivierten [Skills](skills.md) verwenden, passend zur Aufgabe der Routine. Nur passende Skills werden vollständig gelesen. Das Ergebnis führt sie unter **Verwendet:** auf. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb der Vorschläge. Ein langes Ergebnis wird zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen darauf kannst du es öffnen.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt. So kann die Routine angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für wiederkehrende Leseschritte erstellen, etwa dafür, welche E-Mails oder Änderungen in GitHub geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur aus, was wichtig ist, und formuliert es mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine die Inhalte selbst und korrigiert das Rezept. Du findest es im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Durchläufe nicht nachgeholt. Es läuft nur der neueste einmal. Jedes Datum wird genau einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn dein KI-Tarif nur noch wenig Nutzung erlaubt. Das gilt wie für alle Hintergrundaufgaben. Mit **Jetzt ausführen** wird die Routine sofort gestartet, noch vor den geplanten Durchläufen. Das Ergebnis wird auf der Karte angezeigt, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an dem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Zeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** legst du einen neuen Rhythmus in eigenen Worten fest, zum Beispiel „jeden Wochentag um 8 Uhr“. Bei beiden Optionen gibt es **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb des Fensters abbrechen.

Unter **Bearbeiten** kannst du mit **Ausprobieren** den neuen Text einmal ausführen und das Ergebnis dort ansehen. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Durchläufe gestoppt, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht nachgeholt. Mit **Stoppen** wird eine Routine dauerhaft beendet.

Es sind höchstens 20 Routinen möglich, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** verwendest oder in ihrem Chat schreibst und deine Anmerkung für alle Durchläufe gilt, etwa „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Sie zeigt, was sich im Text der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Bei einer Korrektur, die nur diesen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in eigenen Worten, was eine Routine tun soll. Deine Machine findet den Rest heraus.

Für fortgeschrittene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dafür im Menü ⋯ **Erweitert: Skriptschritte** aus. **Bearbeiten** wird nur angezeigt, wenn für eine Routine bereits Skriptschritte vorhanden sind. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, in seinem Ordner (oder, wenn dieser leer ist, in deinem Home-Ordner) und höchstens für die angegebene Anzahl Sekunden. Die Ausgabe wird an den Durchlauf zur Verarbeitung weitergegeben. Wenn kein weiterer Text angegeben ist, wird die Ausgabe als Ergebnis verwendet.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite fehlt. Wenn sie etwas davon feststellt, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Sobald die Einrichtung wieder funktioniert, laufen automatische Durchläufe weiter. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Zeitüberschreitungen im Browser und **Nichts Neues** führen nicht dazu, dass eine Routine pausiert wird. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Durchläufen.

Mit **Prüfung** wird das Ergebnis nach dem Durchlauf als Eingabe übernommen. Wird die Prüfung mit einem Fehler beendet, zeigt der Durchlauf **Hat nicht geklappt** und die Meldung der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Die Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt und darauf hingewiesen. Es wird trotzdem nichts gesendet oder gespeichert. Da eine Routine nichts sendet, sollten Skriptschritte nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder Inhalte gelesen hat, die von einem Skript gesammelt wurden, werden sie als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Job nicht noch einmal angeboten. Wenn ein Job dich an etwas erinnert hat, wird er stattdessen auf der Seite Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine ändern. Mit **Erneut ausführen** wird der Job mit dem aktuellen Text sofort erneut ausgeführt. So kannst du zum Beispiel nach einem ruhigen Wochenende neuere Ergebnisse sehen. Die Routine liest nur. Sie wird pro Tippen einmal ausgeführt, und das neue Ergebnis ersetzt das alte.

Gleichzeitig warten höchstens drei Vorschläge. Nach einer Woche mit erfolgreichen Durchläufen fragt die Routine **Den alten OpenClaw-Job ausschalten?** Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst den Job in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinen Aktivitäten

Deine Machine erkennt auch Arbeiten, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routinen vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- Dieselbe Anfrage wird mindestens dreimal hintereinander gestellt, zum Beispiel „Fasse jeden Montag die offenen Support-Tickets zusammen“.
- Eine E-Mail, die du regelmäßig sendest, zum Beispiel ein wöchentlicher Bericht an dein Team.
- Newsletter und Update-E-Mails, die jede Woche eingehen.
- Ein geschäftiger Slack-Channel, in den andere jede Woche schreiben.
- E-Mails, die du einzeln immer an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereins-E-Mails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung für diese Person erspart das Weiterleiten.
- Dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag nennt, was die Routine erkannt hat, etwa „4-mal hintereinander angefragt“ oder „6 E-Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Zusammenfassung aus Support oder Entwicklung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung der Newsletter, die du erhältst.

Vorgeschlagen wird nur, was auf dich zugeschnitten und klar nützlich ist: eine Nachrichtenübersicht nur zu deinen eigenen Newslettern, nie eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche, ohne Benachrichtigung. Mit **Nein danke** wird dieser Vorschlag nicht noch einmal angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem sie gesendet wurden. Daher werden Arbeit und private Inhalte nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu erledigen. Eine Routine erledigt Arbeit selbstständig auf deiner Machine und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „Sag mir jeden Freitag, welche Deals ins Stocken geraten sind“.
