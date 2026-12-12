---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b3ea8b4f8d0c03
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Angelegenheit gibt es eine Aufgabe, egal über wie viele Nachrichten sie sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben siehst du den letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem. Er wurde erledigt, während du nicht da warst. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst. Es gibt nichts zu tun (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappt findest du hier Aufgaben, zu denen es seit einer Woche nichts Neues gab (siehe unten).
- **Wartet auf andere**: Eingeklappt findest du hier Aufgaben, bei denen als Nächstes jemand anderes dran ist (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die schon abgeschlossen zu sein scheinen, sind als **Sieht erledigt aus** markiert.

Nach dem Senden steht in einer kurzen Nachricht, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, ganz oben. Danach folgen Fragen aus deiner Fleet, dann Nachfassnachrichten eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge bei.

**Sieht erledigt aus** bedeutet, dass deine Machine ein Zeichen dafür gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Dabei kannst du sie mit **Rückgängig** wiederherstellen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie bereits selbst erledigt hast, etwa durch eine Antwort in Gmail oder Slack. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer bekannten Person aussieht, etwa sam@acme-corp.example statt sam@acmecorp.example, steht in der Aufgabe klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft eine solche Nachricht bei der Person unter der Adresse, die du bereits hast, und nie bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie liegt eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor ihrem Termin zurück, am Termin selbst, wenn er noch heute ist, oder am nächsten Morgen, wenn der Termin bereits verstrichen ist. Sie zeigt an, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, zu dem du nachfassen solltest, nichts eintrifft, kommt sie mit **Schreib eine kurze Erinnerung** im Chat zurück. Sag im Chat, wenn sich ändern soll, was als erledigt gilt.

Bevor die Aufgabe geschlossen wird, gleicht deine Machine das Ergebnis mit der Vereinbarung im zugehörigen Thread ab, etwa mit dem Preis, Text oder Link, den du geschickt hast. Sie wird nur geschlossen, wenn alles übereinstimmt, und nennt, was geprüft wurde. Weicht etwas ab, wurde dein Okay übersprungen oder ist dein eigener Teil eines Tauschs noch offen, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa einer Antwort auf eine Nachricht an die Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** dorthin verknüpft. So gehört eine Antwort immer nur zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn es dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise überprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nie etwas.

Wenn es auf der Seite noch nicht zu sehen ist und der Termin noch bevorsteht, liest deine Machine die Seite am Morgen nach dem Termin ein weiteres Mal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gab, wird von Für dich nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben zuerst. Nichts Neues bedeutet: Es gab weder eine neue Nachricht zur Aufgabe noch eine Aktion von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, Aufgaben mit nahendem Termin und Aufgaben, bei denen etwas gesendet wird, bleiben unter Für dich. **Alle verwerfen** markiert mit einer Bestätigung alle Aufgaben unter Älter als nicht nötig. Das entspricht der Einzelaktion **Nicht nötig**, inklusive **Rückgängig**. Gibt es zu einer Aufgabe etwas Neues, kommt sie zurück zu Für dich.

Eine Aufgabe, die eine Woche lang niemand angefasst hat, fragt einmal **Noch nötig?**. **Nicht nötig** schließt sie mit **Rückgängig**. **Behalten** behält sie bei, und sie fragt nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr zur Zahl auf dem App-Symbol und zur morgendlichen Zusammenfassung gezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Einmal pro Woche kann es für ein Projekt, das ruhig geworden ist und keine offenen Aufgaben hat, eine Aufgabe mit einem konkreten nächsten Schritt geben, höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und lässt die Liste leer. Während sie prüft, wacht sie auf und zeigt es an. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht es in der Zeile, mit **Jetzt prüfen** darunter.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste werden alle Aufgaben oder nur eine Art davon angezeigt. Auf Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa dass ein Teil ständig neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile ganz oben in der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf all deinen Geräten, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den Bereich, nach dem du filterst.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** wird eine Aufgabe in deinen anderen Bereich verschoben. Welche Nachrichten sie lesen und senden darf, wird dabei ebenfalls geändert. Mit **Rückgängig** in der Nachricht verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt, und erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein geschäftliches Postfach, das du als Privat gekennzeichnet hast, zählt als Privat. E-Mails für ein anderes Unternehmen von dir gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine geschäftliche Adresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, nie aber, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der geschäftlichen Adresse, an die ihre E-Mail geschickt wurde, und wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, kannst du sie mit **Durchgehen** in der Kopfzeile von Für dich nacheinander abarbeiten, in der Reihenfolge der Liste. Jede Aufgabe wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit Erledigt markierst du eine Aufgabe als erledigt und gehst weiter. Mit Rückgängig kannst du die Aktion rückgängig machen. Am Computer sendet Enter den angezeigten Inhalt, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Durchgang. In der Kopfzeile steht, wie lange du bei deinem Tempo brauchst, etwa „ungefähr 2 Min.“

Mit **Änderungen anfragen** öffnet sich ein Eingabefeld anstelle der Schaltflächen. Ctrl+Enter (⌘Enter auf dem Mac) sendet deinen Text, Esc bringt dich zurück zur Aufgabe. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit Enter gehst du weiter, während sie umgeschrieben wird. Wenn der neue Entwurf fertig ist, erscheint er am Ende des Durchgangs als **Neuer Entwurf**.

Eine Aufgabe, die dir eine Frage stellt, ist ebenfalls dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie fertig sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege kommen bei der nächsten Prüfung dazu, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft. So sind deine Aufgaben vor der morgendlichen Zusammenfassung bereit. Unter Verbindungen steht bei Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, schreibst, scrollst, im Chat etwas eingibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht da warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

**Jetzt prüfen** liest alle Quellen sofort. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, findest du die Zeile oben auf dem Computer. Sie wird nur angezeigt, während eine Prüfung läuft oder wenn eine fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was in allen gelesenen Quellen gefunden wurde. Zum Beispiel: „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Angabe bezieht sich nur auf diese Prüfung. Aufgaben, die schon auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt warten soll, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol ihrer Quelle zu sehen: Wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht schon fest“. Wenn die Prüfung nur einen vagen Grund ergeben hat, wird für einen Thread kein Grund angezeigt. Tippe darauf, um die Nachricht und den Gesprächsverlauf zu lesen.

Die ersten 10 werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgelisteten Nachricht wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und für Versprechen gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder eine Benachrichtigung über eine Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Rechnungen, deiner Testphase oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen auch die Unterhaltung zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt auch die Unterhaltung zurück.

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, wenn ein Entwurf bereit ist, was darin geändert werden soll. Wenn du den Text nur teilweise eingibst, bleibt er gespeichert, bis du zurückkommst. Mit **Abbrechen** wird er verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer wird die Schaltfläche neben den anderen angezeigt, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt zu sehen. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Nachricht kannst du sie mit **Rückgängig** wiederherstellen. Wisch die Nachricht weg oder zieh sie mit der Maus aus der Ansicht, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten anderswo mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten des Arbeits- oder Privatbereichs. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn du die Aufgabe auf andere Weise erledigen möchtest, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn deine Machine etwas nicht ändern konnte, etwa ein Fälligkeitsdatum, sagt sie dir das.

Unter **…** findest du:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied oder [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Oder bitte im Chat darum, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch von selbst zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, nicht aber bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo du aufgehört hast, auch nach mehreren Wochen.

Eine Rechnung, die du selbst bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und Zahlungsangaben aus der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder mit einer gespeicherten Karte, zählen nicht dazu. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie wird als „Nicht mehr nötig“ nach **Erledigt / verworfen** verschoben. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemand anderen als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den betreffenden Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen**. Tippe erneut auf **Senden**, um den Entwurf unverändert abzuschicken.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Eine Aufgabe, bei der nichts mehr zu tun ist, wird als „Nicht nötig“ nach **Erledigt / verworfen** verschoben. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Sobald du die Schaltfläche verwendest oder auf × tippst, wird der Tipp nicht mehr angezeigt.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite Aufgaben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen und ist bereit, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, gegebenenfalls die Organisation, das Projekt, Arbeit oder Privat und wann die Aufgabe eingegangen ist. Die Organisation wird nicht allein deshalb genannt, weil jemand dort arbeitet. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Für einen Namen oder eine Organisation wird das Foto oder Logo angezeigt, wenn es im Graph vorhanden ist, andernfalls die Initialen. Ein Logo, das in dieser Größe schwer lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortzeichen, wird ebenfalls durch die Initiale ergänzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, danach nichts mehr“. Sie erscheint, wenn der letzte Kontakt mit der Person schon länger zurückliegt oder unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben diese Verbindung.

Ein Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Bei einer erledigten Aufgabe bleibt der Titel bestehen. Darunter steht, wie sie erledigt wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer unauffälligen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread angezeigt, mit **Antworten** darunter. Das Logo zeigt, wohin der Entwurf gesendet wird, damit du sofort siehst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von jemandem an anderer Stelle basiert, etwa einem Vorschlag eines Teammitglieds in Slack, steht es in einer Zeile, zum Beispiel „Basiert auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile verschwindet, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, die ältesten Nachrichten zuerst: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten zur Aufgabe sind mit „Diese Aufgabe“ markiert und werden in der Vorschau, im Chat und im E-Mail-Thread geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Der Rest eines E-Mail-Threads ist oberhalb und unterhalb eingeklappt. Mit **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung. Die Aufgabe bleibt im Blick.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung Dateien mit der Büroklammer hinzu, füge einen Screenshot in die Antwort ein oder zieh Dateien auf die Unterhaltung. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung im Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden zitierte ältere Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als roher Text wie `<mailto:…>`.

Lies und scrolle durch eine E-Mail, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auch über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung auf dieselbe Weise geöffnet und als „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, wenn du sie installiert hast.

Unter **Details** einer E-Mail siehst du nur Informationen, die nicht im Header stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird der Bereich nicht angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Außerdem siehst du deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe, die auf etwas wartet, ist deine letzte Nachricht an die andere Person mit der Nachricht verknüpft, auf die du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen oder was es geht. Außerdem findet sie die E-Mail, an die sie anknüpft, auch wenn sie schon älter ist.

Wenn du den Vorgang schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner Sprache. Über das Kalendersymbol findest du Vorschläge und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig zurück. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, die The Machine vorliegt. Suche nach Text oder Absender. In jedem Ergebnis siehst du die Quelle, den Absender und den Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein genügen: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
