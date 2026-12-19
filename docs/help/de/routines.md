---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine selbstständig und regelmäßig erledigt, zum Beispiel montags eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, routines_app.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, birthdays_app.py, birthdays_facebook.py, birthdays_facebook_app.py, reading_digest.py, reading_digest_app.py, subscriptions.py, subscriptions_app.py, stay_in_touch.py, stay_in_touch_app.py, secondhand.py, secondhand_app.py, reorder.py, reorder_app.py, discoveries.py, discoveries_app.py, opportunities.py, connect_dots_app.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: f778e30313d2c38d
---
## Eine Routine erstellen

Öffne **Routinen** in der Seitenleiste und beschreibe in einer Zeile, was die Routine wann tun soll: „jeden Montag um 9 Uhr meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Klicke dann auf **Hinzufügen**.

Wenn du keine Uhrzeit angibst, läuft sie um 8:00 Uhr. Maßgeblich ist die Uhr deiner Machine. Beim ersten Lauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Testlauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** wird die Routine anschließend regelmäßig ausgeführt, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwirfst du sie.

## Wenn etwas passiert

Eine Routine kann auch starten, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann das Ereignis, setze ein Komma und nenne die Aufgabe: „immer wenn ein Kunde einen Fehler meldet, auf GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung hinzufügen: „immer wenn eine Rechnung eingeht, nur wenn sie über 1.000 liegt, in mein Sheet eintragen“.

Beim Testlauf wird **Anhand des Verlaufs testen** ausgeführt. Dabei werden die Nachrichten der letzten 14 Tage aufgelistet, die die Routine gestartet hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang werden die neuesten Nachrichten geprüft, höchstens ein paar Hundert. Die Routine zeigt an, wie weit zurück sie damit kommt. Wenn deine Nachrichten erst später beginnen, etwa weil du gerade erst ein Postfach verbunden hast, zeigt sie, ab wann Nachrichten verfügbar sind. Über **Anhand des Verlaufs testen** auf der Routinekarte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Rhythmus.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine dann tatsächlich für die neueste gefundene Nachricht ausgeführt. Das Ergebnis zeigt, was gelesen und ausgelassen wurde. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** kannst du eine weitere Nachricht verwenden.

Damit eine Routine auf diese Weise einen Skill ausführt, wähle unter „Learning“ > „Skills“ für den Skill **Ausführen, wenn …**. Auf der Karte wird der Skill genannt.

Die Routine berücksichtigt Mails und Chats, sofern du nicht ausdrücklich einen Dienst („auf Slack“, „per Mail“) oder Besprechungen („eine Besprechungseinladung“) nennst. Gib eine Adresse oder Domain an („alle bei acme.com“), wenn du nur diese beobachten möchtest. Nenne ein Unternehmen, Work oder Personal, um den Bereich einzugrenzen.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen der Routine eingehen. Importierte Nachrichten, die beim ersten Verbinden eines Kontos hinzukommen, deine eigenen Nachrichten und alles, was The Machine erstellt hat, etwa ein Entwurf einer Routine, lösen sie nie aus.

Jeder Lauf bleibt im Bereich der Nachrichten, die ihn ausgelöst haben: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur, was The Machine dort gelernt hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst werden einfache Kriterien geprüft: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Bewertung erfordert, etwa „meldet einen Fehler“, liest ein kleines KI-Modell die neuen Nachrichten. Sie werden in Stapeln und bis zu einem täglichen Limit geprüft, damit die Kosten niedrig bleiben.

Nachrichten in einer Unterhaltung starten einen Lauf. Eine Unterhaltung, die bereits einen Lauf gestartet hat, löst 12 Stunden lang keinen weiteren aus. Eine Direktnachricht auf Slack zählt als eine Unterhaltung, ein Channel wird anhand seiner Threads ausgewertet. Eine neue Antwort eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht. Das kleine Modell liest diese Antwort. Wenn ein Lauf noch nicht abgeschlossen ist, werden die neuen Nachrichten darin berücksichtigt.

Auf der Karte siehst du, wie viele Läufe die Routine pro Tag startet: bis zu 50, sofern du keine andere Zahl festlegst. Unter „Zeitpunkt ändern“ findest du „Läufe pro Tag“: 20, 50, 100 oder „Unbegrenzt“. Sobald das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und es wird gezählt, wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, läuft die Routine sofort wieder.

Auch bei „Unbegrenzt“ gelten das tägliche Limit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem gilt für jede Routine ein eigenes tägliches Nutzungslimit. Ist dieses aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem Rhythmus und einer Formulierung wie „immer wenn …“. Mit **Pausieren** wird die Routine angehalten. Nach **Fortsetzen** beginnt sie wieder mit den Nachrichten, die ab dann eingehen.

## Vorlagen

Unter **Vorlagen** am unteren Rand von Routinen kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie läuft sofort einmal und danach jeden Morgen um 7:30 Uhr. „Spam aufräumen“ läuft jede Stunde, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“, „Was hat sich geändert?“ und „Entdeckungen“ einmal pro Woche, „Abos und Testphasen“ einmal pro Monat. Auf der Karte steht wie bei jeder Routine ihre Beschreibung. Mit **Bearbeiten** kannst du die Beschreibung oder den Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist, also mindestens 25 Newsletter von mindestens 5 Absendern pro Woche, erscheint über deinen Aufgaben eine Zeile mit der Anzahl und einer Beschreibung der Aktion. Dazu gibt es **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn du in einer Woche mindestens 5 Mails manuell in den Spam verschoben hast. Mit **Einschalten** wird die Routine wie hier mit **Hinzufügen** hinzugefügt. Nach **Nein danke** wird sie nicht erneut angeboten. Das gilt auch für Vorlagen, die du schon einmal abgelehnt hast.

**Newsletter aufräumen** erstellt pro Bereich, also für Work und Personal, eine Aufgabe mit den Newslettern des letzten Tages. Bei jedem Newsletter kannst du **Behalten** oder **Abmelden** wählen. Zum Abmelden verwendet die Routine den Ein-Klick-Link des Newsletters oder, wenn das Senden aktiviert ist, eine Abmelde-Mail von deiner Adresse. Andernfalls meldet The Machine dich auf der Seite des Newsletters in ihrem eigenen Browser ab. Wenn du dich dafür anmelden, eine Captcha-Prüfung lösen oder eine Auswahl treffen musst, liegt das bei dir. In der Zeile steht der Grund, zusammen mit **Abmeldeseite öffnen**.

Wenn du keine Aufgaben aus einer Liste erhalten, die Mails aber behalten möchtest, schreib im Chat zu einer Mail aus der Liste: „Aus dieser Liste braucht nichts eine Aufgabe“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, werden unter dem Namen der schreibenden Person aufgeführt. Die Gruppe wird nie abgemeldet. Wenn der Absender keine eigene Abmeldung anbietet, steht in der Zeile **Selbst abmelden**.

**Spam aufräumen** erstellt pro Bereich eine Aufgabe mit Mails von unbekannten Absendern, die wie Spam aussehen. Bei jeder Mail kannst du **Spam** oder **Kein Spam** wählen. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft jede Stunde, sodass Spam normalerweise schon erkannt ist, wenn du nachsiehst. Neuer Spam kommt zur selben Aufgabe hinzu, solange sie offen ist.

Bei einer nur lesbaren Gmail-Verbindung, wie auf einer gehosteten Machine, können Mails nicht in den Spam verschoben werden. Dort wird mit **Spam** ein Link angezeigt, über den du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, zeigt die Vorlage **Mail verbinden** statt **Hinzufügen**.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Eine Mail mit „Re:“ zählt nur dann als Unterhaltung, wenn du in dem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingegangen sind, zählen unter dem Namen der schreibenden Person, nie unter dem der Gruppe.

Ein Absender, den du als **Kein Spam** markiert hast, wird in diesem Postfach nicht erneut abgefragt. Wenn eine Mail von einem Absender, den du in der Aufgabe oder im Postfach als Spam markiert hast, wieder in diesem Postfach landet, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert**. **Spam** ist dann bereits ausgewählt. Ein Tippen genügt zur Bestätigung.

**Spam** verschiebt nur diese Mail, nie die übrigen Mails der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst in den Spam verschiebst, helfen der Routine ebenfalls, ähnliche Mails zu erkennen.

Es wird nichts geändert, bis du es in der Aufgabe bestätigst oder im [Talk](talk-live.md) zustimmst. Tippe auf einen Absender, um die Mail zuerst zu lesen: Sie bleibt ungelesen und es wird nichts geändert. Einen Newsletter kannst du lesen, während seine Bilder geladen werden. Bei „Spam aufräumen“ werden Bilder aus dem Web nicht geladen, damit der Absender nicht sieht, dass du die Mail geöffnet hast.

Absender, für die du dich entschieden hast, werden nicht erneut abgefragt. Wenn an einem Tag keine Newsletter oder Spam eingehen, wird keine Aufgabe erstellt. Diese Aufgaben lösen nie eine Benachrichtigung aus.

Sobald du dich für alle Absender entschieden hast, steht in der Aufgabe, dass sie abgeschlossen ist. Außerdem wird **Als erledigt markieren** angezeigt.

**Tägliche Zusammenfassung** wählt einmal am Tag die wenigen Newsletter-Beiträge aus, die deine Zeit wert sind, und fasst sie in einer Aufgabe zusammen. Zu jedem Beitrag steht in einer Zeile, warum er für dich relevant ist. Tippe darauf, um die Mail zu lesen, oder verwende **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, nie Mails von Personen, Quittungen, Mails von abgemeldeten Absendern oder bereits gelesene Mails. Wenn nichts hervorsticht, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand der Inhalte, die du öffnest, mit einem Stern markierst oder ungelesen archivierst, und anhand von **Mehr davon** und **Weniger davon** bei den ausgewählten Beiträgen. Die Themen, nach denen sie auswählt, stehen auf der Routinekarte unter **Mehr zu** und **Weniger zu**. Entferne ein Thema mit × oder füge eigene hinzu. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Es wird nie eine Benachrichtigung gesendet.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage, mit einem Tageslimit, damit die Kosten niedrig bleiben. Mit **Zeitpunkt ändern** legst du die Uhrzeit fest. Sobald du die Beschreibung änderst, läuft sie wie jede andere Routine mit deiner Formulierung.

**Geburtstage** erstellt für jede Person, der du nahestehst und die heute Geburtstag hat, eine Aufgabe. Das sind Personen, denen du selbst schreibst, etwa Freunde, Familie und regelmäßige Kontakte. Für jede Person wird ein kurzer Gruß in der Sprache der Person dort entworfen, wo ihr normalerweise schreibt, etwa in ihrem WhatsApp-Chat oder in eurem Mailverlauf. Der Gruß wird nur gesendet, wenn du ihn selbst abschickst. An Tagen ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern: Geburtstagsereignisse und der Geburtstagskalender von Google werden jeden Morgen gelesen, auch wenn sie nicht synchronisiert sind. Dazu kommt der Geburtstagskalender von Outlook, deine Google-Kontakte auf einer selbst gehosteten Machine und ein Datumsfeld namens Birthday bei einer Person im Graph. Wenn noch nirgendwo ein Geburtstag eingetragen ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest die Namen und Geburtstage deiner Freunde aus. Sie zeigt, wie viele sie gefunden hat und wer anhand des Vor- und Nachnamens Personen in deinem Graph zugeordnet werden konnte. Namen, die mehreren Personen zugeordnet werden könnten, werden übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der jeweiligen Personen übernommen. Außerdem wird das Facebook-Profilbild gespeichert, wenn eine Person noch kein Foto hat. Ein Geburtstag oder Foto, das du dort festlegst, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts gespeichert.

Der Import wird nicht automatisch wiederholt. Das geht über **Erneut importieren** in der Aufgabe. Im Browser musst du bei Facebook angemeldet sein. Wenn nicht, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, liest die Routine die Seite automatisch aus. The Machine meldet dich nie selbst an.

Freunde, die noch niemand in deinem Graph kennt, werden gezählt und einige ihrer Namen werden angezeigt. Mit **Alle als persönliche Kontakte hinzufügen** kannst du sie auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen, aber nie mit einer Work Fleet geteilt. Personen, deren Namen bereits bei jemandem in deinem Graph stehen oder die du dauerhaft gelöscht hast, werden übersprungen. Geburtstags-Erinnerungen gibt es weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat Quittungen, Rechnungen und Verlängerungsbenachrichtigungen. Deine Abos werden in einer Aufgabe zusammengefasst: Kosten, nächste Abbuchung und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgelistet werden nur Abos, bei denen sich die Routine sicher ist. Wenn nichts gefunden wird, gibt es keine Aufgabe.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Ein behaltenes Abo wird nicht erneut abgefragt, sofern sich der Preis nicht ändert. Mit **Kündigen** wird die Kündigungsseite geöffnet oder ein Entwurf erstellt, in dem du um die Kündigung bittest. Er wird nur gesendet, wenn du ihn selbst abschickst. Zwischen den monatlichen Läufen wird täglich geprüft, ob eine Testphase oder Verlängerung innerhalb der nächsten 7 Tage abgerechnet wird. In diesem Fall wird eine Aufgabe erstellt.

Wenn die Routine etwas auf der Website erledigen soll, etwa den Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung. The Machine erledigt den Auftrag in ihrem Browser. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Infos findest du unter [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich gelegentlich daran, dich bei einer nahestehenden Person zu melden, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du auswählen, wer dazugehört. Dazu gibt es eine kurze Liste von Personen, mit denen du über Monate hinweg regelmäßig selbst in beide Richtungen geschrieben hast. Tippe auf **Jemand anderes**, um eine andere Person in deinem Graph nach Namen oder Adresse zu suchen. Mit Eingabetaste fügst du den besten Treffer hinzu, mit Esc schließt du die Suche. Arbeitskontakte und Kollegen werden nicht angezeigt. Entferne eine Person mit ×.

Eine Erinnerung kommt nur, wenn ihr viel länger als sonst nicht miteinander gesprochen habt und es einen konkreten Gesprächsanlass gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein offenes Versprechen oder eine Nachricht, auf die du nie geantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, wird kurz nach diesem Datum noch einmal mit den neuesten Nachrichten geprüft. Die Aufgabe enthält den Anlass und eine kurze Nachricht in der Sprache der Person, entworfen dort, wo ihr normalerweise schreibt. Sie wird nur gesendet, wenn du sie selbst abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Es werden höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat gesendet. Außerdem gibt es keine Erinnerung für jemanden, mit dem du kürzlich gesprochen hast. Mit **Nicht nötig** wird die nächste Erinnerung für diese Person weiter hinausgeschoben. Bei jeder weiteren Auswahl verlängert sich der Abstand erneut.

Die Routine sendet nie eine Benachrichtigung und bleibt in Personal. Sie wird nie mit einer Work Fleet geteilt, greift nie auf berufliche Inhalte zurück, also auf Inhalte aus deinen Work-Konten oder auf Versprechen oder Fakten zur Arbeit, und erstellt den Entwurf außerhalb der Arbeit, wenn ihr dort eine Unterhaltung habt.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Secondhand-Website wie Marktplaats, Vinted, eBay oder Facebook Marketplace. Richte dort die Suche mit den gewünschten Filtern ein, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten ergänzen, etwa „unter 300, höchstens 30 km entfernt, keine Angebote ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Inseraten, die sie noch nicht gesehen hat. Preis, Entfernung und ausgeschlossene Begriffe werden zuerst mit einfachem Code geprüft.

Jedes neue Inserat, das die Filter erfüllt, wird geöffnet. Deine KI bewertet anhand des Fotos und der Beschreibung den Zustand und anhand von Bewertungen, Note und Alter des Kontos die Verkäuferin oder den Verkäufer. Gute Treffer kommen in eine Aufgabe. Jeder Eintrag enthält Foto, Titel, Preis und eine kurze Bewertung. Tippe darauf, um das Inserat im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, kommen neue Treffer oben hinzu. Die Anzahl erhöht sich und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Wenn du die Aufgabe als erledigt markierst, beginnt mit dem nächsten Treffer eine neue. Ein Lauf ohne passende Angebote ändert nichts.

Die Routine geht sparsam vor und hält sich zurück: Pro Lauf wird die Suche einmal gelesen, höchstens 6 Inserate werden mit Pausen dazwischen geöffnet und über alle deine Suchen hinweg werden höchstens 40 Inserate pro Tag geprüft. Bei jeder Prüfung stellt die Routine deiner KI eine kurze Frage und verwendet dafür ein Foto. Beim ersten Lauf werden die neuesten Inserate geprüft und die übrigen als gesehen markiert. Spätere Läufe erfassen dann nur neue Inserate.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen blockiert, informiert dich eine Aufgabe darüber. Mit **Öffnen** kannst du die Seite im Browser von The Machine aufrufen. Melde dich dort selbst an oder löse die Prüfung. Beim nächsten Lauf wird die Seite erneut gelesen. The Machine meldet dich nie an, löst nie eine Prüfung für dich und kontaktiert, bietet oder kauft nie etwas von einer Verkäuferin oder einem Verkäufer.

Mit **Suche ändern** auf der Routinekarte kannst du eine neue Adresse oder Filter festlegen. Mit **Zeitpunkt ändern** lässt sich ein anderer Rhythmus einstellen, etwa „alle 6 Stunden“.

**Nachbestellungen** liest in deinen Mails Bestellbestätigungen von Onlineshops und erkennt, was du immer wieder kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn es wahrscheinlich wieder Zeit für eine Bestellung ist, wird eine Aufgabe mit dem Artikel, dem Geschäft, dem letzten Preis und dem Datum des letzten Kaufs erstellt.

**Im Geschäft zur Kasse gehen** öffnet [den Checkout des Geschäfts](shop.md) mit demselben Artikel und derselben Menge, wenn The Machine die Übereinstimmung bestätigen kann. Andernfalls wird die Artikelseite geöffnet. Prüfe die Angaben und bezahle auf der Website des Geschäfts. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in einem regelmäßigen Abstand. Deshalb wird bei einem Einzelkauf oder einer ungewöhnlich langen Pause keine Aufgabe erstellt. Zurzeit liest sie Bestellungen von Shops, die Shopify verwenden. Deine KI liest nur neue Bestellmails von diesen Shops und stellt pro Lauf eine kurze Frage. Diese Aufgaben lösen nie eine Benachrichtigung aus. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** liest einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Arbeit, die erst sichtbar wird, wenn einzelne Threads zusammengenommen werden. Zum Beispiel melden drei Kunden denselben Fehler und ein anderer Thread enthält die Lösung. Oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede enthält die zusammengeführten Nachrichten sowie einen Entwurf oder einen Vorschlag. Work und Personal werden nie vermischt. Bei einem schwachen Zusammenhang, einem bereits vergangenen Datum oder wenn ein Thema schon von einer Aufgabe abgedeckt wird, wird keine Aufgabe erstellt. Threads, die einmal zusammengeführt wurden, werden nicht erneut kombiniert. Wenn eine Woche nichts Eindeutiges ergibt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur dann erneut, wenn eine neue Nachricht eingeht. Eine Woche kostet deine KI daher nur ein paar kurze Abfragen. Mit **Jetzt ausführen** kannst du sofort prüfen. **Ausprobieren** unter **Bearbeiten** zeigt, was erstellt würde, ohne Aufgaben anzulegen.

**Was hat sich geändert?** vergleicht einmal pro Woche neue Mails mit älteren Mails im selben Postfach. Die Funktion ist noch nicht für alle verfügbar. Sie wird nur auf Machines unter „Vorlagen“ angezeigt, auf denen sie aktiviert wurde. Eine ausgelieferte Funktion könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine erklärte Entscheidung könnte auf einer inzwischen überholten Annahme beruhen.

In einer Aufgabe wird klar beschrieben, was sich geändert hat und worauf der Vergleich beruht. Zum Beispiel: „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail vom März hieß es noch, er fehle.“ Dazu werden beide Mails und ein Entwurf oder Vergleich angezeigt.

Es wird nichts automatisch versendet. Nachfragen, Jubiläen, Newsletter und Neuigkeiten ohne Änderung führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn es ein neues Update gibt. Es wird nur eine Auswahl geprüft und es werden höchstens vier Aufgaben pro Woche erstellt. Deshalb kann es vorkommen, dass ein passender Vergleich nicht gefunden wird. Mit **Stoppen** beendest du die Prüfungen.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die dein Handeln beeinflussen könnten: einem Förderprogramm oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Werkzeug für ein Problem in deinen Aufgaben. Die Suche berücksichtigt deine Projekte, Aufgaben, die seit Tagen offen sind, was die Routine über dich gelernt hat und deine Interessen aus der Zusammenfassung. Häufig wird nichts gefunden. Dann gibt es keine Aufgabe.

Work und Personal werden getrennt betrachtet. Jeder Fund erscheint als unaufdringliche Aufgabe im jeweiligen Bereich, mit einer kurzen Begründung und Links zu den Quellen. Dieselbe Sache wird innerhalb einer Woche nie zweimal gesucht oder dieselbe Seite zweimal angezeigt. Eine Auswahl von **Nicht nötig** mit Begründung hilft der Routine, sich anzupassen. Zwei Aufgaben zum selben Thema stoppen die Suche dazu. Mit **Ausführen** wird ein Fund nur gelesen und ein Entwurf erstellt. Eine Anmeldung oder ein Versand wartet auf deine Zustimmung.

Bei einer Suche werden nur einfache englische Wörter, Begriffe aus deinen Zusammenfassungsthemen und das aktuelle oder nächste Jahr gesendet, etwa „small software firm innovation grant“. Alle anderen Angaben werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Geänderte Formulierungen beeinflussen, wonach gesucht wird. Die Routine verwendet aber weiterhin ihren eigenen Code, und die Formulierungen ändern nie, welche Angaben eine Suche senden darf.

Die Suchen laufen über die Websuche, die deine Machine bereits verwendet. Für jeden Lauf gibt es ein Limit für Suchen und KI-Nutzung. Sobald es erreicht ist, wird der Lauf beendet.

Solange eine Routine aus einer Vorlage weiterhin deren Formulierungen verwendet, läuft sie mit ihrem eigenen Code und nicht über deinen KI-Tarif. „Spam aufräumen“ listet neue Mails von unbekannten Absendern zuerst mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es solche Mails gibt. „In Kontakt bleiben“ fragt nur nach den ein oder zwei Personen, die die Routine ausgewählt hat. Sobald du die Formulierung änderst, läuft die Routine wie jede andere mit deinen Worten.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl pro Mail. Eine bearbeitete Routine „Geburtstage“ zeigt ihr Ergebnis und höchstens einen Entwurf, statt eine Aufgabe pro Person zu erstellen. Mit **Zurück zur Vorlage** unter **Bearbeiten** stellst du die ursprünglichen Formulierungen wieder her.

## Was eine Routine tut

Zur festgelegten Zeit liest deine Machine, was sie braucht, zum Beispiel deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Routinen-Seite an. Jedes Ergebnis lautet **Bereit**, **Nichts Neues** mit Begründung oder **Hat nicht geklappt** mit Begründung. Ein Lauf, der ohne Ergebnis endet, zählt als fehlgeschlagen, nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden oder beantworten nichts, posten nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder in einer Suche gefunden haben, sowie einfache Seitenadressen und bekannte Websites. Sie öffnen nie eine Adresse, die eigens erstellt wurde, um gelesene Inhalte zu übertragen. Nur eine Vorlage ändert Mails, und auch das nur, wenn du es in der zugehörigen Aufgabe bestätigst.

Wenn eine Routine am Ende einen Beitrag oder eine Nachricht erstellen soll, erledigt sie alle Schritte bis dahin und zeigt den Entwurf an, zum Beispiel **Würde auf X posten:**. Nach einem echten Lauf erhältst du ihn als Aufgabe zur Freigabe. Ein Testlauf zeigt ihn nur an.

Der Name beschreibt, worum es geht und wo das Ergebnis erscheint. Unter dem Namen öffnet **Aus deiner Routine** die Routine. Die Schaltfläche benennt den jeweiligen Schritt, etwa **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht gepostet. Du kannst ihn über das Ergebnis posten. Wenn The Machine das nicht für dich erledigen kann, öffnet die Schaltfläche die entsprechende Seite.

Die Aufgabe beginnt im Bereich des Kontos, von dem aus sie veröffentlicht wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Sie fragt deshalb nie, ob du die Aufgabe verschieben möchtest.

Ein Lauf kann deinen [aktivierten Skills](skills.md) folgen, passend dazu, was die Routine tut. Nur passende Skills werden vollständig gelesen. Unter **Verwendet:** werden sie im Ergebnis aufgeführt. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen findest du unter **Deine Routinen**, unterhalb möglicher Vorschläge. Lange Ergebnisse werden auf eine kurze Vorschau eingeklappt. Mit **Mehr anzeigen** oder einem Tippen darauf öffnest du das vollständige Ergebnis.

Jeder Lauf kennt das letzte Ergebnis und kann deshalb angeben, was sich seitdem geändert hat.

Nach einem erfolgreichen Lauf kann deine Machine ein Rezept für gleichbleibende Leseaufgaben schreiben, etwa dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Läufen werden diese zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest die Routine die Inhalte selbst und passt das Rezept an. Im Menü ⋯ wird es unter **Erweitert: Skriptschritte** angezeigt.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder ausgelastet war, werden verpasste Läufe nicht nachgeholt. Nur der neueste Lauf wird einmal ausgeführt. Jedes Datum wird auch nach einem Neustart nur einmal ausgeführt.

Routinen laufen nacheinander und warten, wenn dein KI-Tarif nur noch wenig Nutzung zulässt, wie alle Hintergrundaufgaben. **Jetzt ausführen** startet eine Routine sofort, vor den geplanten Läufen. Sobald das Ergebnis bereit ist, wird es auf der Karte angezeigt. Wenn ein Lauf hängen bleibt oder an diesem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Lauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe ändern. Der Rhythmus und die bisherigen Ergebnisse bleiben erhalten. Über **Zeitpunkt ändern** kannst du einen neuen Rhythmus in eigenen Worten festlegen, etwa „jeden Werktag um 8 Uhr“. Beide Ansichten bieten **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder einem Klick außerhalb abbrechen.

Unter **Bearbeiten** kannst du mit **Ausprobieren** die neuen Formulierungen einmal ausführen und das Ergebnis dort anzeigen lassen. Bis du auf **Speichern** tippst, bleibt die Routine unverändert.

Mit **Pausieren** werden die Läufe bis zur Auswahl von **Fortsetzen** auf der Karte angehalten. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Während der Pause verpasste Läufe werden später nicht ausgeführt. Mit **Stoppen** beendest du eine Routine endgültig.

Es können bis zu 20 Routinen gespeichert werden, auch pausierte. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei einer Aufgabe einer Routine **Änderungen anfragen** auswählst oder im Chat eine Änderung erwähnst, die für jeden Lauf gelten soll, etwa „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option erscheint auf der Aufgabe und im Chat unter der Antwort. Du siehst, wie sich die Formulierungen der Routine ändern würden. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Eine Korrektur, die nur diesen Entwurf betrifft, führt zu keinem solchen Angebot.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe in eigenen Worten, was eine Routine tun soll, und deine Machine findet den Rest heraus.

Für erfahrene Nutzerinnen und Nutzer kann eine Routine auch eigene Befehle auf deiner Machine ausführen. Wähle dazu im Menü ⋯ **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn die Routine Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im zugehörigen Ordner ausgeführt, höchstens für die angegebene Anzahl Sekunden. Ist kein Ordner angegeben, wird dein Home-Ordner verwendet. Die Ausgabe des Befehls wird dem Lauf zur Weiterverarbeitung übergeben. Ohne weitere Formulierungen wird sie zum Ergebnis.

Wenn zwei Läufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert ist, ein Befehl oder Ordner fehlt oder nicht zugänglich ist oder eine Suchseite fehlt. Wenn ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Automatische Läufe werden fortgesetzt, sobald die Einrichtung wieder funktioniert. Eine Routine, die du pausiert hast, bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Timeouts und **Nichts Neues** halten eine Routine nicht an. **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Läufen.

Mit **Prüfung** wird das Ergebnis nach dem Lauf als Eingabe verwendet. Wenn die Prüfung mit einem Fehler endet, zeigt der Lauf **Hat nicht geklappt** und den Hinweis der Prüfung an. Ein fehlgeschlagener Befehl unter „Daten holen“ wird genauso angezeigt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt: Es gibt keine Pipes oder Variablen. Skriptschritte legst nur du fest und sie sind nur auf deinem Dashboard gespeichert. Bei einem Testlauf und bei **Ausprobieren** wird auch „Daten holen“ ausgeführt. Darauf wird hingewiesen. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Deshalb sollten Skriptschritte nur Inhalte lesen.

## Aus deinen OpenClaw-Jobs

Wenn du zuvor geplante Jobs in OpenClaw eingerichtet hast, liest deine Machine sie aus, ohne sie zu ändern, und bietet passende Jobs unter **Vorgeschlagen** als Routinen an. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder die von einem Skript-Job erfassten Inhalte gelesen hat, wird das als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. **Nein danke** sorgt dafür, dass dieser Job nicht erneut angeboten wird. Ein Job, der dich an etwas erinnert hat, wird stattdessen als Angebot für eine wiederkehrende Aufgabe unter „Aufgaben“ angezeigt.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede andere Routine anpassen. Mit **Erneut ausführen** startest du ihn jetzt mit den aktuellen Formulierungen, um neuere Ergebnisse zu sehen, etwa nach einem ruhigen Wochenende. Dabei wird nur gelesen. Jeder Tipp löst einen Lauf aus und das neue Ergebnis ersetzt das alte.

Es warten höchstens drei Vorschläge gleichzeitig. Nach einer Woche mit erfolgreichen Läufen fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Anhand deiner Aktivitäten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch ohne OpenClaw. Sie achtet auf Folgendes:

- dieselbe Anfrage mindestens dreimal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine regelmäßig versendete Mail, etwa ein wöchentlicher Bericht an dein Team;
- Newsletter und Update-Mails, die jede Woche wiederkehren;
- einen aktiven Slack-Channel, in den andere jede Woche schreiben;
- Mails, die du einzeln immer an dieselbe Person weiterleitest, etwa Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart dir das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, etwa eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag beschreibt, was die Routine erkannt hat, etwa „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Er wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk zum Beispiel an eine Teamzusammenfassung, eine kurze Übersicht vor einem wöchentlichen Gespräch, eine Support- oder Entwicklungszusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen wird nur, was spezifisch für dich und klar nützlich ist: eine Nachrichtenzusammenfassung nur zu deinen eigenen Newslettern, nie eine allgemeine. Wenn nichts passt, wird kein Vorschlag erstellt.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Es wird keine Benachrichtigung gesendet. **Nein danke** sorgt dafür, dass der betreffende Vorschlag nicht wiederkommt. Weiterleitungen und Antworten bleiben beim Konto, von dem sie gesendet wurden. Work und Personal werden nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig abschließt, wird stattdessen als Angebot für eine wiederkehrende Aufgabe angezeigt.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu tun. Eine Routine ist eine Aufgabe, die deine Machine selbstständig erledigt und dir anschließend zeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete bezahlen“ und eine Routine für „jeden Freitag melden, welche Deals still geworden sind“.
