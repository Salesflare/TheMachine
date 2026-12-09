---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2ddc97b38d5ebec8
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Thema, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wurde ein letzter Schritt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, ausgeführt, während du nicht da warst. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (sie braucht zuerst deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Besprechungsbriefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Zugeklappt. Aufgaben, bei denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Zugeklappt. Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden steht in einer kurzen Mitteilung, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach ‚Erledigt‘ verschoben.“ oder „Gesendet. Bis Mo. auf ‚Später‘ verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter „Später“ und „Erledigt“.

Unter **Für dich** stehen überfällige oder bis morgen fällige Aufgaben zuerst, dann Fragen aus deiner Fleet, danach Nachfassaktionen eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach der Rest, neueste zuerst. Die Seitenleiste behält dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, etwa „PR #3451 wurde zusammengeführt“, die Aufgabe aber noch nicht geschlossen wurde. Mit **Wieder öffnen** kommt sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht das anzeigt, wird die Aufgabe nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Eine Aufgabe, die du selbst schon erledigt hast, etwa mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl das nicht der Fall ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht das deutlich an der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, niemals mit dem Namen, den sie angegeben hat. Deine Machine überprüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** gefolgt von diesem Schritt. Sie bleibt zugeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist später am selben Tag zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Dabei steht, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefert, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis geschlossen, und **Rückgängig** wird angezeigt. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingegangen ist, kommt die Aufgabe mit **Schreib eine kurze Erinnerung** im Chat zurück. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, prüft deine Machine das Ergebnis anhand dessen, was im Nachrichtenverlauf vereinbart wurde, etwa anhand des Preises, Textes oder Links, den du geschickt hast. Sie wird nur geschlossen, wenn alles übereinstimmt, und zeigt an, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übergangen hat oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe mit einem entsprechenden Hinweis zurück.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** darauf verwiesen. So entsteht aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, sobald es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise überprüft. Deine Machine liest die Seite nur, wie jede andere Besucherin oder jeder andere Besucher, und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück, mit „Überprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, bei der es seit einer Woche nichts Neues gibt, wird von „Für dich“ nach **Älter** verschoben, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst kommen. Als „nichts Neues“ gelten weder neue Nachrichten zur Aufgabe noch Aktionen von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen ein Versand läuft, bleiben unter „Für dich“. Mit **Alle verwerfen** werden alle Aufgaben unter „Älter“ nach einer Bestätigung als nicht nötig markiert. Mit **Nicht nötig** geht das einzeln. In beiden Fällen kannst du es mit **Rückgängig** rückgängig machen. Gibt es etwas Neues zu einer Aufgabe, kommt sie zurück zu „Für dich“.

Bei einer Aufgabe, die eine Woche lang niemand angefasst hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt sie offen, und deine Machine fragt nie wieder danach. Kommt eine weitere Woche lang keine Antwort, wird sie unter „Kommt später zurück“ zugeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schickst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Einmal pro Woche kann für ein Projekt, zu dem es nichts Neues gibt und bei dem keine Aufgabe offen ist, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden. Höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn nichts dich braucht, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während sie etwas überprüft, wacht sie auf und sagt Bescheid. Wenn eine Überprüfung fehlgeschlagen oder verspätet ist, wird es ebenfalls angezeigt, mit **Jetzt prüfen** darunter.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art davon anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, bringt dich **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, etwa wenn ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Titel deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen und sie mit **Kopieren** an beliebiger Stelle einzufügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Ohne aktuelle Zusammenfassung wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie dort lesen und senden darf, wird ebenfalls verschoben. Mit **Rückgängig** in der Mitteilung verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, aus denen sie entstanden ist, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird nichts verschoben, bis du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie andere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein geschäftliches Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für eines deiner anderen Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin oder ein Kunde auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder angelegt hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber niemals, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, sofern du keinen anderen Weg auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail geschickt wurde. Sie wird niemals in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander durch sie gehen, jeweils eine nach der anderen und in der Reihenfolge der Liste. Dabei wird jeder Entwurf vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ wird die Aufgabe als erledigt markiert und du gehst weiter. Mit „Rückgängig“ kannst du das rückgängig machen. Auf einem Computer sendet Enter, was auf dem Bildschirm steht. Mit `D` markierst du eine Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `→` überspringst du sie und mit Esc beendest du den Ablauf. In der Kopfzeile steht, wie lange es bei deinem Tempo dauert, etwa „ca. 2 Min.“

Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

Aufgaben mit einer Frage an dich sind davon ausgenommen: Sie brauchen deine Antwort und nicht nur einen Tipp.

## Jetzt prüfen

Deine Machine liest jede Quelle rund um die Uhr alle paar Minuten. Neue Nachrichten auf WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen: „Nachts pausiert, holt um 06:30 auf“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. **Jetzt prüfen** startet immer sofort eine Prüfung.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgabe offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, findest du die Zeile auf einem Computer ganz oben. Eine kurze Zeile wird dort nur angezeigt, während eine Prüfung läuft oder wenn eine fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde, aus allen gelesenen Quellen. Zum Beispiel: „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem passenden Zeitpunkt zurückgehalten wird, etwa bis zur morgendlichen Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um die einzelnen E-Mail-Unterhaltungen, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen. Angezeigt werden, wer geschrieben hat, der Betreff oder die ersten Wörter und die neue Aufgabe oder der Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Besprechung für Donnerstag steht bereits fest“. Wenn die Prüfung nur einen ungenauen Grund ergab, wird kein Grund für den Nachrichtenverlauf angezeigt. Tippe darauf, um die Nachricht samt dem Gesprächskontext zu lesen.

Die ersten 10 werden angezeigt. Mit einem Tipp darunter werden die übrigen eingeblendet. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, gelten aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder eine Mitteilung zu einer Fehlerbehebung, werden niemals gelesen oder aufgeführt. E-Mails zu Abrechnung, Testversion oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe nicht abschickst, ist sie noch da, wenn du zurückkommst. Mit **Abbrechen** wird sie verworfen.

Mit **Als erledigt markieren** sagst du, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage an dich direkt zu sehen. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste, und in der Mitteilung wird **Rückgängig** angezeigt. Wische die Mitteilung weg oder ziehe sie mit der Maus aus dem Fenster, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du es anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einer Besprechung? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast, in den Konten des zugehörigen Bereichs „Arbeit“ oder „Privat“. Das wird nicht bei der Aufgabe angezeigt. Es ist Teil deines [Wissenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Überprüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird ausgeblendet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird an der Stelle fortgesetzt, an der er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsangaben auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einer Besprechung, wird danach automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder Übergabe an eine andere Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie einliest. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe noch einmal auf **Senden**, um den Entwurf unverändert abzuschicken.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe richtet sich nach dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts verschickt wird, bis du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben in „Aufgaben“ eine Nachricht und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf vorbereitet, damit sie bereit ist, wenn du ankommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen die Person, um die es geht, gegebenenfalls die Organisation (aber nicht allein deshalb, weil dort jemand arbeitet), das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt des Eingangs. Tippe auf einen Namen, um die zugehörige Seite im Graph zu öffnen.

Bei einem Namen und einer Organisation wird das Foto oder Logo angezeigt, sofern im Graph vorhanden. Andernfalls erscheinen die Initialen. Wenn ein Logo in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls die Initiale angezeigt.

Manchmal weist eine unauffällige Zeile darauf hin, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Kontakt lange her oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Ein Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer unauffälligen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des entsprechenden Dienstes. Tippe darauf, um den Nachrichtenverlauf zu lesen. Beim Entwurf wird das Logo des Ziels angezeigt. So siehst du sofort, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf einer Eingabe von jemand anderem an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, älteste Nachricht zuerst: die Nachrichten vor der Nachricht, auf die sich die Aufgabe bezieht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts. Die Nachricht zur Aufgabe ist mit „Diese Aufgabe“ markiert und wird beim Öffnen angezeigt. Mit **Frühere Nachrichten anzeigen** werden ältere Nachrichten ergänzt. Bei einer E-Mail ist der restliche Nachrichtenverlauf darüber und darunter zugeklappt.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, niemals als roher Text wie `<mailto:…>`.

Eine Nachricht lässt sich auf dieselbe Weise über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung öffnen. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht bereits in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. Über den Link einer Aufgabe zur zugehörigen Nachricht lässt sie sich ebenfalls hier öffnen. Im Menü **⋮** findest du **In Slack öffnen**.

Unter **Details** werden der Name, das Projekt und der Bereich der Aufgabe (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Programmierassistenten angezeigt. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die betreffende Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N`) kannst du eine Aufgabe für alles Mögliche anlegen. Beim Erstellen wird nichts verschickt. Wenn du weder **Arbeit** noch **Privat** auswählst, landet die Aufgabe dort, wo sie hingehört, je nachdem, um wen und was es geht. Außerdem findet sie die E-Mail, auf die sie sich bezieht, auch wenn diese schon älter ist.

Wenn du das Formular vor dem Hinzufügen schließt, bleiben deine Eingaben und Auswahlen beim nächsten Mal erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Nachricht werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst das auch in deiner eigenen Sprache eingeben. Das Kalendersymbol bietet schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Füge die zugehörige Nachricht hinzu: eine E-Mail, eine Nachricht aus Slack, Teams, WhatsApp, Telegram oder einem anderen Dienst, auf den The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen Quelle, Absender und Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: Aus einer PDF- oder Textdatei erstellt sie die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
