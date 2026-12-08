---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6f74043e9d608e5b
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Angelegenheit eine Aufgabe, egal über wie viele Nachrichten sie sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben findest du einen letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Anliegen. Er wurde abgeschlossen, während du nicht da warst. Er bleibt höchstens einen Tag hier, bis du auf **Verstanden** tippst. Auch dein Handy bekommt eine Benachrichtigung.
- **Für dich**: Alles, worauf du warten musst, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, zum Beispiel einen Preis, eine Information oder eine Auswahl, steht das unter dem Titel), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du es nur lesen musst und nichts zu tun ist (**Erledigt** blendet es aus).
- **Älter**: Aufgaben, bei denen es seit einer Woche nichts Neues gibt, sind eingeklappt (siehe unten).
- **Wartet auf andere**: Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt, sind eingeklappt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die offenbar schon erledigt sind, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden erscheint ein kurzer Hinweis, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, zum Beispiel „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder danach, an wen sie gegangen sind, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen zuerst überfällige oder bis morgen fällige Aufgaben, danach die übrigen, neueste zuerst. In der Seitenleiste bleibt die Reihenfolge gleich.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, zum Beispiel „PR #3451 zusammengeführt“, die Aufgabe aber noch nicht geschlossen wurde. Mit **Wieder öffnen** kommt sie zurück auf deine Liste, und deine Machine lernt daraus. Solche Aufgaben werden nie als verspätet angezeigt. Wenn die Markierung in einer Nachricht erscheint, wird die Aufgabe nach einem Tag automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Eine Aufgabe, die du selbst schon erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer bekannten Person aussieht, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht das deutlich bei der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft eine solche Nachricht mit der Person unter der Adresse, die du bereits kennst, nie mit der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, über „Kommt später zurück“, bis eine neue Nachricht sie wieder einblendet. Das gilt auch, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor dem Fälligkeitsdatum zurück, am Fälligkeitsdatum, wenn es noch heute ist, oder am nächsten Morgen, wenn das Datum bereits verstrichen ist. Außerdem steht dabei, auf wen sie noch wartet.

Wenn bei einer Aufgabe jemand anderes ein Ergebnis liefern muss, zum Beispiel einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingeht, kommt die Aufgabe mit **Schreib eine kurze Erinnerung** in ihrem Chat zurück. Sag im Chat, wenn du ändern möchtest, was als erledigt gilt.

Bevor sie geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im Thread vereinbart wurde, zum Beispiel dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe mit einem entsprechenden Hinweis zurück.

Wenn eine Antwort bereits zu einer anderen Aufgabe gehört, zum Beispiel eine Antwort an die Person, wird die wartende Aufgabe stattdessen geschlossen und verweist mit **Rückgängig** auf die andere Aufgabe. So gehört eine Antwort zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite zum Zeitpunkt des Nachfassens. Wenn das Ergebnis dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen genauso überprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nie etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und der Fälligkeitstermin noch bevorsteht, liest deine Machine die Seite am Morgen nach dem Termin noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst. Als „nichts Neues“ gelten weder eine neue Nachricht noch etwas, das du an der Aufgabe gemacht hast, zum Beispiel eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen etwas gesendet wird, bleiben unter „Für dich“. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Mit **Nicht nötig** geht das einzeln, jeweils mit **Rückgängig**. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu „Für dich“.

Wenn sich eine Woche lang niemand um eine Aufgabe gekümmert hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird die Aufgabe geschlossen. Dabei kannst du **Rückgängig** wählen. Mit **Behalten** bleibt sie bestehen, und die Frage wird nicht noch einmal gestellt. Wenn du eine weitere Woche nicht antwortest, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann weder auf dem App-Symbol noch in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht sendest, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Ein Projekt, bei dem es ruhig geworden ist und zu dem es keine offene Aufgabe gibt, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während einer Prüfung wird sie aktiv und zeigt dir das an. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht es in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Kategorie anzeigen. Auf deinem Handy und Computer wird dieselbe Auswahl verwendet. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, kommst du mit **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, zum Beispiel wenn ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin erfassten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an einer beliebigen Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für die ausgewählte Kategorie.

Bei einer Aufgabe zu einem Projekt wird der Projektname unter dem Titel angezeigt. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder die Aufgabe daraus entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** verschiebt **Bereich** eine Aufgabe in deinen anderen Bereich. Welche Inhalte sie lesen und von wo aus sie senden kann, wird ebenfalls geändert. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um fortzufahren, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird nichts verschoben, bis du darauf tippst. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin wird sie weder als „Arbeit“ noch als „Privat“ angezeigt und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, zum Beispiel eine Nachricht deiner Familie an deine Arbeitsadresse, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, zum Beispiel eine Kundin auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, gilt von Anfang an als Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort wird immer dort gesendet, wo die Unterhaltung stattfindet, auch nach einer Verschiebung, es sei denn, du wählst eine andere Möglichkeit.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail gesendet wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander durch sie gehen, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Zurückstellen** und **Überspringen**. Am Computer sendet die Eingabetaste, was auf dem Bildschirm steht, `S` stellt zurück, `→` überspringt und Esc beendet den Vorgang. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, zum Beispiel „etwa 2 Min.“.

Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

Aufgaben, bei denen deine Antwort gefragt ist, werden nicht mit einbezogen: Hier wird eine Antwort gebraucht, kein Tippen.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Sie prüft neue Nachrichten, sobald 40 eingegangen sind oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert. Um 06:30 Uhr werden sie gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen: „Über Nacht pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder eine Aufgabe antippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht mehr aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, findest du die Zeile am Computer oben. Eine kurze Meldung wird nur angezeigt, während eine Prüfung läuft oder wenn sie fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare prüfen Nachrichten in ihrem eigenen Tempo.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile dazu, was in allen gelesenen Quellen gefunden wurde, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem passenden Zeitpunkt warten soll, zum Beispiel bis zur morgendlichen Zusammenfassung, steht dabei, wie lange: „1 Aufgabe bis morgen 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum keine nötig war. Beispiele: „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting bereits für Donnerstag angesetzt“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um die Nachricht zusammen mit dem Gesprächsverlauf zu lesen.

Es werden die ersten 10 Einträge angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. Die eigenen E-Mails von The Machine an dich, zum Beispiel die morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu deiner Abrechnung, deinem Probezeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du sagen, was geändert werden soll: wie etwas erledigt wird oder, sobald ein Entwurf fertig ist, was darin geändert werden soll. Wenn du deine Nachricht nur teilweise geschrieben hast, wartet sie bei deiner Rückkehr dort auf dich. Mit **Abbrechen** wird sie verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder einer Aufgabe, die dich etwas fragt, direkt zu sehen. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt. In der Nachricht kannst du **Rückgängig** wählen. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Liste, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe an anderer Stelle erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder in einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des zugehörigen Arbeits- oder Privatbereichs. Das wird nicht bei der Aufgabe angezeigt. Es gehört zu deinem [Wissensexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird der Eintrag entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, zum Beispiel, dass die Aufgabe zurückgestellt wurde und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird ausgeblendet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, zum Beispiel: „Benenne sie in … um.“ Der Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der betreffenden Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe sortiert. Im Chat kannst du dort weitermachen, wo du aufgehört hast, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, aus welchem Land auch immer, wird mit Betrag, Fälligkeitsdatum und den angegebenen Zahlungsinformationen zu einer Aufgabe. Automatisch bezahlte Rechnungen, zum Beispiel per Lastschrift oder hinterlegter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, zum Beispiel eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Bevor eine Nachricht oder Übergabe an jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den betreffenden Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, zum Beispiel weil jemand gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Wenn jemand anderes nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, wird **Senden** angehalten: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe erneut auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin wichtige Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie mit „Nicht nötig“ unter **Erledigt / verworfen** verschoben. Im Chat steht „Aktualisiert:“ mit einer Erklärung. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp auf wichtige Aktionen hingewiesen: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bis du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Der Entwurf für diese Antwort wird zuerst erstellt, damit er bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, welche Organisation dazugehört, falls es um eine Organisation geht, sowie das Projekt, Arbeit oder Privat und der Zeitpunkt des Eingangs. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen werden das Foto oder Logo angezeigt, falls im Graph vorhanden, andernfalls die Initialen. Ein Logo, das in dieser Größe nicht gut lesbar wäre, zum Beispiel weiße Schrift auf transparentem Hintergrund oder ein breites Wortzeichen, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, zum Beispiel: „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn die letzte Nachricht von der Person schon länger her oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile die Nachricht, aus der er entstanden ist, samt Logo des jeweiligen Dienstes. Tippe darauf, um den Thread zu lesen. Beim Entwurf wird das Logo des Ziels angezeigt, damit du sofort siehst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von jemand anderem an anderer Stelle basiert, zum Beispiel auf dem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile wird entfernt, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten Eintrag an: erst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App. Die Nachricht zur Aufgabe ist mit „Diese Aufgabe“ markiert und wird direkt angezeigt. Mit **Frühere Nachrichten anzeigen** werden ältere Nachrichten eingeblendet. Bei einer E-Mail ist der restliche Thread ober- und unterhalb eingeklappt.

Eine Nachricht lässt sich auch über die Suche, den Graph, die Antworten von Ask oder die letzte Prüfung auf dieselbe Weise öffnen. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** wird die E-Mail im Gmail-Konto geöffnet, in dem sie eingegangen ist. Unter Android wird sie in der Gmail-App geöffnet, falls du diese installiert hast.

Unter **Details** einer E-Mail werden nur Informationen angezeigt, die nicht bereits in der Kopfzeile stehen, zum Beispiel vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. Über den Link einer Aufgabe zur zugehörigen Nachricht kannst du sie ebenfalls hier öffnen. Unten findest du **In Slack öffnen**.

Unter **Details** findest du den Namen, das Projekt und den Bereich. Tippe darauf, um etwas zu ändern. Dort stehen auch deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ führt der Link zu deiner letzten Nachricht an die betreffende Person, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Außerdem findet sie die E-Mail, auf die sie folgt, auch wenn diese schon älter ist.

Wenn du die Aufgabe schließt, bevor du sie hinzufügst, bleiben dein Text und deine Auswahlen für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es bei der Aufgabe geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Treffer werden die Quelle, der Absender und der Zeitpunkt angezeigt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in das Formular. Auf dem Handy kannst du mit der danebenliegenden Kamera ein Foto aufnehmen. Bis zu fünf Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Auch Dateien allein reichen aus: The Machine füllt die Aufgabe anhand einer PDF- oder Textdatei aus. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
