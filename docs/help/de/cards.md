---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich betrifft, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: bdd24291e4f8b73e
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas deine Aufmerksamkeit braucht. Eine Aufgabe pro Thema, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben siehst du den letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Problem, das erledigt wurde, während du weg warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Dein Handy bekommt ebenfalls Bescheid.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, kommt zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und **Ausführen** oder **Senden** setzt es um), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Tatsache oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Besprechungsbriefing oder der täglichen Zusammenfassung ein Hinweis, dass du es nur lesen musst und nichts zu tun ist (**Erledigt** blendet es aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die offenbar schon erledigt sind, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden steht in einer kurzen Nachricht, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Zu ‚Erledigt‘ verschoben.“ oder „Gesendet. Bis Mo. auf ‚Später‘ verschoben.“ Wenn eine Antwort nur die Arbeit zusagt, etwa „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Über **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter „Später“ und „Erledigt“.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und schließlich alles andere. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist: Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Aktualität. Die Seitenleiste behält dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass die Aufgabe erledigt ist, etwa „PR #3451 zusammengeführt“, sie aber noch nicht geschlossen wurde. Über **Wieder öffnen** kommt sie zurück auf deine Liste, und deine Machine lernt daraus. Solche Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht sie anzeigt, wird sie nach einem Tag automatisch geschlossen und bietet **Rückgängig**. Andernfalls wartet sie auf **Als erledigt markieren**.

Eine Aufgabe, die du bereits selbst erledigt hast, etwa mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht das ganz klar in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nie bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** mit dem nächsten Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, zum Fristzeitpunkt, wenn dieser noch heute liegt, oder am nächsten Morgen, sobald die Frist abgelaufen ist. Dabei steht, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis automatisch geschlossen und bietet **Rückgängig**. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eingetroffen ist, erscheint sie wieder mit **Schreib eine kurze Erinnerung** im Chat. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor sie geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, zum Beispiel mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, jemand deine Freigabe übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, erscheint die Aufgabe wieder und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite zum Zeitpunkt, an dem sie nachhaken soll. Wenn das Ergebnis dort erscheint und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen genauso geprüft. Die Seite wird nur gelesen, wie von jeder anderen Besucherin und jedem anderen Besucher, und es wird nie etwas gesendet.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht abgelaufen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ samt Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wandert von „Für dich“ zu **Älter**, damit nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst kommen. Als „nichts Neues“ gelten keine neuen Nachrichten zur Aufgabe und keine Aktionen von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einem anstehenden Versand bleiben unter „Für dich“. **Alle verwerfen** markiert alle Aufgaben unter „Älter“ nach einer Bestätigung als nicht nötig. Das geht genauso wie einzeln über **Nicht nötig**, jeweils mit **Rückgängig**. Gibt es etwas Neues zu einer Aufgabe, kommt sie zurück zu „Für dich“.

Eine Aufgabe, die seit einer Woche niemand angefasst hat, fragt einmal: **Noch nötig?** Über **Nicht nötig** wird sie geschlossen, mit **Rückgängig**. **Behalten** lässt sie offen, und sie fragt nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird sie unter „Kommt später zurück“ eingeklappt. Die Zahl auf dem App-Symbol und in der morgendlichen Zusammenfassung zählt sie dann nicht mehr mit. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, kommt sie wieder zurück.

Ein Projekt, bei dem es ruhig geworden ist und keine Aufgabe offen ist, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, wartet deine Machine und die Liste bleibt leer. Während sie etwas prüft, wird sie aktiv und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht das in der Zeile, mit **Jetzt prüfen** darunter.

Über **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Ein Hinweis zu deiner Machine selbst, etwa zu einem Teil, das immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und erscheint nur unter „Alle“.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Über **Kopieren** kannst du sie einfügen, wo du möchtest. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf all deinen Geräten, bis die nächste Zusammenfassung erscheint.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Über **Projekt** unter **Details** kannst du das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Über **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Welche Inhalte deine Machine lesen und von wo sie senden darf, ändert sich dabei mit. Über **Rückgängig** in der Nachricht verschiebst du sie zurück.

Wenn eine Aufgabe den Wechsel in deinen anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie über **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeitskonto, das du als „Privat“ gekennzeichnet hast, gilt als privat. E-Mails zu einer deiner anderen Firmen landen bei den Aufgaben dieser Firma. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder abgelegt hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe erscheint und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach einem Verschieben, sofern du keinen anderen Weg auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail geschickt wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, kannst du über **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander durch sie gehen, in der Reihenfolge der Liste. Jede Aufgabe wird mit dem vollständigen Entwurf angezeigt. Du kannst **Senden**, **Ausführen**, **Änderungen anfragen**, **Zurückstellen** oder **Überspringen**. Am Computer sendet die Eingabetaste den angezeigten Inhalt, `S` stellt zurück, `→` überspringt und Esc beendet. In der Kopfzeile steht, wie lange das in deinem Tempo dauert, etwa „ungefähr 2 Min.“

Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

Aufgaben mit einer Frage an dich sind davon ausgenommen: Sie brauchen deine Antwort, keinen Tipp.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten über WhatsApp, Telegram und Signal treffen in etwa 15 Sekunden ein. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereitstehen. Unter „Verbindungen“ steht bei Prüfungen: „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, schreibst, scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht aktiv warst. Über **Jetzt prüfen** wird immer sofort geprüft.

**Jetzt prüfen** liest alle Quellen sofort. Wenn keine Aufgabe offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, findest du die Zeile am Computer oben. Sie erscheint dort nur, solange eine Prüfung läuft oder fehlgeschlagen beziehungsweise verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile mit den Ergebnissen aus allen gelesenen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Sie bezieht sich nur auf diese Prüfung: Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem besseren Zeitpunkt, etwa der morgendlichen Zusammenfassung, warten soll, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Worte und die neue Aufgabe oder den Grund, warum keine nötig war. Zum Beispiel: „Nur in Cc, ein Teammitglied antwortet“ oder „Besprechung für Donnerstag steht bereits“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird für einen Thread kein Grund angezeigt. Tippe darauf, um die Nachricht mit dem Gesprächskontext zu lesen.

Die ersten 10 werden angezeigt. Über einen Tipp darunter siehst du den Rest. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht erscheint nur einmal. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden für den Kontext und für Versprechen gelesen, gelten aber nicht als neue E-Mails. E-Mails, die deine Machine selbst an dich sendet, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Korrektur, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testphase oder Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Über **Änderungen anfragen** kannst du sagen, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereitsteht, was daran geändert werden soll. Wenn du den Text nur zum Teil eingegeben hast, wartet er dort, bis du zurückkommst. Über **Abbrechen** wird er verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage an dich direkt zu sehen. Sonst findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste, mit **Rückgängig** in der Nachricht. Wisch die Nachricht weg oder zieh sie mit der Maus aus der Liste, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa durch eine Antwort in Gmail oder Slack oder in einer Besprechung? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitige Aktivität mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast, über die Konten des Bereichs „Arbeit“ oder „Privat“. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissenexports](knowledge-export.md). Über **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn du die Aufgabe auf andere Weise erledigen möchtest, sag es im **Chat** der Aufgabe. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, [Claude Code oder Codex](hand-to-agent.md), oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe verschwindet. Optional kannst du den Grund **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt** auswählen. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Über **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie erscheint auch automatisch wieder, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe eingeordnet. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du noch selbst bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsdetails auf der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, zum Beispiel eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Über **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einer Besprechung, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Über **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil die Person gefragt wurde und zugestimmt hat, wird sie automatisch geschlossen. Über **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen**. Drück noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Eine Aufgabe, bei der nichts mehr zu tun ist, wird unter **Erledigt / verworfen** mit dem Hinweis „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ samt Begründung. Über **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** drückst. Ein Tipp verschwindet endgültig, sobald du seine Schaltfläche verwendest oder auf × drückst.

Am ersten Tag begrüßt dich deine Aufgabenliste oben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf vorbereitet, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, bei Bedarf die Organisation, das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Die Organisation wird nur angezeigt, wenn sie für die Aufgabe relevant ist, nicht allein deshalb, weil jemand dort arbeitet. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Personen und Organisationen wird das Foto oder Logo angezeigt, wenn es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn der letzte Austausch lange zurückliegt oder noch unbeantwortet ist. Außerdem werden nicht verbundene Kanäle genannt, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer unauffälligen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um den Thread zu lesen. Das Logo neben dem Entwurf zeigt, wohin er gesendet wird. So erkennst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn sich der Entwurf auf die Eingabe einer anderen Person an anderer Stelle stützt, etwa auf einen Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie verschwindet, sobald eine Aktualisierung den Entwurf ersetzt.

Ein Chat in Slack, WhatsApp, Telegram, Intercom und anderen Diensten wird als eine Unterhaltung angezeigt, chronologisch sortiert: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App. Die Nachricht, auf die sich die Aufgabe bezieht, ist mit „Diese Aufgabe“ markiert und wird geöffnet angezeigt. Über **Frühere Nachrichten anzeigen** kommen ältere Nachrichten hinzu. Bei einer E-Mail ist der restliche Thread oberhalb und unterhalb davon eingeklappt.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten hinter **•••** eingeklappt, wie in Gmail. Drück darauf, um sie zu sehen. Links und Adressen werden als Links dargestellt, nie als unformatierten `<mailto:…>`-Text.

Eine Nachricht wird auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung geöffnet und mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Über **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, falls du sie installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht bereits in ihrer Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Wenn es nichts hinzuzufügen gibt, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. Der Link einer Aufgabe zu ihrer eigenen Nachricht öffnet sie ebenfalls hier, mit **In Slack öffnen** im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Außerdem siehst du dort deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt; die zugehörige Nachricht findest du unter **Details**.

Bei einer Aufgabe mit dem Hinweis „Wartet auf“ führt ein Link zu deiner letzten Nachricht an die Person, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Über **Neue Aufgabe** (unter **Suchen** am Computer, **+** auf dem Handy oder `N`) kannst du eine Aufgabe für alles erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, landet sie dort, wo sie hingehört, je nachdem, um wen und was es geht. Die Aufgabe findet auch die E-Mail, zu der du nachfassen möchtest, selbst wenn sie älter ist.

Wenn du die Aufgabe vor dem Hinzufügen schließt, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Über **Verwerfen** in der Nachricht kannst du sie entfernen.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner Sprache. Das Kalendersymbol bietet schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe erscheint regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Firmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, etwa eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, die deine Machine hat. Suche nach Text oder Absender. In jedem Treffer stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien in das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Über × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie daran arbeitet. Es reichen auch Dateien allein: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
