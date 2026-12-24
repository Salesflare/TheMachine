---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: machine/routines/core.py, machine/app/routines.py, machine/routines/triggers.py, machine/routines/recipe.py, routine_imports.py, machine/routines/patterns.py, machine/routines/changes.py, machine/routines/templates.py, machine/routines/mail_cleanup.py, machine/app/mail_cleanup.py, machine/routines/birthdays.py, machine/app/birthdays.py, machine/routines/birthdays_facebook.py, machine/app/birthdays_facebook.py, machine/routines/reading_digest.py, machine/app/reading_digest.py, machine/routines/subscriptions.py, machine/app/subscriptions.py, machine/routines/stay_in_touch.py, machine/app/stay_in_touch.py, machine/routines/secondhand.py, machine/app/secondhand.py, machine/routines/reorder.py, machine/app/reorder.py, machine/routines/discoveries.py, machine/app/discoveries.py, machine/routines/opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 3aedb98c1f81442c
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was die Routine wann tun soll: „Fasse jeden Montag um 9 Uhr meine offenen Deals zusammen“ oder „Liste jeden Morgen unter der Woche die Mails auf, auf die ich noch antworten muss“. Tippe dann auf **Hinzufügen**.

Ohne Zeitangabe läuft die Routine um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Lauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf gestartet. So siehst du das Ergebnis, bevor du die Routine übernimmst. Dabei wird nichts gesendet oder gespeichert. Danach aktiviert **Hinzufügen** die Routine, **Ändern** probiert andere Formulierungen oder einen neuen Namen aus und **Abbrechen** verwirft sie.

## Eine Routine im Chat anfordern

Frag einfach im Chat einer Aufgabe, in deinem Chat mit The Machine oder in [Talk](talk-live.md): „Können wir das jede Woche wiederholen?“, „Behalte das im Auge“ oder „Mach das jeden ersten Montag bis zum 15. Juni“. Die Routine ist sofort aktiv, ohne Testlauf. Im Chat werden ihr Name, ihr Rhythmus und der nächste Lauf angezeigt, außerdem **Öffnen** und **Ändern**.

Eine Routine, die du bei einer Aufgabe anforderst, baut auf dieser Aufgabe auf: Bei jedem Lauf liest sie das Ergebnis der Aufgabe und prüft, wem du schon geschrieben hast. So erhält niemand dieselbe Nachricht zweimal. Auf der Aufgabe steht dann „Wird jeden Mittwoch wiederholt“, auch wenn sie bereits erledigt ist. Tippe darauf, um die Routine zu öffnen.

Wenn bei einem Lauf Nachrichten geschrieben werden müssen, werden bis zu drei als eine Aufgabe bereitgestellt, damit du sie lesen und **Senden** kannst. Es wird nichts automatisch verschickt. Ein Ergebnis ohne Nachricht erhältst du als Benachrichtigung. Wenn ein Lauf nichts Neues findet, bleibt er unbemerkt.

Frag auch nach Routinen, zum Beispiel: „Was machst du jede Woche für mich?“, „Stell das auf 9 Uhr“, „Pausiere das“, „Führe es jetzt aus“ oder „Hör auf, das zu wiederholen“. Wenn in einer Antwort steht, dass etwas geplant ist, stimmt das: The Machine gleicht die Antwort mit deinen Routinen ab, bevor du sie siehst.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann das Ereignis, setze ein Komma und sag, was die Routine tun soll: „Immer wenn ein Kunde einen Fehler meldet, prüfe GitHub auf bestehende Meldungen und bereite eine Nachfassnachricht vor.“ Mit „nur wenn“ kannst du eine Bedingung ergänzen: „Immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 beträgt, füge sie meiner Tabelle hinzu.“

Der Testlauf heißt **Anhand des Verlaufs testen**. Dabei werden Nachrichten der letzten 14 Tage aufgelistet, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die neuesten Hundert Nachrichten geprüft und es wird angezeigt, wie weit zurück sie reichen. Wenn deine Nachrichten erst später beginnen, etwa bei einem neu verbundenen Postfach, wird angezeigt, ab wann sie vorliegen. Mit **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und das Ereignis, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine anschließend tatsächlich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was die Routine gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle ihn unter Lernen > Skills mit **Ausführen, wenn …** aus. Auf der Karte steht der Name des Skills.

Die Routine prüft Mails und Chats, außer du nennst einen Dienst („auf Slack“, „per Mail“) oder Besprechungen („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle von acme.com“), wenn nur diese berücksichtigt werden sollen. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Die Routine berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen eingehen. Importierte Verläufe, die ersten Nachrichten eines neu verbundenen Kontos, deine eigenen Nachrichten und Inhalte von The Machine, etwa der Entwurf einer Routine, lösen sie nicht aus.

Jeder Lauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Bewertung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Die Prüfung erfolgt in Gruppen und mit einem Tageslimit, damit sie günstig bleibt.

Nachrichten aus einer Unterhaltung lösen einen Lauf aus. Eine Unterhaltung, die bereits einen Lauf ausgelöst hat, startet 12 Stunden lang keinen weiteren. Eine Direktnachricht auf Slack gilt als eine Unterhaltung. In einem Kanal werden die Threads berücksichtigt. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung gilt als neue Nachricht und wird vom kleinen Modell gelesen. Wenn ein Lauf noch wartet, werden die neuen Nachrichten mitgenommen.

Auf der Karte steht, wie viele Läufe die Routine am Tag startet: bis zu 50, sofern du keine andere Zahl auswählst. Unter „Zeitpunkt ändern“ gibt es „Läufe pro Tag“: 20, 50, 100 oder „Kein Limit“. Sind die Läufe für den Tag aufgebraucht, steht auf der Karte „Für heute pausiert“ und es wird gezählt, wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort fortgesetzt.

Auch bei „Kein Limit“ gelten das tägliche Nachrichtenlimit für die Prüfung durch das kleine Modell und dein Nutzungslimit. Außerdem hat jede Routine ein eigenes tägliches Nutzungslimit. Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung wie „immer wenn …“. **Pausieren** hält die Prüfung an. Nach **Fortsetzen** beginnt sie mit den Nachrichten, die danach eingehen.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. Spam aufräumen läuft jede Stunde, Gebrauchte Fundstücke alle 3 Stunden, Punkte verbinden, Was hat sich geändert? und Entdeckungen einmal pro Woche, Abos und Testphasen einmal pro Monat. Auf der Karte stehen wie bei jeder Routine die Formulierungen. Mit **Bearbeiten** kannst du sie oder den Namen ändern.

Wenn viele Newsletter eingehen und Newsletter aufräumen deaktiviert ist (mindestens 25 in einer Woche von mindestens 5 Absendern), erscheint über deinen Aufgaben eine Zeile mit der Anzahl und einer Beschreibung der Aktion. Dazu gibt es **Einschalten** und **Nein danke**.

Spam aufräumen wird auf dieselbe Weise angeboten, wenn du in einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. **Einschalten** fügt die Routine wie hier über **Hinzufügen** hinzu. Mit **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du schon hattest, wird ohnehin nicht erneut angeboten.

**Newsletter aufräumen** erstellt für jeden Bereich (Arbeit und privat) eine Aufgabe mit den Newslettern des letzten Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** auswählen. Zum Abmelden wird der Link zum Ein-Klick-Abmelden verwendet oder, wenn der Mailversand aktiviert ist, eine Abmelde-Mail von deiner Adresse gesendet. Andernfalls meldet The Machine dich über die Seite des Newsletters in ihrem eigenen Browser ab. Falls dort eine Anmeldung, ein Captcha oder eine Auswahl nötig ist, musst du dich darum kümmern. In der Zeile steht der Grund, außerdem **Abmeldeseite öffnen**.

Wenn du keine Aufgaben aus einer Mailingliste möchtest, ihre Mails aber behalten willst, sag im Chat zu einer Mail daraus: „Aus dieser Liste muss nichts zu einer Aufgabe werden.“

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group kamen, werden dem Absender zugeordnet und melden dich nie von der Gruppe ab. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt für jeden Bereich eine Aufgabe mit Mails von unbekannten Absendern, die wie Spam aussehen. Bei jeder Mail kannst du **Spam** oder **Kein Spam** auswählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam normalerweise erkannt wird, bevor du ihn siehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie noch offen ist.

Bei Gmail mit Nur-Lesezugriff, wie auf einer gehosteten Machine, kann die Routine Mails nicht in den Spam verschieben. Dort führt **Spam** über einen Link zu Gmail, wo du die Mail als Spam markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

Unbekannt bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group kamen, werden dem Absender zugeordnet, nicht der Gruppe.

Bei einem Absender, für den du **Kein Spam** gewählt hast, wirst du in diesem Postfach nicht noch einmal gefragt. Wenn eine Mail eines Absenders, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach ankommt, erscheint sie in der nächsten Aufgabe als **Schon einmal als Spam markiert**. **Spam** ist bereits ausgewählt. Ein Tippen bestätigt die Auswahl.

**Spam** verschiebt nur diese Mail, niemals den Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschoben hast, helfen der Routine außerdem, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du es in der Aufgabe bestätigst oder in [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um zuerst die Mail zu lesen. Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Bei Spam aufräumen werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass du die Mail geöffnet hast.

Absender, über die du entschieden hast, werden nicht erneut abgefragt. Gibt es an einem Tag weder Newsletter noch Spam, wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du über alle Absender entschieden hast, steht in der Aufgabe, dass sie abgeschlossen ist. Außerdem gibt es **Als erledigt markieren**.

**Tägliche Zusammenfassung** wählt einmal am Tag in einer Aufgabe die wenigen Newsletter-Inhalte aus, die deine Zeit wert sind. Bei jedem steht in einem Satz, warum er für dich relevant ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, keine Mails von Personen, Quittungen oder Absender, von denen du dich abgemeldet hast, und nichts, was du bereits gelesen hast. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, mit einem Stern markierst oder ungelesen archivierst, und anhand von **Mehr davon** und **Weniger davon** bei jeder Auswahl. Auf der Routinenkarte stehen die ausgewählten Themen unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Es wird nie eine Benachrichtigung gesendet.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Es gibt ein Tageslimit, damit die Nutzung günstig bleibt. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Formulierungen änderst, läuft sie wie jede andere Routine mit deinen Vorgaben.

**Geburtstage** erstellt für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe. Gemeint sind Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person gibt es einen kurzen Grußentwurf in dem Kanal, den du normalerweise mit ihr nutzt, zum Beispiel im WhatsApp-Chat oder im E-Mail-Thread, und zwar in ihrer Sprache. Der Gruß wird nur gesendet, wenn du ihn selbst verschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern (Geburtstagstermine und dem Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie dem Geburtstagskalender von Outlook), deinen Google-Kontakten auf einer selbst gehosteten Machine und einem Datumsfeld namens „Birthday“ bei einer Person im Graph. Wenn in keiner dieser Quellen ein Geburtstag steht, wird im Ergebnis **Noch keine Geburtstagsinfos** angezeigt und erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald Geburtstage aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Sie zeigt an, wie viele Einträge sie gefunden hat und welche Personen im Graph anhand von Vor- und Nachnamen zugeordnet wurden. Namen, die mehreren Personen zugeordnet werden können, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der einzelnen Personen übernommen. Bei Personen ohne Foto wird auch ihr Facebook-Profilbild hinzugefügt. Ein Geburtstag oder Bild, das du dort selbst festgelegt hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts geändert.

Die Routine liest die Seite nicht von selbst noch einmal aus. Tippe dafür in der Aufgabe auf **Erneut importieren**. Im Browser musst du bei Facebook angemeldet sein. Falls nicht, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite automatisch aus. The Machine meldet dich nie selbst an.

Freunde, die niemandem in deinem Graph zugeordnet werden können, werden mit einigen Namen gezählt. Mit **Alle als persönliche Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern. Jede Person erhält ihren Namen und Geburtstag und wird nie mit einer Work Fleet geteilt. Namen, die bereits jemand im Graph hat oder die jemand hatte, den du endgültig gelöscht hast, werden übersprungen. Geburtstagserinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen und fasst deine Abos in einer Aufgabe zusammen. Für jedes Abo stehen die Kosten, der nächste Abbuchungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Bei einem behaltenen Abo wirst du nicht erneut gefragt, außer der Preis ändert sich. Mit **Kündigen** wird die Kündigungsseite des Anbieters geöffnet oder ein Kündigungsentwurf erstellt. Dieser wird nur gesendet, wenn du ihn selbst verschickst. Zwischen den monatlichen Läufen prüft die Routine jeden Tag, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird, und erstellt dann eine Aufgabe.

Wenn die Kündigung auf der Website des Anbieters erledigt werden soll, etwa indem du zu einem kostenlosen Tarif wechselst, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine erledigt es in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. (Siehe [Ausführen](do-it.md).)

**In Kontakt bleiben** erinnert dich von Zeit zu Zeit daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste die Personen auswählen, mit denen du über Monate hinweg selbst hin und her geschrieben hast. Tippe auf **Jemand anderes**, um anhand eines Namens oder einer Adresse nach anderen Personen in deinem Graph zu suchen. Mit der Eingabetaste wird der beste Treffer hinzugefügt, mit Esc wird die Suche geschlossen. Arbeitskontakte und Kollegen erscheinen dort nicht. Entferne Personen mit ×.

Eine Erinnerung kommt nur, wenn du deutlich länger als sonst nicht mit der Person gesprochen hast und es einen konkreten Gesprächsanlass gibt: Neuigkeiten, die sie geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird kurz nach diesem Datum zusammen mit den neuesten Nachrichten erneut geprüft. Die Aufgabe enthält den Grund und einen kurzen Nachrichtenentwurf in dem Kanal, den du normalerweise mit der Person nutzt, und zwar in ihrer Sprache. Er wird nur gesendet, wenn du ihn selbst verschickst. Gibt es nichts zu sagen, wird keine Aufgabe erstellt.

Es werden höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat gesendet. Personen, mit denen du kürzlich gesprochen hast, erhalten keine Erinnerung. Mit **Nicht nötig** wird die nächste Erinnerung an diese Person weiter hinausgeschoben. Jedes Mal verlängert sich der Abstand weiter.

Die Routine sendet nie eine Benachrichtigung und bleibt immer Personal: Sie wird nie mit einer Work Fleet geteilt, basiert nie auf Arbeit (also auf Inhalten deiner Work-Konten oder auf einem Versprechen oder Fakt über die Arbeit) und erstellt den Entwurf in einer Unterhaltung außerhalb der Arbeit, wenn es eine gibt.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Gebrauchtwarenplattform wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Suchergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du eigene Filter ergänzen, zum Beispiel „unter 300, höchstens 30 km entfernt, keine Angebote mit ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für eine weitere Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das diese Filter erfüllt, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung und den Verkäufer anhand seiner Bewertungen, Sterne und Kontodauer. Die guten Angebote kommen in eine gemeinsame Aufgabe. Für jedes gibt es ein Foto, den Titel, den Preis und ein kurzes Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, kommen neue Fundstücke oben hinzu, der Zähler steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück eine neue Aufgabe startet. Ein Lauf ohne gute Angebote ändert nichts.

Die Routine geht sparsam und rücksichtsvoll vor: pro Lauf wird die Suche einmal gelesen, höchstens 6 Angebote werden mit einer Pause dazwischen geöffnet und über alle deine Suchen hinweg werden höchstens 40 Angebote pro Tag geprüft. Jede Prüfung besteht aus einer kurzen Frage an deine KI und einem Foto. Beim ersten Lauf werden die neuesten Angebote geprüft und der Rest als bereits gesehen erfasst. Bei späteren Läufen werden nur neue Angebote berücksichtigt.

Wenn die Website eine Anmeldung verlangt, eine Bot-Prüfung anzeigt oder das Auslesen verhindert, wird eine Aufgabe erstellt. Mit **Öffnen** kannst du die Seite im Browser von The Machine ansehen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Lauf wird die Seite erneut gelesen. The Machine meldet dich nie selbst an und löst keine Prüfungen für dich. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Routinenkarte kannst du eine neue Adresse oder Filter eingeben. Mit **Zeitpunkt ändern** kannst du einen anderen Rhythmus einstellen, etwa „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich ist, dass ein Produkt bald wieder fällig ist, erstellt die Routine eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem Zeitpunkt deines letzten Kaufs.

Mit **Im Geschäft zur Kasse gehen** wird [der Bezahlvorgang des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine eine Übereinstimmung bestätigen kann. Andernfalls wird die Artikelseite geöffnet. Prüfe die Bestellung und bezahle auf der Seite des Shops. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Bei einem Einzelkauf oder ungewöhnlich langen Abständen wird keine Aufgabe erstellt. Zurzeit werden Shops berücksichtigt, die Shopify nutzen. Deine KI liest nur neue Bestellmails dieser Shops und stellt pro Lauf eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Zusammenhängen, die erst sichtbar werden, wenn mehrere Threads zusammen betrachtet werden. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht die Lösung, oder ein Familientermin fällt mit einer Buchung zusammen.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede zitiert die Nachrichten, die miteinander verknüpft wurden, und enthält einen fertigen Entwurf oder Plan. Arbeit und Personal werden nie vermischt. Bei einem schwachen Zusammenhang, einem Datum in der Vergangenheit oder einem Thema, das bereits von einer Aufgabe abgedeckt wird, entsteht keine Aufgabe. Threads, die einmal miteinander verknüpft wurden, werden nicht noch einmal verknüpft. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. So stellt die Routine deiner KI pro Woche nur einige kurze Fragen. Mit **Jetzt ausführen** wird sie sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt, was die Routine erstellen würde, ohne Aufgaben anzulegen.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren, in deinen Mails und Chats (Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und mehr) und auch über diese hinweg. Eine WhatsApp-Nachricht kann zum Beispiel ändern, was eine Mail vor Monaten ausgesagt hat. Arbeit und Personal werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar. Sie erscheint nur auf Machines, auf denen sie aktiviert wurde, unter „Vorlagen“.

Ein veröffentlichtes Feature könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr zutrifft.

In einer Aufgabe steht klar, was sich im Vergleich wozu geändert hat, zum Beispiel „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail vom März stand, dass er noch fehlte“ oder „deine WhatsApp-Nachricht vom März“. Dazu gibt es beide Nachrichten und einen Entwurf oder Vergleich.

Es wird nichts automatisch verschickt. Nachfragen, Jahrestage, Newsletter und Neuigkeiten ohne Änderung führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn ein weiteres Update eingeht. Es wird nur eine Stichprobe geprüft und es werden höchstens vier Aufgaben pro Woche erstellt. Deshalb kann ein Treffer übersehen werden. Mit **Stoppen** wird die Prüfung beendet.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die deine Arbeit verändern könnten: einem passenden Förderprogramm oder einer Frist, einer Regel, die sich auf ein Projekt auswirkt, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Routine berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Interessen für die Zusammenfassung. Häufig findet sie nichts. Dann wird keine Aufgabe erstellt.

Arbeit und Personal werden getrennt betrachtet. Jeder Fund wird dort als unaufdringliche Aufgabe mit einer kurzen Begründung und Links zu den Quellen angezeigt. Die Routine sucht dasselbe Thema nicht zweimal pro Woche und zeigt dir dieselbe Seite nicht zweimal. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Aufgaben zum selben Thema verhindern weitere. Mit **Ausführen** wird bei einem Fund nur gelesen und ein Entwurf erstellt. Anmelden oder etwas senden geschieht erst mit deiner Zustimmung.

Bei der Suche werden ausschließlich einfache englische Suchbegriffe, Begriffe aus deinen Zusammenfassungsthemen sowie dieses oder das nächste Jahr verwendet, etwa „small software firm innovation grant“. Alle anderen Angaben werden weggelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach die Routine sucht. Sie läuft aber weiterhin mit ihrem eigenen Code, und diese Formulierungen ändern nie, welche Angaben eine Suche senden darf.

Die Suchen laufen über die Websuche, die deine Machine bereits verwendet. Für jeden Lauf gibt es ein Limit für Suchen und KI-Nutzung. Bei Erreichen des Limits wird der Lauf beendet.

Solange die Routine einer Vorlage deren Formulierungen verwendet, läuft sie mit ihrem eigenen Code und ohne deinen KI-Tarif. Spam aufräumen listet zum Beispiel zuerst neue Mails von unbekannten Absendern mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn solche Mails vorhanden sind. In Kontakt bleiben fragt nur nach den ein oder zwei Personen, die die Routine ausgewählt hat. Ein neuer Name ändert daran nichts. Sobald du die Formulierungen änderst, läuft die Routine wie jede andere mit deinen Vorgaben.

Newsletter aufräumen und Spam aufräumen erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Eine bearbeitete Geburtstagsroutine zeigt ihr Ergebnis und höchstens einen Entwurf an, statt eine Aufgabe pro Person zu erstellen. Mit **Zurück zur Vorlage** unter **Bearbeiten** werden die ursprünglichen Formulierungen wiederhergestellt.

## Was eine Routine tut

Zum festgelegten Zeitpunkt liest deine Machine, was sie benötigt, zum Beispiel deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Für jedes Ergebnis steht dort **Bereit**, **Nichts Neues** mit einer Begründung oder **Hat nicht geklappt** mit einer Begründung. Ein Lauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, niemals als erledigt.

Routinen lesen nur: Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden, beantworten und veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie im Gelesenen oder über eine Suche gefunden haben, einfache Webadressen und bekannte Websites. Nie öffnen sie eine Adresse, die eigens erstellt wurde, um Gelesenes zu übertragen. Nur eine Vorlage ändert Mails, und auch nur, was du in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine einen Beitrag oder eine Nachricht erstellen soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, etwa **Würde auf X veröffentlicht werden:**. Nach einem echten Lauf erhältst du den Entwurf als Aufgabe zur Freigabe. Bei einem Testlauf wird er nur angezeigt.

Der Name der Aufgabe beschreibt, worum es geht und wohin sie gehört. Unter dem Namen öffnet **Aus deiner Routine** die Routine. Die Schaltfläche benennt den nächsten Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du kannst ihn direkt im Ergebnis veröffentlichen. Wenn The Machine das nicht für dich übernehmen kann, öffnet die Schaltfläche dort die entsprechende Seite.

Die Aufgabe wird im Bereich des Kontos erstellt, über das die Nachricht oder der Beitrag versendet wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Sie muss deshalb nicht verschoben werden.

Ein Lauf kann deine aktivierten [Skills](skills.md) verwenden, die anhand der Routine ausgewählt werden. Nur passende Skills werden vollständig gelesen. Die verwendeten Skills stehen im Ergebnis unter **Verwendet:**. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb aller Vorschläge. Lange Ergebnisse werden zunächst als kurze Vorschau angezeigt. Mit **Mehr anzeigen** oder durch Tippen auf die Vorschau wird das ganze Ergebnis geöffnet.

Jeder Lauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Lauf kann deine Machine selbst ein Rezept für immer gleiche Leseschritte erstellen, etwa dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei späteren Läufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch die relevanten Inhalte aus und formuliert das Ergebnis. So werden weniger Tokens verbraucht. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest und repariert der Lauf es selbst. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Läufe nicht nachgeholt. Nur der neueste Lauf wird einmal ausgeführt. Jeder Termin wird nur einmal ausgeführt, auch nach einem Neustart.

Routinen laufen nacheinander und warten, wenn das Nutzungskontingent deines KI-Tarifs niedrig ist, wie bei allen Hintergrundaufgaben. Mit **Jetzt ausführen** wird die Routine sofort vor den geplanten Läufen gestartet. Das Ergebnis erscheint auf der Karte, sobald es fertig ist. Wenn ein Lauf hängen bleibt oder an diesem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Lauf wird es erneut versucht.

## Routine ändern oder beenden

Die Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** änderst du den Namen und die Aufgabe. Der Zeitpunkt und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du den Rhythmus in eigenen Worten angeben, zum Beispiel „jeden Werktag um 8“. Bei beiden Optionen gibt es **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb abbrechen.

Mit **Ausprobieren** unter **Bearbeiten** wird die Routine einmal mit den neuen Formulierungen ausgeführt und das Ergebnis dort angezeigt. Bis du **Speichern** auswählst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Läufe angehalten, bis du auf der Karte **Fortsetzen** auswählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Läufe werden nicht nachgeholt. Mit **Stoppen** wird eine Routine dauerhaft beendet.

Es können bis zu 20 Routinen eingerichtet werden, auch wenn einige pausiert sind. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** auswählst oder im zugehörigen Chat schreibst und deine Anmerkung für alle Läufe gelten soll, etwa „Verwende nie Emojis“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint in der Aufgabe und im Chat unter der Antwort. Es wird angezeigt, was sich an den Formulierungen der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Wenn du nur den aktuellen Entwurf korrigierst, wird diese Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript: Beschreibe in deinen eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Für erfahrene Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dafür im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** zeigt die Skriptschritte erst an, wenn eine Routine welche hat. Mit **Daten holen** wird zuerst ein Befehl ausgeführt, und zwar in seinem Ordner oder, wenn kein Ordner angegeben ist, in deinem persönlichen Ordner. Die Ausführung ist auf die angegebene Zahl von Sekunden begrenzt. Die Ausgabe des Befehls wird an den Lauf weitergegeben. Wenn keine Formulierungen vorliegen, wird die Ausgabe zum Ergebnis.

Wenn zwei Läufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert, ein Befehl oder Ordner nicht vorhanden oder unzugänglich oder eine Suchseite nicht verfügbar ist. Wenn ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Läufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Zeitüberschreitungen im Browser und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei Fehlversuchen.

Mit **Prüfung** wird das Ergebnis nach dem Lauf als Eingabe übergeben. Wenn der Schritt mit einem Fehler endet, wird im Lauf **Hat nicht geklappt** mit der Meldung der Prüfung angezeigt. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer einzelnen Zeile und wird ohne Shell ausgeführt. Pipes und Variablen sind nicht möglich. Die Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt, und du wirst darauf hingewiesen. Es wird trotzdem nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Ein Skriptschritt sollte deshalb nur lesen.

## Aus deinen OpenClaw-Aufträgen

Wenn du früher in OpenClaw geplante Aufträge erstellt hast, liest deine Machine sie aus, ändert sie aber nie. Passende Aufträge werden dir unter **Vorgeschlagen** als Routinen angeboten. Jeder Auftrag wurde einmal ausgeführt, sodass du ein echtes Ergebnis siehst.

Deine Korrekturen am Auftrag bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Auftrag ein Skript ausgeführt oder die von einem Skriptauftrag gesammelten Daten gelesen hat, wird das als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird dieser Auftrag nie wieder angeboten. Ein Auftrag, der dich an etwas erinnert hat, wird stattdessen unter „Aufgaben“ als Angebot für eine wiederkehrende Aufgabe angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn wie jede Routine über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ anpassen. Mit **Erneut ausführen** wird die Routine jetzt mit den aktuellen Formulierungen ausgeführt, damit du neuere Ergebnisse siehst, etwa nach einem ruhigen Wochenende. Sie liest nur, läuft einmal pro Tippen und ersetzt das vorherige Ergebnis durch das neue.

Wenn der Chat einer Aufgabe zuvor einen solchen Auftrag für dich erstellt hat, wird er ebenfalls unter **Vorgeschlagen** angeboten und mit der Aufgabe verknüpft. Mit **Hinzufügen** wird der alte Auftrag gleichzeitig ausgeschaltet, damit nichts doppelt läuft.

Es können höchstens drei weitere Vorschläge gleichzeitig warten. Nach einer Woche erfolgreicher Läufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Anhand deiner Aktivitäten

Deine Machine erkennt auch regelmäßige Aufgaben und bietet sie dir unter **Vorgeschlagen** als Routine an, auch ohne OpenClaw. Dabei sucht sie nach:

- derselben Aufforderung mindestens dreimal hintereinander, etwa „Fasse jeden Montag die offenen Support-Tickets zusammen“;
- einer Mail, die du regelmäßig verschickst, zum Beispiel einem wöchentlichen Bericht an dein Team;
- Newslettern und Update-Mails, die jede Woche eingehen;
- einem aktiven Slack-Kanal, in dem andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart das Weiterleiten;
- derselben Anfrage, die du regelmäßig beantwortest, etwa einer monatlichen Freigabe für dieselbe Person.

Jeder Vorschlag beschreibt, was die Routine erkannt hat, etwa „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Zusammenfassung fürs Team, ein Briefing vor einem wöchentlichen Gespräch, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Dinge, die speziell für dich und eindeutig nützlich sind: eine Nachrichtenzusammenfassung nur zu deinen eigenen Newslettern, niemals eine allgemeine. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und zeigt höchstens einen neuen Vorschlag pro Woche an. Es wird keine Benachrichtigung gesendet. Mit **Nein danke** wird der Vorschlag nicht erneut angezeigt. Weitergeleitete und beantwortete Nachrichten bleiben bei dem Konto, von dem aus sie gesendet wurden. Work und Personal werden nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Entscheidend ist, wer die Arbeit jedes Mal erledigt. Wenn du sie erledigst, bringt eine [wiederkehrende Aufgabe](recurring.md) sie zurück. Wenn deine Machine sie erledigt, ist es eine Routine, auch wenn du den Entwurf noch freigibst. Wenn du im Chat danach fragst, wird die passende Option ausgewählt. Verwende eine wiederkehrende Aufgabe für „Miete am Ersten bezahlen“ und eine Routine für „Sag mir jeden Freitag, welche Deals sich nicht mehr bewegen“.
