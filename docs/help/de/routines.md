---
title: Routinen
area: cards
summary: Aufgaben, die deine Machine regelmäßig selbst erledigt, zum Beispiel jeden Montag eine Zusammenfassung deiner offenen Deals. Sie liest nur.
covers: tab:routines
code: routines.py, machine/app/routines.py, routine_triggers.py, routine_recipe.py, routine_imports.py, routine_patterns.py, routine_changes.py, routine_templates.py, mail_cleanup.py, mail_cleanup_app.py, birthdays.py, machine/app/birthdays.py, birthdays_facebook.py, machine/app/birthdays_facebook.py, reading_digest.py, machine/app/reading_digest.py, subscriptions.py, machine/app/subscriptions.py, stay_in_touch.py, machine/app/stay_in_touch.py, secondhand.py, machine/app/secondhand.py, reorder.py, machine/app/reorder.py, discoveries.py, machine/app/discoveries.py, opportunities.py, machine/app/connect_dots.py, dashboard/routines-page.js, dashboard/todos-digest.js, dashboard/todos-cleanup.js, dashboard/todos-facebook-birthdays.js, dashboard/todos-facebook-people.js, dashboard/todos-subs.js, dashboard/todos-reorder.js
order: 10
keywords: routine, whenever, when something happens, trigger, event, test against history, daily digest, interests, automation, scheduled, every week, every morning, report, suggested, digest, newsletter, birthday, facebook birthdays, import birthdays, subscriptions, free trial, renewal, cancel subscription, stay in touch, keep in touch, reach out, check in, second-hand, secondhand, marketplace, listings, every 3 hours, reorder, reorders, buy again, running low, order confirmation, shopify, connect the dots, across threads, opportunities, discoveries, research, web search, opportunities, grants
translated: 4ffb1efd4f537bf3
---
## Eine Routine erstellen

Öffne in der Seitenleiste **Routinen** und beschreibe in einer Zeile, was die Routine wann tun soll: „jeden Montag um 9 meine offenen Deals zusammenfassen“ oder „jeden Werktagmorgen die Mails auflisten, auf die ich noch antworten muss“. Klicke dann auf **Hinzufügen**.

Ohne Zeitangabe wird die Routine um 8:00 Uhr ausgeführt. Maßgeblich ist die Uhr deiner Machine. Beim ersten Durchlauf bekommt sie einen kurzen Namen.

Mit **Hinzufügen** wird zuerst ein Probelauf ausgeführt. So siehst du, was dabei herauskommt, bevor du die Routine übernimmst. Es wird nichts gesendet oder gespeichert. Mit **Hinzufügen** läuft sie anschließend regelmäßig, mit **Ändern** kannst du andere Formulierungen oder einen neuen Namen ausprobieren und mit **Abbrechen** verwerfen.

## Wenn etwas passiert

Eine Routine kann auch ausgeführt werden, wenn eine Nachricht eingeht. Beginne mit „immer wenn“, beschreibe dann, was passiert, setze ein Komma und nenne die Aufgabe: „immer wenn ein Kunde einen Fehler meldet, auf GitHub nach bestehenden Meldungen suchen und eine Nachfassnachricht vorbereiten“. Mit „nur wenn“ kannst du eine Bedingung ergänzen: „immer wenn eine Rechnung eingeht, aber nur wenn sie über 1.000 liegt, in meine Tabelle eintragen“.

Der Probelauf ist ein **Anhand des Verlaufs testen**: Dabei werden die Nachrichten der letzten 14 Tage aufgelistet, die die Routine ausgelöst hätten. Es wird nichts ausgeführt. Bei einem vollen Posteingang prüft die Routine die letzten paar Hundert Nachrichten und sagt dir, wie weit sie zurückgegangen ist. Wenn deine Nachrichten erst später beginnen, zum Beispiel bei einem neu verbundenen Postfach, sagt sie dir, ab wann Nachrichten vorhanden sind. Mit **Anhand des Verlaufs testen** auf der Karte kannst du den Test wiederholen. Auf der Karte stehen **Wann** und was passiert, statt eines Zeitplans.

Mit **Teste es mit dem neuesten Eintrag** wird die Routine tatsächlich für die neueste gefundene Nachricht ausgeführt. Du siehst das Ergebnis und was die Routine gelesen und ausgelassen hat. Es wird nichts gesendet oder gespeichert. Mit **Probier es beim nächsten aus** wird eine weitere Nachricht verwendet.

Um auf diese Weise einen Skill auszuführen, wähle unter „Lernen“ > „Skills“ den Punkt **Ausführen, wenn …**. Auf der Karte steht der Name des Skills.

Die Routine prüft Mails und Chats, es sei denn, du nennst einen Dienst („auf Slack“, „per Mail“) oder Besprechungen („eine Besprechungseinladung“). Nenne eine Adresse oder Domain („alle von acme.com“), wenn du nur diese beobachten möchtest. Nenne ein Unternehmen, Work oder Personal, wenn du die Routine auf diesen Bereich beschränken möchtest.

Sie berücksichtigt nur Nachrichten, die nach dem Hinzufügen oder Fortsetzen der Routine eingehen. Sie wird nie für importierte Verläufe, die ersten Nachrichten eines neu verbundenen Kontos, deine eigenen Nachrichten oder Inhalte ausgeführt, die The Machine erstellt hat, zum Beispiel einen Entwurf einer Routine.

Jeder Durchlauf bleibt in dem Bereich, aus dem die auslösenden Nachrichten stammen: Die Routine liest nur Nachrichten aus diesem Bereich und verwendet nur Erkenntnisse, die The Machine dort gewonnen hat. Entwürfe warten wie bei jeder Routine in einer Aufgabe auf dich.

Zuerst kommen einfache Prüfungen: die Art der Nachricht, wer sie gesendet hat und zu welchem Bereich sie gehört. Nur wenn deine Formulierung eine Bewertung erfordert, etwa „einen Fehler meldet“, liest ein kleines KI-Modell die neuen Nachrichten. Das geschieht in Paketen und mit einem Tageslimit, damit es günstig bleibt.

Nachrichten in einer Unterhaltung lösen einen Durchlauf aus. Eine Unterhaltung, die bereits einen Durchlauf ausgelöst hat, löst 12 Stunden lang keinen weiteren aus. Eine Slack-Direktnachricht zählt als eine Unterhaltung, bei einem Kanal zählen die Threads. Eine neue Nachricht eines Kunden in einer Intercom-Unterhaltung zählt als neue Nachricht, und das kleine Modell liest diese Antwort. Wenn ein Durchlauf noch läuft, werden die neuen Nachrichten dabei berücksichtigt.

Auf der Karte steht, wie viele Durchläufe die Routine täglich startet: bis zu 50, wenn du keine andere Zahl auswählst. Unter **Zeitpunkt ändern** kannst du bei „Durchläufe pro Tag“ 20, 50, 100 oder „Unbegrenzt“ einstellen. Sobald das Tageslimit erreicht ist, steht auf der Karte „Heute pausiert“ und es wird gezählt, wie viele Nachrichten ausgelassen wurden. Wenn du das Limit erhöhst, wird die Routine sofort fortgesetzt.

Auch bei „Unbegrenzt“ gelten das tägliche Limit für Nachrichten, die das kleine Modell prüft, und dein Nutzungslimit. Außerdem gilt das tägliche Nutzungslimit für die jeweilige Routine. Ist es aufgebraucht, wird die Routine bis morgen pausiert.

Mit **Zeitpunkt ändern** wechselst du zwischen einem regelmäßigen Zeitplan und einer Formulierung wie „immer wenn …“. Mit **Pausieren** wird die Suche angehalten. Nach **Fortsetzen** berücksichtigt die Routine wieder eingehende Nachrichten.

## Vorlagen

Unter **Vorlagen** am Ende von „Routinen“ kannst du mit **Hinzufügen** eine fertige Routine aktivieren. Sie wird sofort einmal und danach jeden Morgen um 7:30 Uhr ausgeführt. „Spam aufräumen“ läuft stündlich, „Gebrauchte Fundstücke“ alle 3 Stunden, „Punkte verbinden“, „Was hat sich geändert?“ und „Entdeckungen“ einmal pro Woche und „Abos und Testphasen“ einmal pro Monat. Auf der Karte steht wie bei jeder Routine ihre Beschreibung. Mit **Bearbeiten** kannst du die Formulierung oder den Namen ändern.

Wenn viele Newsletter eingehen und „Newsletter aufräumen“ deaktiviert ist, also mindestens 25 Newsletter von mindestens 5 Absendern pro Woche, steht über deinen Aufgaben eine Zeile mit der Anzahl und den möglichen Aktionen. Dort findest du **Einschalten** und **Nein danke**.

„Spam aufräumen“ wird auf dieselbe Weise angeboten, wenn du innerhalb einer Woche mindestens 5 Mails manuell als Spam markiert hast. Mit **Einschalten** wird die Vorlage wie hier mit **Hinzufügen** eingerichtet. Mit **Nein danke** wird sie nicht noch einmal angeboten. Eine Vorlage, die du schon einmal hattest, wird nie erneut angeboten.

Mit **Newsletter aufräumen** wird für jeden Bereich, Work und Personal, eine Aufgabe mit den Newslettern des vergangenen Tages erstellt. Für jeden Newsletter gibt es die Optionen **Behalten** und **Abmelden**. Zum Abmelden wird der Ein-Klick-Link der Mailingliste verwendet oder, wenn das Senden aktiviert ist, eine Abmeldemail von deiner Adresse aus verschickt. Andernfalls meldet The Machine dich über die Seite der Mailingliste in ihrem eigenen Browser ab. Wenn du dich dort anmelden, ein Captcha lösen oder eine Auswahl treffen musst, bleibt das dir überlassen. In der Zeile steht der Grund, und du kannst **Abmeldeseite öffnen** wählen.

Möchtest du nur keine Aufgaben mehr von einer Liste erhalten, ihre Mails aber behalten? Schreib im Chat zu einer ihrer Mails: „Nichts von dieser Liste braucht eine Aufgabe“.

Quittungen, Bestellungen und Zahlungsbenachrichtigungen werden ausgelassen. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, werden unter dem Namen der schreibenden Person aufgeführt und melden dich nie von der Gruppe ab. Wenn der Absender keine eigene Abmeldemöglichkeit hat, steht in der Zeile **Selbst abmelden**.

Mit **Spam aufräumen** wird für jeden Bereich eine Aufgabe mit Mails unbekannter Absender erstellt, die wie Spam aussehen. Für jede Mail gibt es die Optionen **Spam** und **Kein Spam**. Outlook verschiebt Spam in den Junk-Ordner, Gmail markiert ihn als Spam. Die Routine prüft stündlich, damit der Spam meistens schon erkannt ist, bevor du ihn siehst. Neuer Spam wird derselben Aufgabe hinzugefügt, solange sie offen ist.

Wenn Gmail schreibgeschützt verbunden ist, wie auf einer gehosteten Machine, kann die Routine Mails nicht als Spam markieren. Dort enthält **Spam** einen Link, mit dem du die Mail in Gmail markieren kannst. The Machine merkt sich den Absender als Spam. Wenn kein Mailkonto verbunden ist, wird in der Vorlage statt **Hinzufügen** die Option **Mail verbinden** angezeigt.

„Unbekannt“ bedeutet, dass du der Person noch nie geschrieben hast. Ein „Re:“ zählt nur dann als Unterhaltung, wenn du selbst in dem Thread geschrieben hast. Mails, die über eine Gruppenadresse wie eine Google Group eingehen, zählen unter dem Namen der schreibenden Person, nie unter dem Namen der Gruppe.

Ein Absender, für den du **Kein Spam** ausgewählt hast, wird in diesem Postfach nicht noch einmal abgefragt. Wenn eine Mail von einem Absender, den du auf der Aufgabe oder in deinem Postfach als Spam markiert hast, wieder in diesem Postfach landet, erscheint sie in der nächsten Aufgabe mit dem Hinweis **Schon einmal als Spam markiert** und der vorausgewählten Option **Spam**. Ein Tippen bestätigt die Auswahl.

Mit **Spam** wird nur diese Mail verschoben, nie der Rest der Unterhaltung. Mails über eine Gruppe oder Mailingliste werden jedes Mal neu geprüft. Mails, die du selbst als Spam markiert hast, helfen der Routine außerdem, ähnliche Mails zu erkennen.

Es ändert sich nichts, bis du die Auswahl in der Aufgabe bestätigst oder im [Chat](talk-live.md) zustimmst. Tippe auf einen Absender, um die Mail zuerst zu lesen. Sie bleibt ungelesen und es ändert sich nichts. Du kannst einen Newsletter lesen, während seine Bilder geladen werden. Beim Aufräumen von Spam werden Bilder aus dem Web nicht geladen. So kann der Absender nicht sehen, dass die Mail geöffnet wurde.

Absender, für die du dich entschieden hast, werden nicht erneut abgefragt. An einem Tag ohne Newsletter oder Spam wird keine Aufgabe erstellt. Diese Aufgaben senden nie eine Benachrichtigung.

Sobald du dich für alle Absender entschieden hast, meldet die Aufgabe, dass sie abgeschlossen ist, und enthält die Option **Als erledigt markieren**.

Mit **Tägliche Zusammenfassung** werden einmal am Tag die wenigen Newsletter-Beiträge ausgewählt, die deine Zeit wert sind, und in einer Aufgabe gesammelt. Bei jedem Beitrag steht in einem Satz, warum er für dich wichtig ist. Tippe darauf, um die Mail zu lesen, oder wähle **In deiner Mail öffnen**. Berücksichtigt werden nur Newsletter, nie Mails von Personen, Quittungen oder Absendern, von denen du dich abgemeldet hast, und nie Inhalte, die du bereits gelesen hast. Wenn nichts besonders interessant ist, wird keine Aufgabe erstellt.

Die Routine lernt, was dich interessiert, anhand dessen, was du öffnest, markierst oder ungelesen archivierst, sowie über **Mehr davon** und **Weniger davon** bei jedem ausgewählten Beitrag. Die Themen, nach denen sie auswählt, findest du auf der Karte der Routine unter **Mehr zu** und **Weniger zu**. Mit × kannst du ein Thema entfernen oder eigene Themen hinzufügen. Gestrichelte Themen hat die Routine selbst gelernt. Eine neue Zusammenfassung ersetzt die offene. Es wird nie eine Benachrichtigung gesendet.

Die Routine liest nur Absender, Betreff und Anfang jedes neuen Newsletters und stellt deiner KI dazu eine kurze Frage. Es gilt ein Tageslimit, damit es günstig bleibt. Mit **Zeitpunkt ändern** kannst du die Uhrzeit einstellen. Sobald du die Formulierung änderst, läuft sie wie jede Routine mit deinen Worten.

Mit **Geburtstage** wird für jeden engen Kontakt, der heute Geburtstag hat, eine Aufgabe erstellt. Gemeint sind Personen, denen du selbst schreibst, zum Beispiel Freunde, Familie und regelmäßige Kontakte. Jede Aufgabe enthält einen kurzen Glückwunsch, der in dem Chat oder Thread vorbereitet wird, in dem ihr üblicherweise schreibt, zum Beispiel im WhatsApp-Chat oder in eurem Mailverlauf, und zwar in der Sprache der Person. Der Glückwunsch wird erst verschickt, wenn du ihn sendest. An einem Tag ohne Geburtstage wird keine Aufgabe erstellt.

Geburtstage stammen aus deinen Kalendern, darunter Geburtstagsereignisse und der Geburtstagskalender von Google, die jeden Morgen gelesen werden, auch wenn sie nicht synchronisiert sind, sowie der Geburtstagskalender von Outlook. Außerdem werden deine Google-Kontakte auf einer selbst gehosteten Machine und ein Datumsfeld namens Birthday bei einer Person im Graph berücksichtigt. Wenn noch kein Geburtstag eingetragen ist, steht im Ergebnis **Noch keine Geburtstagsinfos** und es wird erklärt, wie du welche hinzufügen kannst.

**Geburtstage aus Facebook importieren**: Sobald „Geburtstage“ aktiviert ist, bietet eine Aufgabe an, die Geburtstagsseite von Facebook auszulesen. Tippe auf **Importieren**. The Machine öffnet die Seite in ihrem Browser, scrollt, bis alle Monate geladen sind, und liest Namen und Geburtstage deiner Freunde aus. Sie zeigt an, wie viele Geburtstage gefunden wurden und welche Personen anhand von Vor- und Nachnamen mit Personen in deinem Graph übereinstimmen. Wenn ein Name zu mehreren Personen passt, wird er übersprungen und aufgelistet.

Nur mit **Speichern** werden die Geburtstage auf den Seiten der jeweiligen Personen übernommen. Dazu gehört auch das Facebook-Profilbild, wenn die Person noch kein Foto hat. Ein Geburtstag oder Bild, das du dort eingetragen hast, bleibt erhalten. Ein vorhandenes Foto wird nie ersetzt. Auf Facebook wird nichts eingetragen.

Die Seite wird nicht automatisch erneut ausgelesen. Dafür musst du in der Aufgabe **Erneut importieren** wählen. Im Browser musst du bei Facebook angemeldet sein. Wenn du es nicht bist, tippe in der Aufgabe auf **Bei Facebook anmelden** und melde dich dort an. Sobald du angemeldet bist, wird die Seite automatisch ausgelesen. The Machine meldet dich nie selbst an.

Freunde, die niemandem in deinem Graph zugeordnet sind, werden gezählt und einige Namen werden angezeigt. Mit **Als persönliche Kontakte hinzufügen** kannst du sie alle auf einmal hinzufügen, auch nach dem Speichern. Für jede Person werden Name und Geburtstag übernommen. Sie werden nie mit einer Work Fleet geteilt. Namen, die bereits einer Person in deinem Graph gehören oder zu einer Person gehören, die du dauerhaft gelöscht hast, werden übersprungen. Erinnerungen an Geburtstage erhältst du weiterhin nur für Personen, denen du schreibst.

Mit **Rückgängig** in der Aufgabe werden genau diese Personen wieder entfernt, auch nach **Erneut importieren**.

**Abos und Testphasen** liest einmal im Monat deine Quittungen, Rechnungen und Verlängerungsbenachrichtigungen und fasst deine Abos in einer Aufgabe zusammen. Für jedes Abo stehen die Kosten, der nächste Zahlungstermin und ein Hinweis, wenn eine Testphase endet oder der Preis steigt. Aufgeführt werden nur Abos, bei denen die Routine sicher ist. Wenn sie nichts findet, wird keine Aufgabe erstellt.

Wähle für jedes Abo **Behalten** oder **Kündigen**. Für ein Abo, das du behältst, wird nicht noch einmal nachgefragt, außer der Preis ändert sich. Mit **Kündigen** erhältst du die Kündigungsseite oder einen Entwurf mit der Bitte um Kündigung. Dieser wird erst gesendet, wenn du ihn abschickst. Zwischen den monatlichen Durchläufen prüft die Routine täglich, ob eine Testphase oder Verlängerung innerhalb von 7 Tagen abgerechnet wird. In diesem Fall wird eine Aufgabe erstellt.

Wenn du möchtest, dass die Kündigung auf der Website durchgeführt wird, zum Beispiel der Wechsel zu einem kostenlosen Tarif, frag im Chat der Aufgabe danach. Deine Anfrage gilt als Zustimmung: The Machine führt die Aktion in ihrem Browser aus. Alles, was über deine Anfrage hinausgeht, wartet auf deine Bestätigung. Weitere Informationen findest du unter [Ausführen](do-it.md).

**In Kontakt bleiben** erinnert dich ab und zu daran, dich bei einer Person zu melden, die dir nahesteht, aber nur, wenn es einen konkreten Anlass gibt. Auf der Karte kannst du aus einer kurzen Liste auswählen. Sie enthält Personen, mit denen du seit Monaten regelmäßig hin und her schreibst. Tippe auf **Jemand anderes**, wenn du nach einer anderen Person in deinem Graph suchen möchtest. Suche nach Name oder Adresse. Mit der Eingabetaste wird der erste Treffer hinzugefügt, mit Esc wird die Suche geschlossen. Arbeitskontakte und Kolleginnen oder Kollegen werden dort nicht angezeigt. Mit × kannst du jemanden entfernen.

Eine Erinnerung kommt nur, wenn du dich viel länger als üblich nicht gemeldet hast und es einen konkreten Anlass gibt: Neuigkeiten, die die Person geteilt hat, auch aus der Zusammenfassung auf ihrer Seite, ein noch offenes Versprechen oder eine Nachricht, die du nie beantwortet hast.

Bei Neuigkeiten mit einem Datum in der Zukunft, etwa einem Umzug im nächsten Monat, prüft die Routine kurz nach diesem Datum erneut die neuesten Nachrichten. Es wird eine Aufgabe mit dem Anlass und einer kurzen Nachricht erstellt, die in dem Chat vorbereitet wird, in dem ihr üblicherweise schreibt, und zwar in der Sprache der Person. Sie wird erst gesendet, wenn du sie abschickst. Wenn es nichts zu sagen gibt, wird keine Aufgabe erstellt.

Die Routine sendet höchstens zwei Erinnerungen pro Woche und eine pro Person im Monat. An Personen, mit denen du kürzlich gesprochen hast, wird keine Erinnerung gesendet. Mit **Nicht nötig** bei einer Erinnerung wartet die Routine für diese Person länger. Bei jeder weiteren Auswahl wartet sie noch länger.

Die Routine sendet nie Benachrichtigungen und bleibt in Personal. Sie wird nie mit einer Work Fleet geteilt, basiert nie auf beruflichen Inhalten, also auf Nachrichten in deinen Work-Konten oder Versprechen und Fakten über die Arbeit, und Entwürfe werden, wenn möglich, in einem privaten Chat erstellt.

**Gebrauchte Fundstücke** beobachtet eine Suche auf einer Secondhand-Website, zum Beispiel Marktplaats, Vinted, eBay oder Facebook Marketplace. Suche dort mit den gewünschten Filtern, kopiere die Adresse der Ergebnisse und füge sie nach **Hinzufügen** ein. Wenn du möchtest, kannst du Filter in eigenen Worten ergänzen, etwa „unter 300, höchstens 30 km, kein ‚für Ersatzteile‘“. Jede Suche ist eine eigene Routine. Für die nächste Suche musst du sie also erneut hinzufügen.

Alle 3 Stunden öffnet die Routine die Suche im eigenen Browser von The Machine und sucht nach Angeboten, die sie noch nicht gesehen hat. Preis, Entfernung und Wörter, die du ausschließen möchtest, werden zuerst mit einfachem Code geprüft.

Jedes neue Angebot, das diese Prüfung besteht, wird geöffnet. Deine KI beurteilt den Zustand anhand des Fotos und der Beschreibung und bewertet den Verkäufer anhand von Rezensionen, Bewertung und Alter des Kontos. Gute Angebote werden in einer Aufgabe gesammelt, jeweils mit Foto, Titel, Preis und einem kurzen Urteil. Tippe auf ein Angebot, um es im Browser von The Machine zu öffnen.

Solange die Aufgabe offen ist, kommen neue Fundstücke oben hinzu, die Anzahl steigt und du erhältst erneut eine Benachrichtigung, denn gute Angebote sind schnell weg. Markiere die Aufgabe als erledigt, damit das nächste Fundstück eine neue Aufgabe startet. Wenn bei einem Durchlauf nichts Gutes dabei ist, ändert sich nichts.

Die Routine bleibt sparsam und höflich: ein Aufruf der Suche pro Durchlauf, höchstens 6 geöffnete Angebote pro Durchlauf mit einer Pause dazwischen und höchstens 40 geprüfte Angebote pro Tag über alle deine Suchen hinweg. Bei jeder Prüfung wird deiner KI eine kurze Frage zu einem Foto gestellt. Beim ersten Durchlauf werden die neuesten Angebote geprüft und die übrigen als bereits gesehen erfasst, damit spätere Durchläufe nur neue Angebote anzeigen.

Wenn die Website eine Anmeldung verlangt, eine Roboterprüfung anzeigt oder das Auslesen verhindert, steht das in einer Aufgabe. Wähle **Öffnen**, um die Seite im Browser von The Machine anzusehen. Melde dich selbst an oder löse die Prüfung dort. Beim nächsten Durchlauf wird die Seite erneut gelesen. The Machine meldet dich nie selbst an und löst keine Prüfungen für dich. Sie kontaktiert keine Verkäufer, gibt keine Gebote ab und kauft nichts.

Mit **Suche ändern** auf der Karte der Routine kannst du eine neue Adresse oder neue Filter eingeben. Mit **Zeitpunkt ändern** kannst du einen anderen Zeitplan einstellen, zum Beispiel „alle 6 Stunden“.

**Nachbestellungen** liest Bestellbestätigungen von Online-Shops in deinen Mails und erkennt, was du regelmäßig kaufst, etwa Kaffee, Tierfutter oder Vitamine. Wenn eine erneute Bestellung wahrscheinlich bald ansteht, wird eine Aufgabe mit dem Artikel, dem Shop, dem letzten Preis und dem letzten Kaufdatum erstellt.

Mit **Im Geschäft zur Kasse gehen** wird der [Warenkorb des Shops](shop.md) mit demselben Artikel und derselben Menge geöffnet, wenn The Machine den Artikel eindeutig zuordnen kann. Andernfalls öffnet sie die Seite des Artikels. Prüfe die Bestellung und bezahle auf der Website des Shops. The Machine kauft nie etwas für dich.

Die Routine benötigt mindestens drei Bestellungen desselben Artikels in gleichmäßigen Abständen. Ein einmaliger Kauf oder ein ungewöhnlich langer Abstand erstellt keine Aufgabe. Aktuell werden Shops unterstützt, die Shopify verwenden. Deine KI liest nur neue Bestellmails dieser Shops und stellt pro Durchlauf eine kurze Frage. Diese Aufgaben senden nie eine Benachrichtigung. Wenn du den Artikel erneut bestellst, wird die offene Aufgabe geschlossen.

**Punkte verbinden** prüft einmal pro Woche deine aktuellen Threads nebeneinander und sucht nach Aufgaben, die erst sichtbar werden, wenn man verschiedene Unterhaltungen zusammen betrachtet. Zum Beispiel melden drei Kunden denselben Fehler und in einem anderen Thread steht bereits die Lösung, oder ein Familientermin überschneidet sich mit einer Buchung.

Pro Woche werden höchstens vier Aufgaben erstellt. Jede enthält die zusammengeführten Nachrichten und einen fertigen Entwurf oder Plan. Work und Personal werden nie vermischt. Eine schwache Verbindung, ein bereits vergangenes Datum oder eine Aufgabe, die das Thema schon abdeckt, führt zu keiner neuen Aufgabe. Threads, die bereits einmal zusammengeführt wurden, werden nicht erneut verbunden. Wenn eine Woche keine eindeutigen Ergebnisse bringt, steht dort **Nichts Neues**.

Jeder Thread wird einmal gelesen und nur bei einer neuen Nachricht erneut geprüft. So sind pro Woche nur einige kurze Fragen an deine KI nötig. Mit **Jetzt ausführen** wird die Routine sofort gestartet. **Ausprobieren** unter **Bearbeiten** zeigt, was die Routine erstellen würde, ohne Aufgaben anzulegen.

**Was hat sich geändert?** vergleicht jede Woche neue Nachrichten mit älteren Nachrichten aus deinen Mails und Chats, darunter Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X, Intercom und weitere. Dabei werden auch verschiedene Dienste miteinander verglichen: Eine WhatsApp-Nachricht kann ändern, was eine Mail Monate zuvor ausgesagt hat. Work und Personal werden nie miteinander verglichen. Die Funktion ist noch nicht für alle verfügbar. Sie wird nur auf Machines, auf denen sie aktiviert wurde, unter „Vorlagen“ angezeigt.

Ein veröffentlichtes Feature könnte einen Einwand eines Käufers ausräumen, eine Empfehlung könnte zu einem neuen Bedarf passen oder eine erklärte Entscheidung könnte auf einer Annahme beruhen, die nicht mehr zutrifft.

In einer Aufgabe steht klar, was sich geändert hat und womit es verglichen wurde. Zum Beispiel: „Acme sagt jetzt, dass der Export verfügbar ist. In der Mail von März hieß es noch, er fehle.“ Oder: „Deine WhatsApp-Nachricht von März“. Dazu gibt es beide Nachrichten und einen Entwurf oder Vergleich.

Es wird nichts automatisch verschickt. Check-ins, Jahrestage, Newsletter und Neuigkeiten ohne Änderungen führen zu keiner Aufgabe. Mit **Nicht nötig** wird der frühere Thread ausgeschlossen, auch wenn eine weitere Aktualisierung eingeht. Es wird nur eine Stichprobe geprüft und höchstens vier Aufgaben pro Woche erstellt. Daher kann es sein, dass ein Treffer übersehen wird. Mit **Stoppen** beendest du die Prüfung.

**Entdeckungen** sucht einmal pro Woche im Web nach Dingen, die dein Handeln beeinflussen könnten: einem Fördergeld oder einer Frist, die zu deiner Arbeit passt, einer Regel, die ein Projekt betrifft, oder einem besseren Tool für ein Problem in deinen Aufgaben. Die Suche stützt sich auf deine Projekte, Aufgaben, die seit Tagen offen sind, Erkenntnisse über dich und deine Interessen aus der Zusammenfassung. Dass nichts gefunden wird, ist normal. Dann wird keine Aufgabe erstellt.

Work und Personal werden getrennt betrachtet. Jeder Fund wird als unaufdringliche Aufgabe im jeweiligen Bereich angezeigt, mit einer kurzen Erklärung und Links zu den Quellen. Die Routine sucht nie zweimal pro Woche nach demselben Thema und zeigt dir nie dieselbe Seite zweimal. Mit **Nicht nötig** und einer Begründung kannst du die Suche steuern. Zwei Funde zum selben Thema beenden die Suche danach. Mit **Ausführen** bei einem Fund wird nur gelesen und ein Entwurf erstellt. Eine Anmeldung oder das Versenden wartet auf deine Zustimmung.

Bei der Suche werden nur einfache englische Wörter, Begriffe aus den Themen deiner Zusammenfassung sowie das aktuelle oder nächste Jahr übermittelt, zum Beispiel „small software firm innovation grant“. Alle anderen Wörter werden ausgelassen: Namen von Personen, Unternehmen, Projekten und Orten, E-Mail-Domains, Zahlen und Adressen. Wenn du die Wörter änderst, beeinflusst das die Suche. Die Routine läuft aber weiterhin mit ihrem eigenen Code, und die Änderungen beeinflussen nie, was eine Suche übermitteln darf.

Die Suche läuft über die Websuche, die deine Machine bereits verwendet. Für jeden Durchlauf gibt es ein Limit für Suchanfragen und KI-Nutzung. Sobald das Limit erreicht ist, wird der Durchlauf beendet.

Solange die Routine einer Vorlage deren Formulierung verwendet, läuft sie mit eigenem Code und ohne dein KI-Abo. „Spam aufräumen“ listet neue Mails unbekannter Absender zuerst mit Code auf und stellt deiner KI nur dann eine kurze Frage, wenn es neue Mails gibt. „In Kontakt bleiben“ fragt nur nach den ein oder zwei Personen, die die Routine ausgewählt hat. Sobald du die Formulierung änderst, läuft die Routine wie jede andere mit deinen Worten.

„Newsletter aufräumen“ und „Spam aufräumen“ erstellen weiterhin dieselbe Aufgabe mit einer Auswahl für jede Mail. Bei einer bearbeiteten Routine für Geburtstage wird das Ergebnis mit höchstens einem Entwurf angezeigt, nicht mit einer Aufgabe pro Person. Mit **Zurück zur Vorlage** unter **Bearbeiten** wird die ursprüngliche Formulierung wiederhergestellt.

## Was eine Routine macht

Zum geplanten Zeitpunkt liest deine Machine die benötigten Inhalte, zum Beispiel deine Nachrichten, Besprechungen und den Graph, und zeigt das Ergebnis auf der Seite „Routinen“ an. Bei jedem Ergebnis steht **Bereit**, **Nichts Neues** mit einer Erklärung oder **Hat nicht geklappt** mit einer Erklärung. Ein Durchlauf, der ohne Ergebnis endet, zählt als fehlgeschlagen und nie als erledigt.

Routinen lesen nur: deine Nachrichten, Webseiten, GitHub und Websites wie X im Browser. Sie senden keine Nachrichten, antworten nicht, veröffentlichen nichts und ändern nichts. Sie öffnen Seiten, die sie in den gelesenen Inhalten oder bei einer Suche gefunden haben, einfache Seitenadressen und bekannte Websites, aber nie eine Adresse, die eigens dafür erstellt wurde, die gelesenen Inhalte zu übertragen. Nur eine Vorlage kann Mails ändern, und auch dann nur, was du in ihrer Aufgabe bestätigst.

Wenn eine Routine einen Beitrag oder eine Nachricht erstellen soll, erledigt sie alles bis zu diesem Schritt und zeigt den Entwurf an, zum Beispiel **Würde auf X veröffentlichen:**. Nach einem echten Durchlauf wird daraus eine Aufgabe, die du freigeben kannst. Bei einem Probelauf wird der Entwurf nur angezeigt.

Der Name beschreibt, worum es geht und wo das Ergebnis erscheint. Mit **Von deiner Routine** darunter kannst du die Routine öffnen. Die Schaltfläche benennt den Schritt, zum Beispiel **Beitrag vorbereiten**. Damit wird der Beitrag vorbereitet, aber nicht veröffentlicht. Du veröffentlichst ihn über das Ergebnis. Wenn The Machine den Beitrag nicht für dich veröffentlichen kann, öffnet die Schaltfläche dort die Seite, auf der du das tun kannst.

Die Aufgabe wird in dem Bereich erstellt, zu dem das Konto gehört, über das sie veröffentlicht wird, zum Beispiel in Work für das X-Konto deines Unternehmens. Du musst sie daher nie in einen anderen Bereich verschieben.

Ein Durchlauf kann deine aktivierten [Skills](skills.md) verwenden. Welche Skills eingesetzt werden, richtet sich nach der Aufgabe der Routine. Nur passende Skills werden vollständig gelesen. Die verwendeten Skills stehen im Ergebnis unter **Verwendet:**. Ein Skill veranlasst eine Routine nie dazu, etwas zu senden oder zu ändern.

Deine Routinen stehen unter **Deine Routinen**, unterhalb möglicher Vorschläge. Lange Ergebnisse werden zu einer kurzen Vorschau eingeklappt. Mit **Mehr anzeigen** oder durch Antippen kannst du sie öffnen.

Bei jedem Durchlauf wird das letzte Ergebnis berücksichtigt. So kann die Routine sagen, was sich seitdem geändert hat.

Nach einem erfolgreichen Durchlauf kann deine Machine selbst ein Rezept für wiederkehrende Leseaufgaben erstellen, zum Beispiel dafür, welche Mails oder GitHub-Änderungen geprüft werden sollen. Bei den nächsten Durchläufen werden diese Inhalte zuerst mit einfachem Code gelesen. Die KI wählt dann nur noch aus, was wichtig ist, und formuliert das Ergebnis mit weniger Tokens. Ein Rezept liest nur. Wenn es nicht mehr funktioniert, liest und korrigiert sich die Routine selbst. Das Rezept findest du im Menü ⋯ unter **Erweitert: Skriptschritte**.

## Verpasste Tage

Wenn deine Machine ausgeschaltet oder beschäftigt war, werden verpasste Durchläufe nicht nachgeholt. Nur der neueste wird einmal ausgeführt. Jedes Datum wird nur einmal ausgeführt, auch nach einem Neustart.

Routinen werden nacheinander ausgeführt und warten, wenn dein KI-Abo nur noch wenig Nutzung zulässt, wie alle Hintergrundaufgaben. Mit **Jetzt ausführen** wird die Routine sofort und vor geplanten Durchläufen gestartet. Das Ergebnis wird auf der Karte angezeigt, sobald es fertig ist. Wenn ein Durchlauf hängen bleibt oder an diesem Tag nicht starten kann, wird er als fehlgeschlagen angezeigt. Beim nächsten Durchlauf wird es erneut versucht.

## Ändern oder beenden

Diese Optionen findest du im Menü ⋯ der Routine. Mit **Bearbeiten** kannst du den Namen und die Aufgabe ändern. Der Zeitplan und die bisherigen Ergebnisse bleiben erhalten. Mit **Zeitpunkt ändern** kannst du einen neuen Zeitplan in eigenen Worten festlegen, zum Beispiel „jeden Werktag um 8“. Beide Optionen haben **Speichern** und **Abbrechen**. Am Computer kannst du auch mit Esc oder durch einen Klick außerhalb abbrechen.

Mit **Ausprobieren** unter **Bearbeiten** kannst du die neue Formulierung einmal ausführen und dir das Ergebnis dort ansehen. Die Routine bleibt unverändert, bis du **Speichern** wählst.

Mit **Pausieren** werden die Durchläufe angehalten, bis du auf der Karte **Fortsetzen** wählst. Pausierte Routinen findest du unter **Pausiert**, unterhalb deiner Routinen. Durchläufe, die während der Pause verpasst wurden, werden danach nicht ausgeführt. Mit **Stoppen** wird eine Routine endgültig beendet.

Es können höchstens 20 Routinen eingerichtet sein, auch pausierte zählen dazu. Beende eine Routine, um eine weitere hinzuzufügen.

Wenn du bei der Aufgabe einer Routine **Änderungen anfragen** wählst oder in ihrem Chat schreibst und deine Anmerkung für alle Durchläufe gelten soll, zum Beispiel „nie Emojis verwenden“, bietet die Aufgabe **Auch die Routine ändern** an. Die Option findest du in der Aufgabe und im Chat unter der Antwort. Es wird angezeigt, was sich in der Formulierung der Routine ändert. Die Routine wird erst geändert, wenn du auf **Ändern** tippst. Mit **So lassen** bleibt sie unverändert. Wenn du nur den jeweiligen Entwurf korrigieren möchtest, wird diese Option nicht angeboten.

## Erweitert: Skriptschritte

Du brauchst kein Skript. Beschreibe einfach in eigenen Worten, was eine Routine tun soll, und deine Machine kümmert sich um den Rest.

Fortgeschrittene Nutzerinnen und Nutzer können mit einer Routine auch eigene Befehle auf ihrer Machine ausführen. Wähle dazu im Menü ⋯ die Option **Erweitert: Skriptschritte**. **Bearbeiten** wird erst angezeigt, wenn eine Routine Skriptschritte enthält. Mit **Daten holen** wird zuerst ein Befehl im jeweiligen Ordner ausgeführt, höchstens für die angegebene Anzahl Sekunden. Wenn kein Ordner angegeben ist, wird der persönliche Home-Ordner verwendet. Die Ausgabe des Befehls wird an den Durchlauf übergeben. Ohne weitere Anweisung ist die Ausgabe das Ergebnis.

Wenn zwei Durchläufe auf dieselbe Weise fehlschlagen, prüft deine Machine, ob ein Skill deaktiviert, ein Befehl oder Ordner nicht vorhanden oder nicht zugänglich ist oder eine Suchseite fehlt. Falls ja, informiert sie dich einmal und wartet. Öffne die Routine, um das Problem zu beheben. Sobald alles wieder funktioniert, werden automatische Durchläufe fortgesetzt. Eine pausierte Routine bleibt pausiert.

Vorübergehende Ausfälle, Nutzungslimits, Browser-Zeitüberschreitungen und **Nichts Neues** halten eine Routine nicht an. Ein **Ausprobieren** zählt nicht zu den zwei fehlgeschlagenen Durchläufen.

Mit **Prüfung** erhältst du nach dem Durchlauf das Ergebnis als Eingabe. Wenn der Befehl mit einem Fehler endet, zeigt der Durchlauf **Hat nicht geklappt** und die Ausgabe der Prüfung an. Dasselbe gilt, wenn ein Befehl unter „Daten holen“ fehlschlägt.

Ein Befehl besteht aus einer Zeile und wird ohne Shell ausgeführt. Pipes und Variablen werden nicht unterstützt. Die Skriptschritte gehören dir und werden nur auf deinem Dashboard eingerichtet. Bei einem Probelauf und **Ausprobieren** wird auch „Daten holen“ ausgeführt, was jeweils angezeigt wird. Trotzdem wird nichts gesendet oder gespeichert. Eine Routine sendet nie etwas. Skriptschritte sollten daher nur lesen.

## Aus deinen OpenClaw-Jobs

Wenn du zuvor in OpenClaw geplante Jobs eingerichtet hast, liest deine Machine sie aus, ändert sie aber nie. Jobs, die sich als Routinen eignen, werden unter **Vorgeschlagen** angeboten. Jeder Job wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst.

Die Korrekturen, die du am Job vorgenommen hast, bleiben erhalten. Gesendete oder veröffentlichte Inhalte werden ausgelassen. Wenn ein Job ein Skript ausgeführt oder die Ausgabe eines Skript-Jobs gelesen hat, wird das als „Daten holen“ übernommen. Mit **Hinzufügen** wird daraus eine Routine. Mit **Nein danke** wird der Job nicht noch einmal angeboten. Ein Job, der dich an eine Aufgabe erinnert hat, wird stattdessen unter „Aufgaben“ als wiederkehrende Aufgabe angeboten.

Bevor du einen Vorschlag hinzufügst, kannst du ihn über **Bearbeiten** und **Zeitpunkt ändern** im Menü ⋯ wie jede Routine ändern. Mit **Erneut ausführen** wird er mit der aktuellen Formulierung sofort ausgeführt, damit du neuere Ergebnisse siehst, zum Beispiel nach einem ruhigen Wochenende. Die Routine liest nur und wird bei jedem Tippen einmal ausgeführt. Das neue Ergebnis ersetzt das alte.

Es können höchstens drei Vorschläge gleichzeitig offen sein. Nach einer Woche erfolgreicher Durchläufe fragt die Routine **Den alten OpenClaw-Job ausschalten?**. Sie wird nur ausgeschaltet, wenn du auf **Ausschalten** tippst. Du kannst sie in OpenClaw wieder einschalten. Mit **Behalten** laufen beide weiter.

## Aus deinem Verhalten

Deine Machine erkennt auch Aufgaben, die du regelmäßig erledigst, und schlägt sie unter **Vorgeschlagen** als Routine vor, auch wenn du OpenClaw nicht verwendest. Sie sucht nach folgenden Mustern:

- dieselbe Anfrage mindestens drei Mal hintereinander, zum Beispiel „offene Support-Tickets zusammenfassen“ jeden Montag;
- eine Mail, die du regelmäßig verschickst, zum Beispiel einen wöchentlichen Bericht an dein Team;
- Newsletter und Aktualisierungsmails, die jede Woche eingehen;
- einen stark genutzten Slack-Kanal, in dem jede Woche andere Personen schreiben;
- Mails, die du einzeln immer wieder an dieselbe Person weiterleitest, zum Beispiel Schul- und Vereinsmails an deine Partnerin oder deinen Partner. Eine wöchentliche Zusammenfassung erspart das Weiterleiten;
- dieselbe Anfrage, die du regelmäßig beantwortest, zum Beispiel eine monatliche Genehmigung für dieselbe Person.

Jeder Vorschlag erklärt, was die Routine erkannt hat, zum Beispiel „4-mal hintereinander angefragt“ oder „6 Mails in 3 Wochen an Sam weitergeleitet“. Der Vorschlag wurde einmal ausgeführt, damit du ein echtes Ergebnis siehst. Denk etwa an eine Team-Zusammenfassung, eine Besprechungsvorlage für ein wöchentliches Gespräch, eine Support- oder Entwicklerzusammenfassung, einen Überblick über deine Kennzahlen oder eine Zusammenfassung deiner Newsletter.

Vorgeschlagen werden nur Aufgaben, die speziell für dich gedacht und eindeutig nützlich sind. Eine Nachrichtenzusammenfassung umfasst zum Beispiel nur deine eigenen Newsletter, nie eine allgemeine Auswahl. Wenn nichts passt, gibt es keinen Vorschlag.

Die Routine prüft höchstens einmal am Tag und erstellt höchstens einen neuen Vorschlag pro Woche. Es wird keine Benachrichtigung gesendet. Mit **Nein danke** wird dieser Vorschlag nie wieder angezeigt. Weiterleitungen und Antworten bleiben dem Konto zugeordnet, von dem aus sie gesendet wurden. Work und Personal werden also nicht vermischt. Alles bleibt auf deiner Machine. Eine Aufgabe, die du regelmäßig schließt, wird stattdessen als wiederkehrende Aufgabe angeboten.

## Routinen und wiederkehrende Aufgaben

Eine [wiederkehrende Aufgabe](recurring.md) erinnert dich daran, etwas zu erledigen. Eine Routine ist eine Aufgabe, die deine Machine selbst erledigt und dir anschließend zeigt. Verwende eine wiederkehrende Aufgabe für „am Ersten die Miete zahlen“ und eine Routine für „jeden Freitag sagen, welche Deals nicht mehr vorankommen“.
