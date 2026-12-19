---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 71506a80bed96b89
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktag morgens die Mails auflisten, auf die ich noch antworten muss“. Klicke dann auf **Hinzufügen**.

Ohne Zeitangabe läuft sie um 8:00 Uhr. Es gilt die Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du das Ergebnis, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Danach schaltet **Hinzufügen** die Routine ein, **Ändern** probiert andere Formulierungen oder einen neuen Namen aus und **Abbrechen** verwirft sie.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann das Ereignis, setze ein Komma und ergänze, was getan werden soll: „immer wenn ein Kunde einen Fehler meldet, in GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ fügst du eine Bedingung hinzu: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in mein Sheet eintragen“.

Der Testlauf heißt **Anhand des Verlaufs testen**. Dabei werden die Nachrichten der letzten 14 Tage aufgelistet, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die neuesten paar Hundert Nachrichten geprüft. Die Routine zeigt an, wie weit zurück das reicht. Wenn deine Nachrichten erst später beginnen, zum Beispiel bei einem neu verbundenen Postfach, zeigt sie an, ab wann. Über **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine dann tatsächlich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was sie gelesen und ausgelassen hat. Dabei wird nichts gesendet oder gespeichert. **Probier es beim nächsten aus** nimmt eine weitere Nachricht.

Um auf diese Weise einen Skill auszuführen, wähle ihn unter „Learning“ > „Skills“ mit **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, sofern deine Formulierung keinen Dienst nennt, etwa „auf Slack“ oder „per Mail“, oder auf Termine verweist, etwa „eine Termineinladung“. Nenne eine Adresse oder Domain, zum Beispiel „alle von acme.com“, um nur diese zu überwachen. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Sie läuft nie für importierte Verläufe, für Inhalte, die beim erstmaligen Verbinden eines Kontos importiert werden, für deine eigenen Nachrichten oder für Inhalte, die The Machine erstellt hat, etwa den Entwurf einer Routine.

Jeder Durchlauf bleibt im Bereich der Nachrichten, durch die er gestartet wurde: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine als Aufgabe auf dich.

Zuerst kommen einfache Prüfungen: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Beurteilung erfordert, zum Beispiel „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Es tut das stapelweise und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in derselben Unterhaltung starten einen Durchlauf. Eine Unterhaltung, die bereits einen gestartet hat, startet 12 Stunden lang keinen weiteren. Eine Slack-Direktnachricht zählt als eine Unterhaltung, ein Channel nach seinen Threads. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, die das kleine Modell liest. Ein noch laufender Durchlauf nimmt neue Nachrichten mit auf.

Auf der Karte steht, wie viele Durchläufe pro Tag gestartet werden: bis zu 50, es sei denn, du wählst eine andere Zahl. Unter **Zeitpunkt ändern** kannst du „Durchläufe pro Tag“ auf 20, 50, 100 oder „Unbegrenzt“ setzen. Sind alle Durchläufe des Tages aufgebraucht, steht auf der Karte „Heute pausiert“ und wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, läuft die Routine sofort wieder.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem hat jede Routine ihr eigenes tägliches Nutzungslimit. Ist das aufgebraucht, wird sie bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung wie „immer wenn …“. **Pausieren** hält die Routine an. Nach **Fortsetzen** startet sie wieder mit den Nachrichten, die danach eingehen.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ schaltet **Hinzufügen** eine fertige Routine ein. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. „Spam aufräumen“ läuft jede Stunde, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“ und „Entdeckungen“ einmal pro Woche und „Abos und Testphasen“ einmal pro Monat. Auf der Karte steht wie bei jeder Routine ihre Formulierung. Mit **Bearbeiten** kannst du die Formulierung oder den Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ ausgeschaltet ist, erscheint über deinen Aufgaben eine Zeile mit der Anzahl und der Beschreibung dessen, was die Routine tun würde. Das passiert ab 25 Newslettern von mindestens 5 Absendern pro Woche. Dort gibt es die Optionen **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. **Einschalten** fügt die Routine so hinzu wie **Hinzufügen** hier. Bei **Nein danke** wird sie nicht noch einmal angeboten. Auch eine Vorlage, die du früher schon hattest, wird nicht erneut angeboten.

**Newsletter aufräumen** erstellt pro Bereich, also Arbeit und Privat, eine Aufgabe mit den Newslettern des letzten Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** wählen. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet oder, wenn das Senden aktiviert ist, eine Abmelde-Mail von deiner Adresse aus. Andernfalls meldet The Machine dich über die Seite der Mailingliste im eigenen Browser ab. Falls du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, zeigt die Zeile den Grund und die Option **Abmeldeseite öffnen**.

Möchtest du keine Aufgaben zu einer Mailingliste, ihre Mails aber behalten? Schreib im Chat zu einer ihrer Nachrichten: „Diese Liste soll keine Aufgaben erstellen“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt und melden dich niemals von der Gruppe ab. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt pro Bereich eine Aufgabe mit Mails unbekannter Absender, die nach Spam aussehen. Bei jeder Mail kannst du **Spam** oder **Kein Spam** wählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, daher ist Spam meistens schon da, bevor du dazu kommst. Solange die Aufgabe offen ist, werden neue Spam-Mails hinzugefügt.

Ein schreibgeschützt verbundenes Gmail-Konto, wie auf einer gehosteten Machine, kann Mails nicht in den Spam verschieben. Dort öffnet **Spam** einen Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden dem Verfasser zugeordnet, niemals der Gruppe.

Bei einem Absender, für den du **Kein Spam** gewählt hast, wirst du in diesem Postfach nicht erneut gefragt. Wenn eine Mail eines Absenders, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder im Postfach landet, erscheint sie auf der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist dann bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

**Spam** verschiebt nur diese E-Mail, nicht den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine ebenfalls dabei, ähnliche Mails zu erkennen.

Erst wenn du die Auswahl in der Aufgabe bestätigst oder im [Talk](talk-live.md) zustimmst, ändert sich etwas. Tippe auf einen Absender, um die E-Mail zuerst zu lesen. Sie bleibt ungelesen und nichts ändert sich. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen. So kann der Absender nicht sehen, dass du die Mail geöffnet hast.

Zu Absendern, für die du dich entschieden hast, wirst du nicht erneut gefragt. Wenn es an einem Tag keine Newsletter oder Spam-Mails gibt, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du dich für alle Absender entschieden hast, zeigt die Aufgabe an, dass sie erledigt ist. Darauf erscheint **Als erledigt markieren**.

**Tägliche Zusammenfassung** wählt einmal am Tag die wenigen Newsletter-Beiträge aus, die deine Zeit wert sind, und sammelt sie in einer Aufgabe. Zu jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die E-Mail zu lesen, oder wähle **In deiner Mail öffnen**. Es werden nur Newsletter berücksichtigt, niemals Mails von Personen, Quittungen oder Absendern, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt aus den Inhalten, die du öffnest, markierst oder ungelesen archivierst, sowie über **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Die ausgewählten Themen stehen auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst erkannt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur den Absender, den Betreff und den Anfang jedes neuen Newsletters. Sie stellt deiner KI dazu eine kurze Frage, mit einem Tageslimit, damit es günstig bleibt. Unter **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierung änderst, läuft sie wie jede andere Routine mit deiner Formulierung.

**Geburtstage** erstellt eine Aufgabe für jeden engen Kontakt, der heute Geburtstag hat. Dazu zählen Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Für jede Person gibt es einen kurzen Grußentwurf in dem Chat, in dem ihr üblicherweise schreibt, etwa im WhatsApp-Chat oder in eurem E-Mail-Thread, und zwar in der Sprache der Person. Der Gruß wird nur gesendet, wenn du ihn abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Die Geburtstage stammen aus deinen Kalendern: aus Geburtstagsereignissen und dem Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie aus dem Geburtstagskalender von Outlook. Sie stammen außerdem aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens „Birthday“ bei einer Person im Graph. Wenn dort noch kein Geburtstag eingetragen ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

Mit **Geburtstage aus Facebook importieren** kannst du, sobald „Geburtstage“ eingeschaltet ist, eine Aufgabe erstellen, die die Geburtstagsseite von Facebook ausliest. Tippe auf **Importieren**. The Machine öffnet die Seite im eigenen Browser, scrollt, bis alle Monate geladen sind, und liest den Namen und Geburtstag jeder Freundin und jedes Freundes aus. Es zeigt an, wie viele Einträge gefunden wurden und wer anhand von Vor- und Nachnamen Personen in deinem Graph zugeordnet werden konnte. Ein Name, der mehreren Personen gehört, wird übersprungen und aufgelistet.

Nur mit **Speichern** werden die Einträge übernommen, und zwar auf der Seite der jeweiligen Person: der Geburtstag und, falls die Person noch kein Foto hat, ihr Facebook-Profilbild. Ein Geburtstag oder Bild, das du dort einträgst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Seite wird nicht automatisch erneut ausgelesen. Das geht über **Erneut importieren** auf der Aufgabe. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe auf der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbst aus. The Machine meldet dich niemals an.

Freundinnen und Freunde, die niemand in deinem Graph sind, werden gezählt und mit einigen Namen aufgeführt. Mit **… als persönliche Kontakte hinzufügen** fügst du sie alle auf einmal hinzu, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie werden niemals mit einer Work Fleet geteilt. Personen, deren Namen bereits jemand in deinem Graph hat oder die du dauerhaft gelöscht hast, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du selbst schreibst.

Mit **Rückgängig** auf der Aufgabe entfernst du genau diese Personen wieder, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal pro Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen und sammelt deine Abos in einer Aufgabe. Zu jedem Abo stehen die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht erneut gefragt, es sei denn, der Preis ändert sich. **Kündigen** zeigt die Kündigungsseite des Anbieters oder einen Entwurf mit der Bitte um Kündigung. Dieser wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen wird täglich geprüft. Wenn eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird, erstellt die Routine eine Aufgabe.

Wenn die Kündigung auf der Website erledigt werden soll, zum Beispiel durch den Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es im Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

**In Kontakt bleiben** erinnert dich von Zeit zu Zeit daran, dich bei einem engen Kontakt zu melden, aber nur, wenn es einen echten Grund gibt. Auf der Karte wählst du aus einer kurzen Liste aus, mit wem die Routine arbeiten soll. Die Liste enthält Personen, denen du über mehrere Monate selbst schreibst und die dir ebenfalls schreiben. Tippe auf **Jemand anderes**, um über Name oder Adresse weitere Personen in deinem Graph zu finden. Mit der Eingabetaste fügst du den besten Treffer hinzu. Mit Esc schließt du die Liste. Arbeitskontakte und Kolleginnen oder Kollegen werden nicht angezeigt. Entferne Personen mit ×.

Eine Erinnerung kommt nur, wenn du viel länger als üblich nicht mit der Person gesprochen hast und es etwas Konkretes zu sagen gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Datum erneut die neuesten Nachrichten. Es wird eine Aufgabe mit dem Grund und einem kurzen Entwurf erstellt, und zwar in dem Chat, in dem ihr üblicherweise schreibt, und in der Sprache der Person. Der Entwurf wird nur gesendet, wenn du ihn abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und höchstens eine pro Person und Monat. Bei Personen, mit denen du dich kürzlich unterhalten hast, gibt es keine Erinnerung. Mit **Nicht nötig** lässt du die Routine bei dieser Person länger warten. Jedes Mal wartet sie dann noch länger.

Die Routine löst nie eine Benachrichtigung aus und bleibt im Bereich Personal. Sie wird niemals mit einer Work Fleet geteilt, verwendet keine beruflichen Inhalte, also nichts aus deinen Work-Konten oder berufliche Versprechen und Fakten, und erstellt den Entwurf außerhalb der Arbeit, falls ihr dort eine Unterhaltung habt.

**Gebrauchte Fundstücke** überwacht eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, ergänze Filter in eigenen Worten, zum Beispiel „unter 300, innerhalb von 30 km, kein ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter besteht, wird geöffnet. Deine KI beurteilt anhand von Foto und Beschreibung den Zustand und anhand von Bewertungen, Bewertungspunkten und Kontodauer den Verkäufer. Gute Angebote kommen in eine Aufgabe. Jedes Angebot enthält Foto, Titel, Preis und ein kurzes Urteil. Tippe darauf, um das Angebot im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden oben neue Fundstücke hinzugefügt, die Anzahl steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück eine neue Aufgabe startet. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine arbeitet sparsam und höflich: pro Durchlauf wird die Suche einmal ausgelesen, höchstens 6 Angebote werden mit einer Pause dazwischen geöffnet und insgesamt werden über alle deine Suchen höchstens 40 Angebote pro Tag geprüft. Jede Prüfung ist eine kurze Frage an deine KI mit einem Foto. Beim ersten Durchlauf werden die neuesten Angebote geprüft und die übrigen als bereits gesehen erfasst. Spätere Durchläufe zeigen daher nur Neues.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, weist eine Aufgabe darauf hin. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich selbst an oder löse dort die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet sich niemals für dich an, löst keine Prüfungen und kontaktiert, überbietet oder kauft niemals bei Verkäufern.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder Filter eingeben. Über **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Onlineshops in deinen Mails und erkennt, welche Produkte du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn der nächste Kauf wahrscheinlich fällig ist, erstellt die Routine eine Aufgabe mit dem Produkt, dem Shop, dem letzten Preis und dem letzten Kaufdatum.

Mit **Im Geschäft zur Kasse gehen** öffnest du den [Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Anzahl, wenn The Machine die Übereinstimmung bestätigen kann. Falls nicht, öffnet sie dort die Produktseite. Prüfen und bezahlen musst du auf der Website des Shops. The Machine kauft niemals etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Produkts in gleichmäßigem Abstand. Ein einmaliger Kauf oder ein ungewöhnlich langer Abstand erstellt daher keine Aufgabe. Im Moment liest sie nur Shops, die Shopify nutzen. Deine KI liest pro Durchlauf in einer kurzen Frage nur neue Bestellmails dieser Shops. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du das Produkt erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine letzten Threads nebeneinander und sucht nach Arbeit, die erst sichtbar wird, wenn man mehrere Threads zusammennimmt. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung. Oder ein Familiendatum fällt auf denselben Tag wie eine Buchung.

Die Routine erstellt höchstens vier Aufgaben pro Woche. Jede zitiert die zusammengeführten Nachrichten und enthält einen fertigen Entwurf oder Plan. Arbeit und Personal werden niemals vermischt. Bei einem schwachen Zusammenhang, einem Datum in der Vergangenheit oder einem Thema, das bereits eine Aufgabe abdeckt, wird keine Aufgabe erstellt. Threads, die sie bereits einmal zusammengeführt hat, werden nicht erneut zusammengeführt. Wenn in einer Woche nichts Eindeutiges gefunden wird, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. Eine Woche kostet deine KI daher nur einige kurze Fragen. **Jetzt ausführen** startet die Routine sofort. **Ausprobieren** unter **Bearbeiten** zeigt, was sie erstellen würde, ohne Aufgaben anzulegen.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die dein Vorgehen ändern könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Grundlage sind deine Projekte, tagelang offene Aufgaben, Erkenntnisse über dich und deine Interessen aus der Zusammenfassung. Oft wird nichts gefunden, dann gibt es auch keine Aufgabe.

Arbeit und Personal werden getrennt betrachtet. Jeder Fund wird dort als unauffällige Aufgabe mit einer kurzen Erklärung und Links zu den Quellen angezeigt. Die Routine sucht innerhalb einer Woche nie zweimal nach demselben Thema und zeigt dir dieselbe Seite nicht zweimal. Mit **Nicht nötig** und einer Begründung kannst du die Ergebnisse beeinflussen. Zwei Aufgaben zum selben Thema verhindern weitere Ergebnisse dazu. **Ausführen** bei einem Fund liest nur und erstellt Entwürfe. Für Anmeldungen oder Nachrichten wartet die Routine auf deine Zustimmung.

An die Suche werden nur einfache englische Wörter gesendet, Wörter aus den Themen deiner Zusammenfassung und dieses oder nächstes Jahr, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach die Routine sucht. Sie läuft aber weiterhin mit eigenem Code. Die Formulierungen ändern niemals, was eine Suche senden darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Jeder Durchlauf hat ein Limit für Suchen und KI-Nutzung und wird beendet, sobald das Limit erreicht ist.

Solange eine Routinenvorlage ihre ursprüngliche Formulierung behält, läuft sie mit eigenem Code und ohne deinen KI-Tarif. „Spam aufräumen“ listet zuerst neue Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es welche gibt. „In Kontakt bleiben“ fragt nur zu den ein oder zwei ausgewählten Personen nach. Ein neuer Name ändert daran nichts. Sobald du die Formulierung änderst, läuft die Routine wie jede andere mit deiner Formulierung.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl pro Mail. Eine bearbeitete Routine „Geburtstage“ zeigt ihr Ergebnis und höchstens einen Entwurf, nicht für jede Person eine eigene Aufgabe. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprüngliche Formulierung wieder her.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Termine und den Graph, und stellt das Ergebnis auf der Seite „Routinen“ bereit. Jedes Ergebnis ist **Bereit**, **Nichts Neues** mit einer Begründung oder **Hat nicht geklappt** mit einer Begründung. Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen und niemals als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten oder veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder über eine Suche gefunden haben, einfache Seitenadressen und bekannte Websites. Sie öffnen niemals eine Adresse, die erstellt wurde, um gelesene Inhalte zu übermitteln. Nur eine Vorlage ändert Mails, und auch das nur, wenn du es in der zugehörigen Aufgabe bestätigst.

Wenn die Aufgabe einer Routine mit einem Beitrag oder einer Nachricht endet, erledigt sie alle Schritte bis dahin und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Durchlauf erhältst du ihn als Aufgabe zur Freigabe. Ein Testlauf zeigt ihn nur an.

Der Name nennt das Thema und den Zielort. Unter dem Namen öffnet **Aus deiner Routine** die Routine. Der Button benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du kannst ihn über das Ergebnis veröffentlichen. Wenn The Machine das nicht für dich erledigen kann, öffnet der Button dort die passende Seite.

Die Aufgabe wird im Bereich des Kontos angelegt, von dem aus etwas gesendet werden soll, zum Beispiel unter Work für das X-Konto deines Unternehmens. Sie muss daher nie verschoben werden.

Ein Durchlauf kann deinen eingeschalteten [Skills](skills.md) folgen. Welche Skills ausgewählt werden, richtet sich nach der Aufgabe der Routine. Nur passende Skills werden vollständig gelesen. Das Ergebnis führt sie unter **Verwendet:** auf. Ein Skill veranlasst eine Routine niemals dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb der Vorschläge. Ein langes Ergebnis wird als kurze Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau öffnest du es.

Jeder Durchlauf kennt das letzte Ergebnis und kann dir sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für immer gleiche Leseaufgaben schreiben, zum Beispiel, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbst und behebt den Fehler. Das Rezept erscheint im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste läuft einmal. Jedes Datum wird nur einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn dein KI-Tarif nur noch wenig Nutzung zulässt, genau wie andere Hintergrundaufgaben. Mit **Jetzt ausführen** startet die Routine sofort und vor geplanten Durchläufen. Das Ergebnis erscheint auf der Karte, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an dem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe ändern. Wann sie läuft und ihre bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du in eigenen Worten einen neuen Rhythmus festlegen, zum Beispiel „jeden Werktag um 8 Uhr“. Beide Optionen bieten **Speichern** und **Abbrechen**. Am Computer brichst du die Änderung auch mit Esc oder einem Klick außerhalb ab.

Unter **Bearbeiten** führt **Ausprobieren** die neue Formulierung einmal aus und zeigt das Ergebnis dort an. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** hältst du die Routine an, bis du auf ihrer Karte **Fortsetzen** wählst. Pausierte Routinen stehen unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht nachgeholt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen angelegt werden, einschließlich pausierter Routinen. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe einer Routine **Änderungen anfragen** verwendest oder in ihrem Chat schreibst und deine Anmerkung für jeden Durchlauf gelten soll, zum Beispiel „nie Emojis verwenden“, wird auf der Aufgabe und im Chat unter der Antwort **Auch die Routine ändern** angeboten. Die Routine zeigt, was an ihrer Formulierung geändert wird. Sie wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt alles unverändert. Für eine Änderung, die nur diesen Entwurf betrifft, wird die Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe einfach in eigenen Worten, was eine Routine tun soll. Deine Machine findet den Rest heraus.

Für fortgeschrittene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dafür im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** zeigt die Schritte erst an, wenn es welche gibt. **Daten holen** führt zuerst einen Befehl in dessen Ordner aus. Ist kein Ordner angegeben, wird dein Benutzerordner verwendet. Der Befehl läuft höchstens so lange, wie es die angegebene Zeit in Sekunden erlaubt. Die Ausgabe wird an den Durchlauf weitergegeben. Ohne weitere Formulierung wird die Ausgabe selbst zum Ergebnis.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill ausgeschaltet oder ein Befehl oder Ordner nicht vorhanden oder nicht zugänglich ist oder ob eine Suchseite fehlt. Falls ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Durchläufen.

**Prüfung** erhält nach dem Durchlauf dessen Ergebnis als Eingabe. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** zusammen mit der Ausgabe der Prüfung an. Wenn ein Befehl unter „Daten holen“ fehlschlägt, wird das genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur in deinem Dashboard eingerichtet. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt und darauf hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas, Skriptschritte sollten daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Jobs werden unter **Vorgeschlagen** als Routinen angeboten. Jeder Job wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Korrekturen am Job bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder die von einem Skript gesammelten Inhalte gelesen hat, wird es als „Daten holen“ übernommen. **Hinzufügen** erstellt daraus eine Routine. Mit **Nein danke** wird der Job nie wieder vorgeschlagen. Wenn dich ein Job an eine Aufgabe erinnert hat, wird er stattdessen unter „Aufgaben“ als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine anpassen. Mit **Erneut ausführen** wird der Job jetzt mit der aktuellen Formulierung ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Er liest nur, wird pro Tippen einmal ausgeführt und ersetzt das alte Ergebnis durch das neue.

Es können höchstens drei Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?** Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinem Verhalten

Deine Machine erkennt auch regelmäßige Arbeit und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie sucht nach Folgendem:

- derselbe Auftrag mindestens dreimal hintereinander, zum Beispiel jeden Montag „offene Support-Tickets zusammenfassen“;
- eine regelmäßig gesendete Mail, zum Beispiel ein wöchentlicher Bericht an dein Team;
- Newsletter und Update-Mails, die jede Woche wieder eingehen;
- ein aktiver Slack-Channel, in dem andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Freigabe für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk etwa an eine Team-Zusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklungszusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die spezifisch für dich und eindeutig nützlich sind. Eine News-Zusammenfassung basiert nur auf deinen eigenen Newslettern, nie auf allgemeinen Nachrichten. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Benachrichtigungen gibt es nicht. Mit **Nein danke** wird ein Vorschlag nie wieder angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem sie gesendet wurden. Work und Personal werden nicht vermischt. Alles bleibt auf deiner Machine. Wenn du regelmäßig dieselbe Aufgabe schließt, wird sie stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine erledigt Arbeit selbst und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals ins Stocken geraten sind“.
