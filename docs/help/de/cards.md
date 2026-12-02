---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4471cfb0ee7f553f
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Anliegen eine Aufgabe, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben steht ein letzter Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Vorgang, der erledigt wurde, während du nicht da warst. Er bleibt dort, bis du auf **Verstanden** tippst, höchstens einen Tag lang. Deine Machine benachrichtigt auch dein Handy.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, zum Beispiel einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen jemand anderes am Zug ist (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt scheinen, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden erscheint eine kurze Meldung, wo die Aufgabe gelandet ist, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die nur die Arbeit verspricht, zum Beispiel „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** kommst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder danach, an wen sie gegangen sind, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und anschließend alles andere. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe bleibt an ihrem Platz, während deine Machine sie vorbereitet und auch, wenn sie erledigt ist. Nur ihre Kennzeichnung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Aktualität. Die Seitenleiste zeigt dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, zum Beispiel „PR #3451 zusammengeführt“, aber noch nicht abgeschlossen wurde. Mit **Wieder öffnen** kommt die Aufgabe zurück in deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn die Meldung dazu erscheint, wird die Aufgabe nach einem Tag automatisch geschlossen. Dabei steht **Rückgängig** zur Verfügung. Andernfalls wartet sie auf **Als erledigt markieren**.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie bereits selbst erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack. Eine Antwort, die angibt, eine Datei sei angehängt, obwohl keine dabei ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe deutlich darauf hin: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person, deren Adresse du bereits hast, nie bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Das gilt auch, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist später am selben Tag zum Fristzeitpunkt oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt an, auf wen sie noch wartet.

Geht es bei einer Aufgabe um ein Ergebnis, das jemand anderes liefern soll, zum Beispiel einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis automatisch geschlossen, und **Rückgängig** steht zur Verfügung. Ist bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingegangen, kommt sie mit **Schreib eine kurze Erinnerung** im Chat zurück. Um zu ändern, was als erledigt gilt, schreib es im Chat.

Vor dem Schließen vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, zum Beispiel mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, die andere Person deine Freigabe übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort steht und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jeder andere Besucher und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück, mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wandert von „Für dich“ zu **Älter**, damit nach ein paar Tagen Abwesenheit zuerst neue Aufgaben angezeigt werden. „Nichts Neues“ bedeutet, dass es weder eine neue Nachricht noch etwas gibt, das du damit gemacht hast, zum Beispiel eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Sendung bleiben unter „Für dich“. Mit **Alle verwerfen** markierst du alle Aufgaben unter „Älter“ nach einer einzigen Bestätigung als nicht nötig. **Nicht nötig** macht das einzeln. **Rückgängig** steht zur Verfügung. Gibt es etwas Neues zu einer Aufgabe, kommt sie zurück zu „Für dich“.

Bei einer Aufgabe, die eine Woche lang niemand angerührt hat, fragt deine Machine einmal: **Noch nötig?** Mit **Nicht nötig** schließt du sie. **Rückgängig** steht zur Verfügung. **Behalten** lässt sie bestehen, und deine Machine fragt nie wieder danach. Kommt eine weitere Woche lang keine Antwort, wird die Aufgabe unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Einmal pro Woche kann für ein Projekt, in dem es ruhig geworden ist und zu dem nichts offen ist, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und die Liste bleibt leer. Während einer Prüfung wacht sie auf und zeigt das an. Wenn eine Prüfung fehlgeschlagen ist oder verspätet läuft, steht es in der Zeile, darunter **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, zum Beispiel über einen Teil, der immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und erscheint nur unter „Alle“.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der obersten Zeile stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin aufgeführten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf all deinen Geräten, bis die nächste Zusammenfassung erscheint.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was deine Machine dort lesen und senden darf, ändert sich mit. Mit **Rückgängig** in der Meldung verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt, und es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe aus deinem Privatleben, zum Beispiel eine Nachricht von deiner Familie an deine Arbeitsadresse, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, zum Beispiel eine Kundin über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder angelegt hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ legt fest, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, außer du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die die E-Mail gesendet wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, kannst du sie mit **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander abarbeiten, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Zurückstellen** und **Überspringen**. Auf einem Computer sendet die Eingabetaste, `S` stellt zurück, `→` überspringt und Esc beendet den Ablauf. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, zum Beispiel „etwa 2 Min.“

Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

Aufgaben mit einer Frage an dich werden dabei ausgelassen: Sie brauchen deine Antwort, keinen Tipp.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Sie prüft neue Nachrichten, sobald 40 eingegangen sind oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Belege werden innerhalb einer Stunde bei der nächsten Prüfung berücksichtigt.

Nachts, von 00:00 bis 06:30, werden Prüfungen pausiert. Neue Nachrichten werden trotzdem gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei „Prüfungen“: „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht da warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, steht die Zeile auf dem Computer oben. Dort wird nur während einer Prüfung eine kurze Meldung angezeigt oder wenn eine Prüfung fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare werden in ihrem eigenen Tempo geprüft.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht oberhalb deiner Aufgaben, was bei allen gelesenen Quellen gefunden wurde, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Meldung bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem passenderen Zeitpunkt zurückgehalten wird, zum Beispiel bis zur morgendlichen Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen. Angezeigt werden, wer geschrieben hat, der Betreff oder die ersten Wörter sowie die neue Aufgabe oder der Grund, warum nichts nötig war, zum Beispiel „Nur in cc, ein Teammitglied antwortet“ oder „Meeting bereits für Donnerstag angesetzt“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn samt dem Gesprächskontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Wenn du darunter tippst, erscheinen die übrigen. Eine Zahl nach einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden für den Kontext und Versprechen gelesen, zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, zum Beispiel deine morgendliche Zusammenfassung oder eine Meldung zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. Nachrichten zu Abrechnung, Testversion oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, zum Beispiel **Ausführen** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** sagst du, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was darin geändert werden soll. Wenn du eine Eingabe angefangen, aber nicht abgeschickt hast, ist sie beim nächsten Mal noch da. Mit **Abbrechen** verwirfst du sie.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche neben den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage an dich direkt zu sehen, ansonsten oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Meldung steht **Rückgängig**. Wische die Meldung weg oder ziehe sie mit der Maus aus dem Fenster, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder in einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine, was du anderswo getan hast, mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, und zwar über die Konten des Arbeits- oder Privatbereichs der Aufgabe. Die Verknüpfung wird nicht in der Aufgabe angezeigt. Sie ist Teil deines [Datenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. In der Antwort wird nur genannt, was sich geändert hat, zum Beispiel eine Zurückstellung und bis wann. Wenn deine Machine etwas nicht ändern konnte, zum Beispiel ein Fälligkeitsdatum, sagt sie das.

Unter **…**:

- **Übergeben…**: Übertrage die Aufgabe an ein Teammitglied, [Claude Code oder Codex](hand-to-agent.md), oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel „Benenne sie in … um“. Dein Titel bleibt bestehen.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, nicht aber bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land als Aufgabe angelegt. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsangaben auf der Rechnung. Automatisch bezahlte Rechnungen, zum Beispiel per Lastschrift oder mit einer gespeicherten Karte, werden nicht als Aufgabe angelegt. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant war, zum Beispiel eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie wird als „Nicht mehr nötig“ unter **Erledigt / verworfen** abgelegt. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemand anderen als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, zum Beispiel weil jemand gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe noch einmal auf **Senden**, um den Entwurf unverändert abzuschicken.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie als „Nicht nötig“ unter **Erledigt / verworfen** abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp auf die wichtigsten Aktionen hingewiesen: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp verschwindet endgültig, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich die Kopfzeile der Aufgaben und nennt, wer am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf erstellt, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, gegebenenfalls die Organisation, aber nicht nur, weil jemand dort arbeitet, außerdem das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt des Eingangs. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, wenn es im Graph vorhanden ist, sonst die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, zum Beispiel weiße Schrift auf transparentem Hintergrund oder ein breites Schriftlogo, wird ebenfalls durch die Initiale ersetzt.

Manchmal steht in einer unauffälligen Zeile, was unbekannt ist, zum Beispiel „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn der letzte Austausch mit der Person länger her ist oder unbeantwortet blieb, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer unauffälligen Zeile, aus welcher Nachricht er stammt, daneben das Logo des Dienstes. Tippe darauf, um den Thread zu lesen. Beim Entwurf wird das Logo des Zielorts angezeigt. So siehst du sofort, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Basiert der Entwurf auf einer Eingabe an anderer Stelle, zum Beispiel einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile verschwindet, wenn ein Update den Entwurf ersetzt.

Ein Chat in Slack, WhatsApp, Telegram, Intercom und anderen Diensten wird als eine Unterhaltung angezeigt, mit den ältesten Nachrichten zuerst: vor der Nachricht, um die es bei der Aufgabe geht, und den Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts. Die Nachricht, auf die sich die Aufgabe bezieht, ist mit „Diese Aufgabe“ markiert und wird beim Öffnen angezeigt. Mit **Frühere Nachrichten anzeigen** werden ältere Nachrichten hinzugefügt. Bei einer E-Mail wird der Rest des Threads ober- und unterhalb eingeklappt angezeigt.

Eine Nachricht wird in der Suche, im Graph, in den Antworten von Ask und bei der letzten Prüfung genauso geöffnet und mit „Diese Nachricht“ oder „Neue Nachrichten“ gekennzeichnet.

Mit **In Gmail öffnen** wird die E-Mail in dem Gmail-Konto geöffnet, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, wenn du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht bereits in der Kopfzeile stehen, zum Beispiel vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. Der Link einer Aufgabe zu ihrer eigenen Nachricht öffnet sie ebenfalls hier. Unten steht **In Slack öffnen**.

Unter **Details** stehen Name, Projekt und Bereich. Tippe auf einen Eintrag, um ihn zu ändern. Außerdem werden deine letzte Notiz und das Ergebnis eines Coding-Agenten angezeigt. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ führt ein Link zu deiner letzten Nachricht an die Person, auf die du wartest, zum Beispiel „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N` kannst du eine Aufgabe für alles Mögliche erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Deine Machine findet auch die E-Mail, auf die sie sich bezieht, selbst wenn sie älter ist.

Wenn du den Vorgang schließt, bevor du die Aufgabe hinzufügst, sind dein Text und deine Auswahl beim nächsten Mal noch da. Dateien bleiben nicht erhalten. Mit **Verwerfen** in der Meldung werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst das auch in deiner eigenen Sprache tun. Das Kalendersymbol bietet schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht, zum Beispiel eine E-Mail oder eine Nachricht aus Slack, Teams, WhatsApp, Telegram oder einem anderen Dienst, auf den The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis siehst du, woher es kommt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in das Formular. Auf dem Handy kannst du mit der danebenliegenden Kamera ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, während sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe anzusehen.
