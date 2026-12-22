---
title: Routinen
area: cards
summary: Arbeiten, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, routine_changes.py, machine/routines/templates.py, mail_cleanup.py, mail_cleanup_app.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 91889b84628bdffb
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was sie wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Wenn du keine Uhrzeit angibst, wird die Routine um 8:00 Uhr ausgeführt. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf erhält sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch ausgeführt werden, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann das Ereignis, setze ein Komma und beschreibe, was zu tun ist: „immer wenn ein Kunde einen Fehler meldet, auf GitHub nach vorhandenen Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in mein Sheet eintragen“.

Der Testlauf heißt **Anhand des Verlaufs testen**: Er listet die Nachrichten der letzten 14 Tage auf, die die Routine ausgelöst hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die neuesten Hundert Nachrichten durchsucht, und es wird angezeigt, wie weit zurück das reicht. Wenn deine Nachrichten erst später beginnen, etwa weil du ein Postfach gerade erst verbunden hast, wird angezeigt, ab wann sie verfügbar sind. Mit **Anhand des Verlaufs testen** auf der Routinekarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und die auszuführende Aktion statt eines regelmäßigen Zeitplans.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine tatsächlich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was gelesen und was ausgelassen wurde. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle ihn unter Lernen > Skills mit **Ausführen, wenn …** aus. Auf der Routinekarte steht der Name des Skills.

Die Routine berücksichtigt Mails und Chats, sofern du nicht ausdrücklich einen Dienst nennst („auf Slack“, „per Mail“) oder Besprechungen erwähnst („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle bei acme.com“), um nur diese zu berücksichtigen. Nenne ein Unternehmen, Work oder Personal, um den jeweiligen Bereich einzuschränken.

Sie berücksichtigt nur Nachrichten, die eingehen, nachdem du die Routine hinzugefügt oder fortgesetzt hast. Importierter Verlauf, die erste Synchronisierung eines neu verbundenen Kontos, deine eigenen Nachrichten und Inhalte von The Machine, etwa ein Entwurf einer Routine, lösen sie nie aus.

Jeder Durchlauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Wie bei jeder Routine warten ihre Entwürfe als Aufgabe auf dich.

Zuerst werden einfache Bedingungen geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Bewertung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht gebündelt und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten aus derselben Unterhaltung lösen einen Durchlauf aus. Eine Unterhaltung, die bereits einen Durchlauf ausgelöst hat, löst 12 Stunden lang keinen weiteren aus. Eine Direktnachricht auf Slack gilt als eine Unterhaltung, ein Kanal wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, und das kleine Modell liest diese Antwort. Läuft ein Durchlauf noch, werden die neuen Nachrichten darin berücksichtigt.

Auf der Karte steht, wie viele Durchläufe pro Tag gestartet werden: bis zu 50, sofern du keine andere Zahl auswählst. Unter **Zeitpunkt ändern** findest du „Durchläufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sind alle Durchläufe des Tages aufgebraucht, steht auf der Karte „Heute pausiert“ und die Zahl der ausgelassenen Nachrichten. Erhöhst du das Limit, läuft die Routine sofort wieder.

Auch bei „Unbegrenzt“ gelten das Tageslimit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem hat jede Routine ihr eigenes Tageslimit für die Nutzung. Ist dieses aufgebraucht, wird sie bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem regelmäßigen Zeitplan und einer Formulierung wie „immer wenn …“. **Pausieren** verhindert, dass die Routine Nachrichten prüft. Nach **Fortsetzen** berücksichtigt sie wieder neu eingehende Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie wird sofort einmal und danach jeden Morgen um 7:30 Uhr ausgeführt. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat. Auf der Karte stehen wie bei jeder Routine ihre Formulierungen. Mit **Bearbeiten** kannst du diese oder ihren Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen deaktiviert ist, also mindestens 25 Newsletter pro Woche von mindestens 5 Absendern, wird über deinen Aufgaben eine Zeile mit der Anzahl und der geplanten Aktion angezeigt. Dort findest du **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell als Spam markiert hast. Mit **Einschalten** wird die Routine hinzugefügt, wie mit **Hinzufügen** hier. Wenn du **Nein danke** auswählst, wird sie nicht noch einmal angeboten. Eine Vorlage, die du schon einmal hattest, wird ebenfalls nicht erneut angeboten.

**Newsletter aufräumen** erstellt pro Bereich, Arbeit und Privat, eine Aufgabe mit den Newslettern des letzten Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet. Alternativ wird von deiner Adresse aus eine Abmelde-Mail gesendet, wenn das Senden aktiviert ist. Andernfalls meldet The Machine dich auf der Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, liegt das bei dir. In der Zeile steht der Grund und die Option **Abmeldeseite öffnen**.

Möchtest du keine Aufgaben zu einer Liste erhalten, aber ihre Mails behalten? Schreib im Chat zu einer dieser Mails: „Aus dieser Liste muss nichts zu einer Aufgabe werden“.

Belege, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Du wirst nie von der Gruppe abgemeldet. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt pro Bereich eine Aufgabe mit Mails von unbekannten Absendern, die wie Spam aussehen. Bei jeder kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam normalerweise schon dort ist, wenn du nachsiehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Ein schreibgeschützt verbundenes Gmail-Konto, wie auf einer selbst gehosteten Machine, kann Mails nicht als Spam markieren. In diesem Fall führt **Spam** zu einem Link, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Ist kein Mailkonto verbunden, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du in diesem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden dem Verfasser zugeordnet, nicht der Gruppe.

Ein Absender, den du als **Kein Spam** markiert hast, wird in diesem Postfach nicht erneut abgefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach ankommt, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist dann bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

Mit **Spam** wird nur diese Mail verschoben, nie der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst als Spam verschoben hast, helfen der Routine außerdem dabei, ähnliche Mails zu erkennen.

Erst wenn du die Auswahl auf der Aufgabe bestätigst oder im Chat mit [Talk](talk-live.md) zustimmst, ändert sich etwas. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Internet nicht geladen. So kann der Absender nicht sehen, dass du die Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht erneut abgefragt. An Tagen ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du für alle Absender entschieden hast, wird die Aufgabe als abgeschlossen angezeigt und enthält **Als erledigt markieren**.

**Tägliche Zusammenfassung** wählt einmal am Tag die Newsletter-Beiträge aus, die deine Zeit wert sind, und fasst sie in einer Aufgabe zusammen. Zu jedem Beitrag steht in einer Zeile, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder verwende **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, nie Mails von Personen, Belege oder Absender, von denen du dich abgemeldet hast. Bereits gelesene Mails werden ebenfalls ausgelassen. Wenn nichts besonders hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, markierst oder ungelesen archivierst, sowie anhand von **Mehr davon** und **Weniger davon** bei jeder Auswahl. Die Themen, nach denen sie sucht, findest du auf der Routinekarte unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst erkannt. Eine neue Zusammenfassung ersetzt die offene. Sie löst nie eine Benachrichtigung aus.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Das Tageslimit hält die Kosten niedrig. Mit **Zeitpunkt ändern** legst du fest, wann sie ausgeführt wird. Sobald du ihre Formulierungen änderst, läuft sie wie jede andere Routine nach deinen Vorgaben.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Dazu gehören Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person wird ein kurzer Gruß in der Sprache der Person vorbereitet, und zwar dort, wo ihr normalerweise miteinander sprecht, etwa in ihrem WhatsApp-Chat oder in deinem Mail-Thread. Er wird nur gesendet, wenn du ihn selbst abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: aus Googles Geburtstagsterminen und dem Geburtstagskalender, der jeden Morgen ausgelesen wird, auch wenn er nicht synchronisiert ist, sowie aus dem Geburtstagskalender von Outlook. Sie können außerdem aus deinen Google-Kontakten auf einer selbst gehosteten Machine und aus einem Datumsfeld namens Birthday bei einer Person im Graph stammen. Wenn noch nirgends ein Geburtstag hinterlegt ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage deiner Freunde aus. Sie zeigt, wie viele Einträge gefunden wurden und welche Personen anhand ihres Vor- und Nachnamens mit Personen in deinem Graph übereinstimmen. Namen, die zu mehr als einer Person passen, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Daten auf den Seiten der jeweiligen Personen hinterlegt: der Geburtstag und, wenn noch kein Foto vorhanden ist, ihr Facebook-Profilbild. Ein Geburtstag oder Bild, das du dort einträgst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Die Daten werden nicht automatisch erneut ausgelesen. Das geht über **Erneut importieren** auf der Aufgabe. Im Browser musst du bei Facebook angemeldet sein. Wenn du es nicht bist, tippe auf der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite automatisch aus. The Machine meldet dich nie selbst an.

Freunde, zu denen es in deinem Graph keine Person gibt, werden mit einigen Namen gezählt. Mit **Alle als private Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie werden nie mit einer Work Fleet geteilt. Namen, die eine Person in deinem Graph bereits hat oder die eine dauerhaft gelöschte Person hatte, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** auf der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Belege, Rechnungen und Verlängerungsbenachrichtigungen aus und fasst deine Abos in einer Aufgabe zusammen. Für jedes Abo werden die Kosten, der nächste Abbuchungstermin und ein Hinweis angezeigt, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wird nicht erneut nachgefragt, es sei denn, der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Der Entwurf wird nur gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob innerhalb der nächsten 7 Tage eine Testphase oder Verlängerung abgerechnet wird. In diesem Fall erstellt sie eine Aufgabe.

Wenn The Machine die Kündigung auf der Website erledigen soll, zum Beispiel durch einen Wechsel zu einem kostenlosen Abo, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich hin und wieder daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Grund gibt. Auf der Routinekarte kannst du aus einer kurzen Liste von Personen auswählen, mit denen du selbst über Monate hinweg regelmäßig Nachrichten ausgetauscht hast. Tippe auf **Jemand anderes**, um eine andere Person anhand ihres Namens oder ihrer Adresse in deinem Graph zu suchen. Mit der Eingabetaste fügst du den ersten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden dort nicht angezeigt. Entferne Personen mit ×.

Eine Erinnerung erhältst du nur, wenn du deutlich länger als üblich keinen Kontakt hattest und es etwas Konkretes zu sagen gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Datum erneut und berücksichtigt dabei die neuesten Nachrichten. Es wird eine Aufgabe mit dem Grund und einem kurzen Nachrichtentwurf erstellt, und zwar dort, wo ihr normalerweise miteinander sprecht, in der Sprache der Person. Die Nachricht wird nur gesendet, wenn du sie abschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und höchstens eine pro Person im Monat. Sie erinnert dich auch nicht an jemanden, mit dem du vor Kurzem gesprochen hast. Mit **Nicht nötig** auf einer Erinnerung wartest du bei dieser Person länger. Bei jeder weiteren Auswahl verlängert sich die Wartezeit erneut.

Die Routine löst nie eine Benachrichtigung aus und bleibt im Bereich Personal. Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit, also auf Inhalten aus deinen Work-Konten oder einem beruflichen Versprechen oder Fakt, und erstellt Entwürfe in einer Unterhaltung außerhalb der Arbeit, sofern es eine gibt.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Gebrauchtwarenplattform wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten ergänzen, zum Beispiel „unter 300, höchstens 30 km, keine ‚Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach noch nicht gesehenen Angeboten. Preis, Entfernung und ausgeschlossene Wörter werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das diese Prüfung besteht, wird geöffnet. Deine KI beurteilt anhand des Fotos und der Beschreibung den Zustand und anhand von Bewertungen, Rezensionen und Kontodauer den Verkäufer. Die passenden Angebote erscheinen gesammelt in einer Aufgabe, jeweils mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, werden neue Fundstücke oben hinzugefügt, die Anzahl erhöht sich und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Wenn du die Aufgabe als erledigt markierst, beginnt mit dem nächsten Fundstück eine neue. Ein Durchlauf ohne passende Angebote ändert nichts.

Die Routine bleibt höflich und günstig: pro Durchlauf wird die Suche einmal ausgelesen, höchstens 6 Angebote werden mit einer Pause dazwischen geöffnet, und über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Bei jeder Prüfung stellt die Routine deiner KI eine kurze Frage und zeigt ein Foto. Beim ersten Durchlauf werden die neuesten Angebote geprüft und alle übrigen als bereits gesehen erfasst. Spätere Durchläufe zeigen deshalb nur Neues.

Wenn die Website dich auffordert, dich anzumelden, eine Roboterprüfung anzeigt oder das Auslesen verhindert, informiert dich eine Aufgabe darüber. Mit **Öffnen** kannst du die Seite im Browser von The Machine aufrufen. Melde dich selbst an oder löse dort die Prüfung. Beim nächsten Durchlauf wird die Seite erneut ausgelesen. The Machine meldet dich nie selbst an und löst keine Prüfungen für dich. Sie kontaktiert, überbietet oder kauft nie für dich.

Mit **Suche ändern** auf der Routinekarte kannst du eine neue Adresse oder andere Filter eingeben. Mit **Zeitpunkt ändern** legst du einen anderen Rhythmus fest, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Onlineshops in deinen Mails und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn ein erneuter Kauf wahrscheinlich ansteht, erstellt die Routine eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem Datum deines letzten Kaufs.

Mit **Im Geschäft zur Kasse gehen** wird der [Warenkorb des Geschäfts](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine eine Übereinstimmung bestätigen kann. Andernfalls öffnet sich dort die Produktseite. Prüfe die Bestellung und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Damit eine Aufgabe erstellt wird, muss derselbe Artikel mindestens dreimal in regelmäßigem Abstand bestellt worden sein. Ein einmaliger Kauf oder eine ungewöhnlich lange Pause reicht nicht aus. Zurzeit liest die Routine Bestellungen von Shops, die Shopify verwenden. Deine KI liest pro Durchlauf in einer kurzen Frage nur neue Bestellmails dieser Shops. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Dingen, die erst sichtbar werden, wenn man getrennte Unterhaltungen zusammenführt. Zum Beispiel melden drei Kunden denselben Fehler, während ein anderer Thread die Lösung enthält, oder ein Familientermin kollidiert mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die zusammengeführten Nachrichten und enthält einen fertigen Entwurf oder Plan. Arbeit und Privat werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder einem Thema, das schon in einer Aufgabe vorkommt, wird keine Aufgabe erstellt. Threads, die einmal zusammengeführt wurden, werden nicht erneut zusammengeführt. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut. Daher sind pro Woche nur einige kurze Fragen an deine KI nötig. Mit **Jetzt ausführen** wird die Suche sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt, was die Routine erstellen würde, ohne Aufgaben anzulegen.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren, in deinen Mails und Chats, etwa auf Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X und Intercom, und auch dienstübergreifend. Eine WhatsApp-Nachricht kann zum Beispiel ändern, was eine Mail Monate zuvor ausgesagt hat. Arbeit und Privat werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar: Sie erscheint nur auf Machines, auf denen sie unter Vorlagen aktiviert wurde.

Ein neues Feature, das du veröffentlicht hast, könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr gilt.

In einer Aufgabe steht klar, was sich geändert hat und womit es verglichen wird. Zum Beispiel: „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail vom März stand, dass er fehlte“ oder „deine WhatsApp-Nachricht vom März“. Beide Nachrichten sowie ein Entwurf oder Vergleich sind enthalten.

Nichts wird automatisch verschickt. Check-ins, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn eine weitere Aktualisierung eingeht. Die Routine prüft nur eine Stichprobe und erstellt höchstens vier Aufgaben pro Woche. Daher kann sie einen Treffer übersehen. Mit **Stoppen** beendest du die Prüfungen.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die dein Handeln beeinflussen könnten: einem Zuschuss oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Suche berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Interessen bei Zusammenfassungen. Oft wird nichts gefunden. Dann gibt es keine Aufgabe.

Arbeit und Privat werden getrennt geprüft. Jede Entdeckung erscheint dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird innerhalb einer Woche nie zweimal gesucht und dieselbe Seite nie zweimal angezeigt. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Entdeckungen zum selben Thema beenden sie. Mit **Ausführen** wird eine Entdeckung nur gelesen und ein Entwurf erstellt. Anmeldungen oder das Senden warten auf deine Zustimmung.

An die Suche werden nur einfache englische Wörter, Begriffe aus deinen Zusammenfassungsthemen und das aktuelle oder nächste Jahr übermittelt, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Routine läuft aber weiterhin mit ihrem eigenen Code, und sie ändern nie, was eine Suche übermitteln darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gilt ein Limit für Suchen und KI-Nutzung. Ist es erreicht, wird der Durchlauf beendet.

Solange die Routine einer Vorlage die Formulierungen der Vorlage verwendet, läuft sie mit eigenem Code und ohne deinen KI-Tarif. Spam aufräumen listet neue Mails von unbekannten Absendern zuerst mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es welche gibt. In Kontakt bleiben fragt nur zu den ein oder zwei ausgewählten Personen nach. Ein neuer Name ändert daran nichts. Sobald du die Formulierungen änderst, läuft die Routine wie jede andere nach deinen Vorgaben.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Geburtstagsroutine zeigt ihr Ergebnis und höchstens einen Entwurf, nicht eine Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** werden die ursprünglichen Formulierungen wiederhergestellt.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie benötigt, etwa deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** mit Begründung oder **Hat nicht geklappt** mit Begründung. Ein Durchlauf, der ohne Ergebnis endet, gilt als fehlgeschlagen, nicht als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Seiten wie X im Browser. Sie senden keine Nachrichten, antworten nicht, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder einer Suche finden, sowie einfache Seitenadressen und bekannte Websites. Nie öffnen sie eine Adresse, die sie selbst erstellt haben, um gelesene Inhalte zu übertragen. Nur eine Vorlage ändert Mails, und auch das nur, wenn du es auf der zugehörigen Aufgabe bestätigst.

Wenn die Aufgabe einer Routine mit einem Beitrag oder einer Nachricht endet, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem tatsächlichen Durchlauf erhältst du ihn als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name beschreibt das Thema und den Ort, an dem es landet. Mit **Von deiner Routine** darunter öffnest du die Routine. Die Schaltfläche benennt den Schritt, etwa **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine es nicht für dich erledigen kann, öffnet die Schaltfläche dort die Seite, auf der du es selbst tust.

Die Aufgabe wird im Bereich des Kontos erstellt, von dem aus etwas gesendet wird, etwa unter Work, wenn es um das X-Konto deines Unternehmens geht. Du musst sie deshalb nie verschieben.

Ein Durchlauf kann deine aktivierten [Skills](skills.md) verwenden, passend zur Aufgabe der Routine. Nur passende Skills werden vollständig gelesen. Im Ergebnis stehen sie unter **Verwendet:**. Ein Skill kann eine Routine nie dazu bringen, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Tippen darauf öffnest du das ganze Ergebnis.

Jeder Durchlauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für immer gleiche Leseaufgaben erstellen, zum Beispiel dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert es. So werden weniger Tokens benötigt. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine selbstständig und korrigiert es. Das Rezept erscheint im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht gesammelt. Nur der neueste wird einmal ausgeführt. Auch nach einem Neustart wird jeder Termin nur einmal ausgeführt.

Routinen werden nacheinander ausgeführt und warten, wenn das Nutzungslimit deines KI-Tarifs niedrig ist, wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** startest du eine Routine sofort, noch vor den geplanten Durchläufen. Sobald das Ergebnis bereit ist, erscheint es auf der Karte. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird angezeigt, dass er fehlgeschlagen ist. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du ihren Namen und ihre Aufgabe. Der Zeitplan und die bisherigen Ergebnisse bleiben erhalten. Unter **Zeitpunkt ändern** kannst du einen neuen Zeitplan in eigenen Worten eingeben, zum Beispiel „jeden Werktag um 8“. Bei beiden Optionen findest du **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb abbrechen.

Unter **Bearbeiten** führt **Ausprobieren** die Routine einmal mit den neuen Formulierungen aus und zeigt das Ergebnis dort an. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** hältst du die Durchläufe an, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Durchläufe werden später nicht nachgeholt. Mit **Stoppen** beendest du eine Routine dauerhaft.

Du kannst bis zu 20 Routinen haben, einschließlich pausierter. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du auf einer Aufgabe der Routine **Änderungen anfragen** auswählst oder im zugehörigen Chat schreibst und sich deine Anmerkung auf alle Durchläufe bezieht, etwa „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint auf der Aufgabe und im Chat unter der Antwort. Sie zeigt, was sich in den Formulierungen der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Wenn du nur den jeweiligen Entwurf korrigierst, wird nichts angeboten.

## Erweitert: Skriptschritte

Du brauchst keine Skripte: Beschreibe mit eigenen Worten, was eine Routine tun soll. Deine Machine findet den Rest heraus.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im zugehörigen Ordner ausgeführt, höchstens für die angegebene Anzahl an Sekunden. Ist kein Ordner angegeben, wird dein Home-Ordner verwendet. Die ausgegebenen Inhalte werden an den Durchlauf weitergegeben. Ohne weitere Formulierungen sind sie das Ergebnis.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite fehlt. Wenn ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Durchläufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Durchläufen.

Mit **Prüfung** erhältst du nach dem Durchlauf das Ergebnis als Eingabe. Wird dabei ein Fehler ausgegeben, zeigt der Durchlauf **Hat nicht geklappt** zusammen mit der Meldung der Prüfung. Wenn ein Befehl unter „Daten holen“ fehlschlägt, wird es genauso angezeigt.

Ein Befehl besteht aus einer einzelnen Zeile und wird ohne Shell ausgeführt: Pipes und Variablen sind nicht möglich. Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt und darauf hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Routinen senden nie etwas. Ein Skriptschritt sollte daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du früher geplante Jobs in OpenClaw erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Sie bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Jeder Job wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden weggelassen. Hat ein Job ein Skript ausgeführt oder Inhalte gelesen, die ein Skript-Job gesammelt hat, werden sie als „Daten holen“ übernommen. Mit **Hinzufügen** wird der Job zur Routine. Mit **Nein danke** wird nicht erneut nach diesem Job gefragt. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen unter Aufgaben als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen, wie jede andere Routine. Mit **Erneut ausführen** startest du ihn sofort mit den aktuellen Formulierungen, um neuere Ergebnisse zu sehen, etwa nach einem ruhigen Wochenende. Die Routine liest nur und wird pro Tippen einmal ausgeführt. Das neue Ergebnis ersetzt das alte.

Es können höchstens drei Vorschläge gleichzeitig ausstehen. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Der Job wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst ihn in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Anhand deiner Aktivitäten

Deine Machine erkennt auch Arbeiten, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie sucht nach:

- derselben Anfrage mindestens dreimal hintereinander, etwa „offene Support-Tickets zusammenfassen“ jeden Montag;
- einer Mail, die du regelmäßig sendest, etwa einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche eingehen;
- einem aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deinen Partner. Eine wöchentliche Zusammenfassung erspart das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, etwa einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag beschreibt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst. Denk etwa an eine Teamzusammenfassung, ein Briefing vor einem wöchentlichen Anruf, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Zahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen wird nur, was speziell für dich und eindeutig nützlich ist: Eine Nachrichtenzusammenfassung bezieht sich nur auf deine eigenen Newsletter, nie auf allgemeine Nachrichten. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine sucht höchstens einmal pro Tag und erstellt höchstens einen neuen Vorschlag pro Woche, ohne Benachrichtigung. Mit **Nein danke** wird ein Vorschlag nie wieder angezeigt. Weiterleitungen und Antworten bleiben beim Konto, von dem aus sie gesendet wurden. Work und Personal werden daher nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas selbst zu tun. Eine Routine erledigt etwas selbstständig auf deiner Machine und zeigt dir das Ergebnis. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals ins Stocken geraten sind“.
