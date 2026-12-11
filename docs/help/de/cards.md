---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 16c4c591d1581b94
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Angelegenheit, egal über wie viele Nachrichten sie sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wurde ein letzter Schritt, den du bestätigt hast, ausgeführt, zum Beispiel ein Formular oder ein Problem, während du nicht da warst. Der Eintrag bleibt stehen, bis du auf **Verstanden** tippst, höchstens einen Tag lang. Du bekommst auch auf deinem Handy eine Benachrichtigung.
- **Für dich**: Alles, worauf du reagieren musst, zuerst mit dem, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist deine Entscheidung oder Antwort nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, zum Beispiel einen Preis, eine Tatsache oder eine Entscheidung, steht unter dem Titel, was gebraucht wird), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist. Mit **Erledigt** kannst du sie ausblenden.
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits abgeschlossen zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deinem Fleet, dann Nachfassnachrichten eines Boards und anschließend alle anderen. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist: Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. In der Seitenleiste bleibt die Reihenfolge gleich.

**Sieht erledigt aus** bedeutet, dass deine Machine ein Zeichen dafür gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, bringt **Wieder öffnen** sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch mit **Rückgängig** geschlossen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, die du selbst schon erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, in der steht, dass eine Datei angehängt ist, obwohl keine angehängt wurde, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht in der Aufgabe klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, niemals mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten mit der Person an der Adresse, die du bereits hast, und nie mit der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie erscheint eingeklappt unter **Wartet auf andere**, über „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist noch am selben Tag zur Frist oder, wenn diese schon vergangen ist, am nächsten Morgen. Außerdem steht darin, auf wen sie noch wartet.

Geht es bei einer Aufgabe um ein Ergebnis, das jemand anderes liefern soll, zum Beispiel einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen: Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts kommt, erscheint sie mit **Schreib eine kurze Erinnerung** im Chat. Um zu ändern, was als erledigt gilt, schreib es in den Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im Thread vereinbart wurde, zum Beispiel mit dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, die andere Person dein Okay übergangen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort der anderen Person bereits zu einer anderen Aufgabe gehört, zum Beispiel zu einer Antwort an sie, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** darauf verwiesen. So entsteht für eine Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, in dem du aufgeführt werden sollst, liest deine Machine die Seite, wenn es Zeit ist, nachzufragen. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur, wie alle anderen Besucher auch, und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch nicht abgelaufen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Aufgaben, zu denen es seit einer Woche nichts Neues gibt, werden von „Für dich“ nach **Älter** verschoben, damit nach einigen Tagen Abwesenheit die neuen Aufgaben zuerst erscheinen. „Nichts Neues“ bedeutet, dass es keine neue Nachricht dazu gab und du nichts daran gemacht hast, zum Beispiel eine Chatnachricht, eine Bearbeitung oder eine Zurückstellung. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Nachricht bleiben unter „Für dich“. Mit **Alle verwerfen** werden nach einer Bestätigung alle Aufgaben unter „Älter“ als nicht nötig markiert. Mit **Nicht nötig** kannst du das einzeln tun. In beiden Fällen kannst du die Aktion mit **Rückgängig** rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu „Für dich“.

Bei einer Aufgabe, die seit einer Woche niemand angefasst hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen und du kannst die Aktion mit **Rückgängig** rückgängig machen. Mit **Behalten** bleibt sie bestehen, und es wird nie wieder nachgefragt. Wenn eine weitere Woche lang keine Antwort kommt, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du die Aufgabe öffnest, eine Chatnachricht schickst, sie bearbeitest oder zurückstellst oder eine neue Nachricht kommt, wird sie wieder hervorgeholt.

Ein Projekt, bei dem es eine Weile ruhig war und keine Aufgaben offen sind, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, hält deine Machine die Liste leer. Während sie prüft, wacht sie auf und zeigt das an. Wenn eine Prüfung fehlgeschlagen ist oder sich verzögert, steht es in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur Aufgaben einer Kategorie anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung über deine Machine selbst, zum Beispiel über einen Teil, der immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin gezählten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen und sie mit **Kopieren** an beliebiger Stelle einzufügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf all deinen Geräten, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für die ausgewählte Kategorie.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es über **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in den jeweils anderen Bereich. Der Zugriff auf Nachrichten zum Lesen und Senden wird mitverschoben. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Die Aufgabe wird erst verschoben, wenn du darauf tippst. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie andere Nachrichten aus deinem jeweils anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, zum Beispiel wenn dir deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein persönliches Konto erreicht, zum Beispiel von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie hingetan hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe erscheint und mit wem sie geteilt wird, aber niemals, wohin sie antwortet: Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach dem Verschieben, sofern du keinen anderen Weg auswählst.

Eine solche private Aufgabe antwortet weiterhin über die Arbeitsadresse, an die die E-Mail geschickt wurde. Sie erscheint nie in einem Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ alle der Reihe nach durchgehen, wie sie in der Liste stehen. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ wird die Aufgabe als erledigt markiert und du gehst weiter. Du kannst die Aktion mit „Rückgängig“ rückgängig machen. Auf einem Computer sendet Enter den Inhalt auf dem Bildschirm, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Durchlauf. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, zum Beispiel „etwa 2 Min.“.

Mit **Änderungen anfragen** wird ein Eingabefeld anstelle der Schaltflächen geöffnet. Ctrl+Enter (⌘Enter auf einem Mac) sendet deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Anschließend zeigt die Aufgabe **Wird umgeschrieben…** und deine Nachricht. Mit Enter gehst du weiter, während sie umgeschrieben wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchlaufs mit der Markierung **Neuer Entwurf**.

Auch eine Aufgabe, bei der du etwas beantworten musst, ist im Durchlauf enthalten: Mit **Antworten** kannst du deine Antwort eingeben. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten über WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden trotzdem gelesen und gespeichert und um 06:30 Uhr gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen: „Für die Nacht pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht da warst. **Jetzt prüfen** startet immer sofort eine Prüfung.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, findest du sie auf einem Computer oben. Eine kurze Zeile wird dort nur angezeigt, während eine Prüfung läuft oder wenn sie fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde und aus welchen Quellen die Nachrichten stammen, zum Beispiel „13 Nachrichten um 16:11 Uhr geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung: Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt warten soll, zum Beispiel bis zur morgendlichen Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: Wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, zum Beispiel „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht schon“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem dazugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Mit einem Tipp darunter erscheinen die restlichen. Eine Zahl nach einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, zum Beispiel deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu deiner Abrechnung, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, wenn ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nicht fertig schreibst, ist er bei deiner Rückkehr noch da. Mit **Abbrechen** wird er verworfen.

Mit **Als erledigt markieren** bestätigst du, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche neben den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dich etwas fragt, direkt zu sehen. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste, und in der Nachricht erscheint **Rückgängig**. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Ansicht, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine andere Aktion mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten des Arbeits- oder Privatbereichs der Aufgabe. Die Verknüpfung wird nicht in der Aufgabe angezeigt. Sie gehört zu deinem [Datenexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn du die Aufgabe auf andere Weise erledigen möchtest, sag es im **Chat** der Aufgabe. In der Antwort steht nur, was sich geändert hat, zum Beispiel eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied zu, übergib sie an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in einem bestimmten Rhythmus zurück](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, nicht aber bei deiner eigenen Antwort. Anschließend wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Im Chat geht es dort weiter, wo du aufgehört hast, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und Zahlungsinformationen aus der Rechnung. Automatisch bezahlte Rechnungen, zum Beispiel per Lastschrift oder mit einer hinterlegten Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa durch eine Bestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant war, zum Beispiel eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine aktuellen Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe schon erledigt ist, zum Beispiel weil jemand gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ und der Grund. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp zu den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird erklärt, dass erst dann etwas gesendet wird, wenn du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die entsprechende Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Aufgabenliste oben und nennt die Person, die am längsten auf deine Antwort wartet. Der Entwurf für diese Antwort wird zuerst vorbereitet, damit er bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen die betreffende Person, die Organisation, wenn es um eine Organisation geht (und nicht nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt, zu dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die entsprechende Seite im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, sofern es im Graph vorhanden ist, andernfalls die Initialen. Wenn ein Logo in der kleinen Ansicht nicht lesbar wäre, zum Beispiel weil es weiß auf transparentem Hintergrund oder ein breites Wortzeichen ist, wird stattdessen die Initiale angezeigt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, zum Beispiel „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Das wird angezeigt, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Ein Titel nennt die anstehende Aufgabe und ändert sich nur, wenn sich die Aufgabe ändert. Bei einer erledigten Aufgabe bleibt der Titel erhalten. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des jeweiligen Dienstes. Tippe darauf, um das Gespräch im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, das Eingabefeld ist sichtbar. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Am Logo beim Entwurf erkennst du, wohin er geht, zum Beispiel ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf dem Beitrag einer anderen Person an anderer Stelle beruht, zum Beispiel einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat, zum Beispiel in Slack, WhatsApp, Telegram oder Intercom, wird als ein Gespräch angezeigt, älteste Nachricht zuerst: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App auf der rechten Seite.

Nachrichten zur Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Die restlichen Nachrichten eines E-Mail-Threads sind oberhalb und unterhalb der betreffenden Nachricht eingeklappt. Mit **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt du das Gespräch und kehrst zur Aufgabe zurück.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du mit der Büroklammer Dateien anhängen, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer E-Mail im Nur-Text-Format werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie anzuzeigen. Links und Adressen werden als Links dargestellt, nicht als roher Text wie `<mailto:…>`.

Lies eine E-Mail und scrolle durch sie, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auch über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung auf dieselbe Weise geöffnet. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, sofern diese installiert ist.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht schon in ihrer Kopfzeile stehen, zum Beispiel vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Dort findest du auch deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel wird der Chat geöffnet. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die andere Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (auf einem Computer unter **Suchen**, auf einem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles Mögliche hinzufügen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Außerdem findet deine Machine auch ältere E-Mails, auf die sich die Aufgabe bezieht.

Wenn du das Erstellen schließt, bevor du die Aufgabe hinzugefügt hast, bleiben dein Text und deine Auswahl beim nächsten Mal erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Nachricht werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner eigenen Sprache. Über das Kalendersymbol findest du schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in einem bestimmten Rhythmus zurück. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an: eine E-Mail, eine Nachricht aus Slack, Teams, WhatsApp, Telegram oder einem anderen Dienst, den The Machine unterstützt. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
