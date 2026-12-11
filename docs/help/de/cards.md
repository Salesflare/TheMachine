---
title: Aufgaben
area: cards
summary: Für alles, was dich braucht, gibt es eine Aufgabe, die du nur noch bestätigen musst. Hier erfährst du, was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 4e30b1f0ec21e727
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Anliegen gibt es eine Aufgabe, ganz gleich, über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben wird ein letzter Schritt angezeigt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, der in deiner Abwesenheit abgeschlossen wurde. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy benachrichtigt dich.
- **Für dich**: Alles, was auf dich wartet, zuerst mit dem, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einer Besprechungszusammenfassung oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, bei denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen als Nächstes jemand anderes dran ist (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden steht kurz da, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Zu Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gegangen sind, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, anschließend Nachfassnachrichten eines Boards und danach der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist: Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Neuigkeit sortiert. Die Seitenleiste behält dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine die Aufgabe für erledigt hält, etwa „PR #3451 zusammengeführt“, sie aber noch nicht geschlossen ist. Mit **Wieder öffnen** kommt sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wird eine Nachricht dazu angezeigt, schließt sich die Aufgabe nach einem Tag von selbst. Dabei gibt es **Rückgängig**. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Eine Aufgabe, die du bereits selbst erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer bekannten Person aussieht, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft eine solche Nachricht mit der Person unter der Adresse, die du bereits kennst, nie mit der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Das Gleiche gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist später am selben Tag erst zum Fristzeitpunkt oder nach Ablauf am nächsten Morgen. Sie nennt dann, auf wen sie noch wartet.

Geht es bei einer Aufgabe um ein Ergebnis, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen: Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt für eine Erinnerung nichts eintrifft, kommt sie mit **Schreib eine kurze Erinnerung** in ihrem Chat zurück. Was als erledigt gilt, kannst du im Chat ändern.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit der Vereinbarung im zugehörigen Thread, zum Beispiel mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie geprüft hat. Gibt es Abweichungen, wurde deine Zustimmung übersprungen oder ist dein eigener Teil eines Tauschs noch offen, kommt die Aufgabe mit einem entsprechenden Hinweis zurück.

Wenn die Antwort der anderen Person bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an sie, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So gehört zu einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Ist das Ergebnis dort zu sehen und war es zu Beginn der Wartezeit noch nicht vorhanden, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Person auch und sendet niemals etwas.

Ist das Ergebnis nicht auf der Seite zu sehen und liegt die Frist noch in der Zukunft, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, bei der es seit einer Woche nichts Neues gibt, wird von „Für dich“ zu **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst. „Nichts Neues“ bedeutet: keine neue Nachricht dazu und keine Aktivität von dir, etwa eine Chatnachricht, eine Änderung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einem ausstehenden Versand bleiben unter „Für dich“. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Das entspricht **Nicht nötig** für einzelne Aufgaben. Dabei gibt es **Rückgängig**. Bei neuen Aktivitäten kommt eine Aufgabe zurück zu „Für dich“.

Fragt eine Aufgabe, die eine Woche lang niemand angefasst hat, einmal **Noch nötig?**, schließt **Nicht nötig** sie. Dabei gibt es **Rückgängig**. **Behalten** lässt sie offen, und die Frage wird nie wieder gestellt. Kommt eine weitere Woche lang keine Antwort, wird die Aufgabe unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, etwas änderst, sie zurückstellst oder eine neue Nachricht eintrifft, kommt sie wieder zurück.

Einmal pro Woche kann es für ein ruhiges Projekt, bei dem nichts offen ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Das passiert höchstens dreimal pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine Pause und deine Liste bleibt leer. Während sie prüft, meldet sie sich und zeigt an, dass sie arbeitet. Ist eine Prüfung fehlgeschlagen oder überfällig, steht es in der Statuszeile. Darunter gibt es **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, bringt **Alle anzeigen** dich zurück zur Gesamtansicht. Eine Meldung über deine Machine selbst, etwa dass ein Teil ständig neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste nennt deine letzte morgendliche oder abendliche Zusammenfassung und ihre Inhalte, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Gibt es keine aktuelle Zusammenfassung, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für den ausgewählten Bereich.

Bei einer Projektaufgabe steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie lesen und senden darf, wechselt mit ihr. Mit **Rückgängig** in der Meldung verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um weiterzumachen, und alle Nachrichten, aus denen sie hervorgegangen ist, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt, und erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann jederzeit die Nachrichten lesen, aus denen sie hervorgegangen ist. Wenn sie andere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für ein anderes Unternehmen von dir gehören zu den Aufgaben dieses Unternehmens. Und eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Nachricht von einem Kunden auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) in Bezug auf die Arbeit, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder einem Bereich zugeordnet hast, bleibt immer dort. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nicht, wohin sie antwortet: Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, sofern du keinen anderen Weg auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, über die ihre E-Mail eingegangen ist. Sie wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ eine nach der anderen bearbeiten, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, zusammen mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ markierst du die Aufgabe als erledigt und gehst weiter. Dabei gibt es Rückgängig. Auf einem Computer sendet Enter den angezeigten Inhalt, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Durchgang. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, zum Beispiel „etwa 2 Min.“.

Mit **Änderungen anfragen** wird ein Eingabefeld anstelle der Schaltflächen geöffnet. Strg+Enter (⌘Enter auf einem Mac) sendet deinen Text, und mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deine Worte. Mit Enter gehst du weiter, während der Text überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Auch eine Aufgabe, die dir eine Frage stellt, ist im Durchgang dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die gerade noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal gehen innerhalb von etwa 15 Sekunden ein. Sie prüft neue Inhalte, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 Uhr gemeinsam geprüft. So sind deine Aufgaben vor der morgendlichen Zusammenfassung bereit. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, Aufholen um 06:30“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie üblich weiter, bis du eine Stunde lang nicht mehr aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

**Jetzt prüfen** liest sofort alle Quellen. Wenn nichts offen ist, tippe auf die Statuszeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Sind Aufgaben offen, erscheint die Zeile oben auf dem Computer. Sie wird nur während einer Prüfung angezeigt oder wenn eine fehlgeschlagen oder überfällig ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare folgen ihrem eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was sie in allen gelesenen Quellen gefunden hat, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung: Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, der Betreff oder die ersten Worte sowie die zugehörige neue Aufgabe oder der Grund, warum nichts nötig war, etwa „Nur in CC, ein Teammitglied antwortet“ oder „Besprechung für Donnerstag steht bereits“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird für einen Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn samt dem Gesprächskontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten der Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mail. E-Mails deiner Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Korrektur, werden nie gelesen oder aufgeführt. E-Mails zu Rechnungen, deinem Testzeitraum oder einer Einladung werden wie üblich gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Änderungen anfragen** steht, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran zu ändern ist. Wenn du den Text nur teilweise eingegeben hast, wartet er dort, bis du zurückkommst. Mit **Abbrechen** wird er verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zusammen mit den anderen, wenn alle in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Meldung kannst du **Rückgängig** wählen. Wische die Meldung weg oder ziehe sie mit der Maus aus dem Fenster, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du es anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder in einer Besprechung? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast, über die Konten des zugehörigen Arbeits- oder Privatbereichs. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn etwas auf andere Weise erledigt werden soll, sag es im **Chat** der Aufgabe. Die Antwort nennt nur, was geändert wurde, zum Beispiel eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, etwa ein Fälligkeitsdatum, steht das ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied oder [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa mit „Benenne sie um in …“. Dein Titel bleibt bestehen.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch von selbst wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, Fälligkeitsdatum und den Zahlungsangaben aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder hinterlegter Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einer Besprechung, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** mit dem Vermerk „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemand anderen als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass es bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn nach dem Erstellen deines Entwurfs jemand anderes in derselben Unterhaltung geschrieben hat, wird **Senden** angehalten: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke noch einmal auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine Aufgabe, die noch wichtig ist, richtet sich nach dem neuen Plan. Gibt es nichts mehr zu tun, wird sie unter **Erledigt / verworfen** mit dem Vermerk „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Erklärung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass erst dann etwas gesendet wird, wenn du auf **Senden** drückst. Ein Tipp verschwindet dauerhaft, sobald du seine Schaltfläche verwendest oder auf × drückst.

An deinem ersten Tag begrüßt dich oben in „Aufgaben“ eine Nachricht. Sie nennt, wer am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen und ist bereit, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. Die Zeile darunter nennt, worum es geht, gegebenenfalls die Organisation, das Projekt, „Arbeit“ oder „Privat“ und den Zeitpunkt des Eingangs. Die Organisation wird nur angezeigt, wenn die Aufgabe sie betrifft, nicht einfach deshalb, weil jemand dort arbeitet. Tippe auf einen Namen, um die entsprechende Seite im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, falls es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was unbekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Austausch schon lange her oder unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er hervorgegangen ist, zusammen mit dem Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat wird als Unterhaltung mit Eingabefeld zum Antworten geöffnet, eine E-Mail als Thread mit **Antworten** darunter. Beim Entwurf zeigt das Logo, wohin er gesendet wird. So siehst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht es in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten zum neuesten Beitrag: mit den Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, und den Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten zur Aufgabe sind mit „Diese Aufgabe“ markiert und werden in einem Posteingang, Chat oder E-Mail-Thread angezeigt. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail ist der restliche Thread darüber und darunter eingeklappt. **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt die Unterhaltung und zeigt die Aufgabe.

Wenn sich die Unterhaltung im Posteingang befindet, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche des Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Drücke darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als reiner `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und darin scrollen, während ihre Bilder noch geladen werden.

Eine Nachricht lässt sich genauso aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung öffnen. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht bereits im Kopf der E-Mail enthalten sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, wird der Abschnitt nicht angezeigt.

Bei einer Antwort in einem Slack-Thread werden auch die Nachrichten vor dem Start des Threads angezeigt. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich (tippe darauf, um etwas zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie hervorgegangen ist, findest du unter **Details**.

Bei einer Aufgabe mit dem Vermerk „Wartet auf“ führt ein Link zu deiner letzten Nachricht an die Person, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N`) kannst du für alles eine Aufgabe erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird sie anhand der Person und des Themas dem passenden Bereich zugeordnet. Auch die E-Mail, auf die sie sich bezieht, wird gefunden, selbst wenn sie schon älter ist.

Schließt du das Fenster, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Meldung entfernst du sie.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner Sprache. Über das Kalendersymbol findest du Schnelloptionen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen Quelle, Absender und Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt die Aufgabe anhand einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
