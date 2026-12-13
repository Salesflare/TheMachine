---
title: Routinen
area: cards
summary: Arbeit, die deine Machine regelmäßig selbst erledigt, zum Beispiel eine Zusammenfassung deiner offenen Deals am Montag. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 536b45578efd6bea
---
## Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was die Routine wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft die Routine um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf bekommt die Routine einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine speicherst. Dabei wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft die Routine danach regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Vorlagen

Unter **Vorlagen** am Ende der Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. **Spam aufräumen** läuft jede Stunde, **Gebrauchte Fundstücke** alle 3 Stunden, **Punkte verbinden** und **Entdeckungen** einmal pro Woche und **Abos und Testphasen** einmal im Monat. Auf der Karte stehen wie bei jeder Routine ihre Formulierungen. Mit **Bearbeiten** kannst du sie oder ihren Namen ändern.

Wenn viele Newsletter eingehen und **Newsletter aufräumen** deaktiviert ist, erscheint über deinen Aufgaben eine Zeile. Das passiert bei mindestens 25 Newslettern von mindestens 5 Absendern innerhalb einer Woche. Die Zeile zeigt, wie viele Newsletter eingegangen sind und was die Routine damit machen würde. Dazu gibt es **Einschalten** und **Nein danke**.

**Spam aufräumen** wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails von Hand in den Spam verschoben hast. **Einschalten** fügt die Routine hinzu, wie es **Hinzufügen** hier tut. Mit **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du schon einmal hattest, wird nie wieder angeboten.

**Newsletter aufräumen** erstellt pro Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des vergangenen Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden nutzt die Routine den Ein-Klick-Link des Newsletters oder, wenn der Versand aktiviert ist, eine Abmelde-Mail von deiner Adresse. Andernfalls meldet sich The Machine auf der Website des Newsletters in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, liegt das bei dir. Die Zeile erklärt den Grund und enthält **Abmeldeseite öffnen**.

Du möchtest keine Aufgaben aus einer bestimmten Mailingliste, aber ihre Mails behalten? Schreib im Chat zu einer Mail aus der Liste: „Aus dieser Liste muss nichts zu einer Aufgabe werden.“

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt pro Bereich eine Aufgabe mit Mails unbekannter Absender, die wie Spam aussehen. Du kannst für jede Mail **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam normalerweise erfasst ist, bevor du dazu kommst. Solange die Aufgabe offen ist, werden neue Spam-Mails derselben Aufgabe hinzugefügt.

Wenn Gmail schreibgeschützt verbunden ist, wie bei einer gehosteten Machine, kann die Routine Mails nicht in den Spam verschieben. In diesem Fall führt **Spam** zu einem Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird bei der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in diesem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden dem Namen der schreibenden Person zugeordnet, niemals der Gruppe.

Für einen Absender, bei dem du **Kein Spam** ausgewählt hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach eingeht, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist dann bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

**Spam** verschiebt nur diese Mail, nicht den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine außerdem dabei, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du die Auswahl in der Aufgabe bestätigst oder im [Chat](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die Mail zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam-Mails werden Bilder aus dem Web nicht geladen. So erfährt der Absender nicht, dass du die Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam-Mails eingehen, wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du für alle Absender entschieden hast, wird die Aufgabe als abgeschlossen angezeigt und enthält **Als erledigt markieren**.

**Tägliche Zusammenfassung** wählt einmal täglich in einer Aufgabe die wenigen Newsletter-Beiträge aus, die deine Zeit wert sind. Zu jedem Beitrag steht in einem Satz, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder nutze **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, keine Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts besonders auffällt, wird keine Aufgabe erstellt.

Die Routine lernt aus den Mails, die du öffnest, markierst oder ungelesen archivierst, und aus **Mehr davon** und **Weniger davon** bei jedem Vorschlag. Die Themen, nach denen sie sucht, findest du auf der Routinenkarte unter **Mehr zu** und **Weniger zu**. Mit × entfernst du ein Thema oder du fügst eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Sie sendet nie eine Benachrichtigung.

Die Routine liest nur den Absender, den Betreff und den Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage pro Tag, bis zu einem täglichen Limit. So bleiben die Kosten niedrig. Mit **Zeitpunkt ändern** stellst du die Uhrzeit ein. Sobald du die Formulierungen änderst, läuft sie wie jede andere Routine mit deinen Formulierungen.

**Geburtstage** erstellt für jeden engen Kontakt eine Aufgabe, wenn der Geburtstag auf den heutigen Tag fällt. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Zu jedem Kontakt gibt es einen kurzen Grußentwurf in der Sprache der Person, den die Routine dort erstellt, wo du normalerweise mit ihr schreibst, zum Beispiel in ihrem WhatsApp-Chat oder in deinem E-Mail-Verlauf. Der Gruß wird nur gesendet, wenn du ihn abschickst. Wenn niemand Geburtstag hat, wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Geburtstagsereignisse von Google und dem Kalender „Geburtstage“, der jeden Morgen gelesen wird, auch wenn er nicht synchronisiert ist, sowie dem Geburtstagskalender von Outlook), deinen Google-Kontakten auf einer selbst gehosteten Machine und einem Datumsfeld namens Birthday bei einer Person im Graph. Wenn nirgendwo ein Geburtstag gespeichert ist, wird als Ergebnis **Noch keine Geburtstagsinfos** angezeigt und erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald **Geburtstage** aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Sie zeigt, wie viele Geburtstage sie gefunden hat und bei wem sie Personen in deinem Graph anhand des Vor- und Nachnamens zuordnen konnte. Namen, die mehr als eine Person hat, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten auf der Seite der jeweiligen Person gespeichert: der Geburtstag und, falls noch kein Foto vorhanden ist, das Profilbild von Facebook. Ein Geburtstag oder Bild, das du dort eingetragen hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Routine liest die Seite nicht automatisch erneut aus. Das geht über **Erneut importieren** in der Aufgabe. Der Browser muss bei Facebook angemeldet sein. Falls du noch nicht angemeldet bist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite selbst aus. The Machine meldet dich nie an.

Freunde, die niemand in deinem Graph kennt, werden gezählt und mit einigen Namen aufgeführt. Mit **… als private Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern: jeweils mit Name und Geburtstag. Sie werden nie mit einer Work Fleet geteilt. Personen, deren Namen schon jemand in deinem Graph hat, sowie Personen, die du endgültig gelöscht hast, werden übersprungen. Geburtstagsbenachrichtigungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe entfernst du genau diese Personen wieder, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen und fasst deine Abos in einer Aufgabe zusammen. Angezeigt werden die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem Abo, das du behältst, wirst du nicht erneut gefragt, außer der Preis ändert sich. Mit **Kündigen** erhältst du entweder den Link zur Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Dieser wird nur gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob eine Testphase oder Verlängerung innerhalb der nächsten 7 Tage abgerechnet wird. In dem Fall erstellt sie eine Aufgabe.

Damit die Routine etwas auf der Website erledigt, zum Beispiel zu einem kostenlosen Tarif wechselt, bitte sie im Chat der Aufgabe darum. Deine Bitte gilt als Zustimmung. The Machine erledigt es in ihrem Browser. Alles, was über deine Bitte hinausgeht, wartet auf deine Bestätigung (siehe [Ausführen](do-it.md)).

**In Kontakt bleiben** erinnert dich von Zeit zu Zeit daran, dich bei jemandem zu melden, der dir nahesteht, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste auswählen, mit welchen Personen du über Monate hinweg regelmäßig selbst in beide Richtungen schreibst. Tippe auf **Jemand anderes**, um über den Namen oder die Adresse nach einer anderen Person in deinem Graph zu suchen. Mit Enter fügst du den besten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kolleginnen oder Kollegen werden dort nicht angezeigt. Mit × entfernst du jemanden.

Eine Erinnerung kommt nur, wenn du dich viel länger als sonst nicht gemeldet hast und es einen konkreten Anlass gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine die Sache kurz nach diesem Tag erneut und berücksichtigt dabei die neuesten Nachrichten. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtentwurf in der Sprache der Person erstellt, dort, wo du normalerweise mit ihr schreibst. Die Nachricht wird nur gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. Bei Personen, mit denen du dich erst kürzlich ausgetauscht hast, gibt es keine Erinnerung. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine bei dieser Person länger. Bei jeder weiteren Auswahl wartet sie noch länger.

Die Routine sendet nie eine Benachrichtigung und bleibt privat. Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit (also auf dem, was in deinen Work-Konten eingegangen ist, oder auf einem Versprechen oder Fakt zu deiner Arbeit) und erstellt den Entwurf außerhalb der Arbeit, wenn du dafür eine Unterhaltung hast.

**Gebrauchte Fundstücke** überwacht eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten ergänzen, zum Beispiel „unter 300, höchstens 30 km entfernt, kein ‚Ersatzteilspender‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche fügst du sie also erneut hinzu.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das die Filter erfüllt, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand und anhand der Bewertungen, der Bewertungspunktzahl und des Alters des Kontos den Verkäufer. Die guten Angebote kommen in eine Aufgabe. Zu jedem gehören Foto, Titel, Preis und eine kurze Einschätzung. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl wird erhöht und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Wenn du die Aufgabe als erledigt markierst, kommt das nächste Fundstück in eine neue Aufgabe. Ein Durchlauf ohne gute Angebote ändert nichts.

Die Routine geht sparsam und höflich vor: Sie liest die Suche einmal pro Durchlauf, öffnet höchstens 6 Angebote pro Durchlauf mit einer Pause dazwischen und prüft höchstens 40 Angebote pro Tag über alle deine Suchen hinweg. Jede Prüfung ist eine kurze Frage an deine KI mit einem Foto. Beim ersten Durchlauf prüft die Routine die neuesten Angebote und markiert die übrigen als gesehen. In späteren Durchläufen werden nur neue Angebote angezeigt.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen blockiert, weist eine Aufgabe darauf hin und bietet **Öffnen**, um die Seite im Browser von The Machine aufzurufen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie an und löst nie eine Prüfung für dich. Sie kontaktiert auch keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Routinenkarte kannst du eine neue Adresse oder Filter eingeben. Mit **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du immer wieder kaufst, zum Beispiel Kaffee, Tierfutter oder Vitamine. Wenn der nächste Kauf wahrscheinlich bald ansteht, erstellt die Routine eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem letzten Kaufdatum.

Mit **Im Geschäft zur Kasse gehen** öffnest du den [Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Menge, wenn The Machine den Artikel eindeutig zuordnen kann. Andernfalls öffnet sie dort die Artikelseite. Prüfe deine Bestellung und bezahle auf der Seite des Shops. The Machine kauft nie etwas für dich.

Die Routine braucht mindestens drei Bestellungen desselben Artikels in regelmäßigen Abständen. Ein einmaliger Kauf oder ein ungewöhnlich großer Abstand führt daher zu keiner Aufgabe. Zurzeit liest sie Bestellungen von Shops, die Shopify verwenden. Deine KI liest pro Durchlauf nur neue Bestellmails dieser Shops und stellt dazu eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Unterhaltungen nebeneinander und sucht nach Dingen, die erst sichtbar werden, wenn man getrennte Unterhaltungen zusammen betrachtet. Zum Beispiel melden drei Kundinnen oder Kunden denselben Fehler und in einer anderen Unterhaltung steht die Lösung. Oder ein Familientermin fällt mit einer Buchung zusammen.

Die Routine erstellt höchstens vier Aufgaben pro Woche. Jede enthält die Nachrichten, die sie miteinander verknüpft, sowie einen fertigen Entwurf oder Plan. Arbeit und Privates werden nie vermischt. Eine schwache Verbindung, ein bereits vergangenes Datum oder etwas, das schon in einer Aufgabe behandelt wird, führt zu keiner Aufgabe. Unterhaltungen, die die Routine einmal miteinander verknüpft hat, werden nicht erneut verknüpft. Wenn eine Woche nichts Eindeutiges ergibt, wird **Nichts Neues** angezeigt.

Die Routine liest jede Unterhaltung einmal und danach nur dann erneut, wenn eine neue Nachricht eingeht. Eine Woche kostet deine KI also nur ein paar kurze Fragen. Mit **Jetzt ausführen** wird die Routine sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt, was die Routine erstellen würde, ohne Aufgaben anzulegen.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die dein Handeln beeinflussen könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Dabei berücksichtigt die Routine deine Projekte, seit Tagen offene Aufgaben, was sie über dich gelernt hat und deine Interessen aus der Zusammenfassung. Häufig findet sie nichts. Dann wird keine Aufgabe erstellt.

Arbeit und Privates werden getrennt betrachtet. Jeder Fund erscheint dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen. Die Routine sucht innerhalb einer Woche nie zweimal nach derselben Sache und zeigt dir dieselbe Seite nie zweimal. Mit **Nicht nötig** und einer Begründung kannst du die Suche beeinflussen. Zwei Hinweise zum selben Thema beenden sie. **Ausführen** bei einem Fund führt nur zu einer Lektüre und einem Entwurf. Eine Anmeldung oder das Senden wartet auf deine Zustimmung.

An die Suche werden nur einfache englische Wörter, Wörter aus deinen Zusammenfassungsthemen und das aktuelle oder nächste Jahr übergeben, zum Beispiel „small software firm innovation grant“. Alle anderen Angaben werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Wenn du die Formulierungen änderst, beeinflusst das die Suchbegriffe. Die Routine läuft aber weiterhin mit eigenem Code. Die Formulierungen ändern nie, was eine Suche übermitteln darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jede Ausführung gibt es ein Limit für Suchanfragen und KI-Nutzung. Sobald es erreicht ist, wird die Suche beendet.

Solange die Routine einer Vorlage deren Formulierungen verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. **Spam aufräumen** listet zum Beispiel zuerst neue Mails unbekannter Absender mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. **In Kontakt bleiben** fragt nur nach den ein oder zwei Personen, die die Routine ausgewählt hat. Ein neuer Name ändert daran nichts. Sobald du die Formulierungen änderst, läuft die Routine wie jede andere mit deinen Formulierungen.

**Newsletter aufräumen** und **Spam aufräumen** enden weiterhin mit einer Aufgabe, in der du jede Mail einzeln bearbeiten kannst. Eine bearbeitete Routine für **Geburtstage** zeigt ihr Ergebnis und höchstens einen Entwurf an, statt eine Aufgabe pro Person zu erstellen. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprünglichen Formulierungen wieder her.

## Was eine Routine macht

Zur eingestellten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Termine und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Für jeden Durchlauf steht dort **Bereit**, **Nichts Neues** (mit Begründung) oder **Hat nicht geklappt** (mit Begründung). Ein Durchlauf, der ohne Ergebnis endet, gilt als fehlgeschlagen, niemals als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten und veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder über eine Suche gefunden haben, normale Webadressen und bekannte Websites. Nie öffnen sie eine Adresse, die eigens dafür erstellt wurde, die gelesenen Inhalte zu übertragen. Nur eine Vorlage kann Mails ändern, und auch dann nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine etwas veröffentlichen oder eine Nachricht senden soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf bekommst du dafür eine Aufgabe, die du bestätigen kannst. Ein Testlauf zeigt den Entwurf nur an.

Der Name der Aufgabe sagt, worum es geht und wo die Aktion stattfindet. **Aus deiner Routine** darunter öffnet die Routine. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine ihn nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die Seite, auf der du es selbst tun kannst.

Die Aufgabe wird zunächst dem Bereich des Kontos zugeordnet, von dem aus sie gesendet wird, zum Beispiel „Arbeit“ für das X-Konto deines Unternehmens. Du wirst also nie gebeten, sie zu verschieben.

Ein Durchlauf kann deine aktivierten [Skills](skills.md) verwenden, die anhand der Aufgabe der Routine ausgewählt werden. Nur passende Skills werden vollständig gelesen. Die verwendeten Skills stehen unter **Verwendet:**. Ein Skill lässt eine Routine nie etwas senden oder ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder einem Tippen darauf öffnest du das vollständige Ergebnis.

Jeder Durchlauf kennt das letzte Ergebnis und kann daher angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für gleichbleibende Leseaufgaben erstellen, zum Beispiel dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest der Durchlauf selbstständig weiter und passt es an. Das Rezept wird im Menü ⋯ unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht gesammelt. Nur der neueste wird einmal ausgeführt. Jedes Datum wird genau einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn das Nutzungslimit deines KI-Tarifs niedrig ist, so wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** startest du eine Routine sofort, vor den geplanten Durchläufen. Das Ergebnis wird auf der Karte angezeigt, sobald es bereit ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Wann die Routine läuft und ihre bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten angeben, zum Beispiel „jeden Werktag um 8 Uhr“. Bei beiden Optionen gibt es **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch Klicken außerhalb des Fensters abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die neuen Formulierungen einmal aus und zeigt dort das Ergebnis. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** stoppst du die Durchläufe, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Durchläufe, die während der Pause ausgefallen sind, werden danach nicht ausgeführt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen eingerichtet werden, auch pausierte zählen dazu. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** auswählst oder in ihrem Chat etwas schreibst, das für alle Durchläufe gelten soll, zum Beispiel „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Sie zeigt, welche Formulierungen der Routine geändert werden. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Wenn du nur den Entwurf korrigieren möchtest, wird nichts angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine findet den Rest heraus.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im entsprechenden Ordner ausgeführt, bei leerer Angabe in deinem persönlichen Ordner, und zwar höchstens für die angegebene Anzahl Sekunden. Die Ausgabe wird an den Durchlauf übergeben. Wenn keine Formulierungen vorhanden sind, ist die Ausgabe das Ergebnis.

**Prüfung** erhält nach dem Durchlauf das Ergebnis als Eingabe. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** und den Text der Prüfung an. Ein fehlgeschlagener Befehl für „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Skriptschritte legst du selbst fest, nur auf deinem Dashboard. Bei einem Testlauf und **Ausprobieren** wird auch „Daten holen“ ausgeführt. Darauf wird hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas, daher sollten Skriptschritte nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ohne sie zu ändern, und bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Deine Korrekturen am Job werden übernommen, gesendete oder veröffentlichte Inhalte aber ausgelassen. Wenn ein Job ein Skript ausgeführt oder die von einem Skript gesammelten Daten gelesen hat, wird das Skript als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wirst du zu diesem Job nicht noch einmal gefragt. Ein Job, der dich an etwas erinnert hat, wird stattdessen unter „Aufgaben“ als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen. Mit **Erneut ausführen** startest du ihn mit den aktuellen Formulierungen sofort, um neuere Ergebnisse zu sehen, zum Beispiel nach einem ruhigen Wochenende. Der Job liest nur, läuft einmal pro Tippen und ersetzt das vorherige Ergebnis durch das neue.

Gleichzeitig warten höchstens drei Vorschläge. Nach einer Woche mit erfolgreichen Durchläufen fragt die Routine **Den alten OpenClaw-Job ausschalten?** Sie wird erst ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst den Job in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus dem, was du tust

Deine Machine erkennt auch wiederkehrende Aufgaben, die du erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Bitte mindestens dreimal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine Mail, die du regelmäßig versendest, zum Beispiel einen wöchentlichen Bericht an dein Team;
- Newsletter und Update-Mails, die jede Woche eingehen;
- einen belebten Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Freigabe für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „Viermal hintereinander angefragt“ oder „In drei Wochen sechs Mails an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklungszusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung der Newsletter, die du erhältst.

Vorgeschlagen werden nur Dinge, die für dich persönlich sind und eindeutig nützlich erscheinen: eine Zusammenfassung nur zu deinen eigenen Newslettern, keine allgemeine Nachrichtenzusammenfassung. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Sie sendet keine Benachrichtigung. Mit **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weiterleitungen und Antworten bleiben bei dem Konto, von dem aus sie gesendet wurden. Arbeit und Privates werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine erledigt etwas selbstständig auf deiner Machine und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag sagen, welche Deals ins Stocken geraten sind“.
