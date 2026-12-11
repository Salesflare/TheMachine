---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a2eab6dd955c0f8f
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Anliegen, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben findest du den letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Vorgang, der erledigt wurde, während du weg warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Du bekommst auch auf deinem Handy Bescheid.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, kommt zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit und wird mit **Ausführen** oder **Senden** umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Angabe oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du nur lesen musst und nichts zu tun ist. Mit **Erledigt** wird sie ausgeblendet.
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die schon abgeschlossen zu sein scheinen, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden steht in einer kurzen Mitteilung, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur die Arbeit verspricht, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, anschließend Nachfassaktionen eines Boards und danach der Rest. Innerhalb der Gruppen stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach der Rest, neueste zuerst. Die Seitenleiste behält dieselbe Reihenfolge bei.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, zum Beispiel „PR #3451 zusammengeführt“, die Aufgabe aber noch nicht geschlossen wurde. Mit **Wieder öffnen** kommt sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn sie sich auf eine Nachricht bezieht, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie schon selbst erledigt hast, etwa mit einer Antwort in Gmail oder Slack. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse stammt, die nur einer Person ähnelt, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht es deutlich in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person mit der Adresse, die du bereits kennst, und nie bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, wenn diese noch heute ist, oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt an, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil erledigst, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis geschlossen und **Rückgängig** wird angezeigt. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingegangen ist, kommt sie mit **Schreib eine kurze Erinnerung** im Chat zurück. Schreib im Chat, wenn sich ändern soll, was als erledigt gilt.

Bevor die Aufgabe geschlossen wird, gleicht deine Machine das Ergebnis mit den Absprachen im Thread ab, etwa mit dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa als Antwort auf eine Nachricht von dir, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, der dich aufführt, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur, wie jede andere besuchende Person, und sendet nichts.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. In ihrem Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ sowie die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben oben. Als neu gilt eine Nachricht zur Aufgabe oder etwas, das du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einem geplanten Versand bleiben unter „Für dich“. Mit **Alle verwerfen** werden alle Aufgaben unter „Älter“ nach einer Bestätigung als nicht nötig markiert. Mit **Nicht nötig** kannst du sie einzeln verwerfen. Mit **Rückgängig** lässt sich das rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu „Für dich“.

Bei einer Aufgabe, die eine Woche lang niemand angerührt hat, fragt deine Machine einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt die Aufgabe bestehen. Danach wird diese Frage nie wieder gestellt. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Einmal pro Woche kann für ein ruhiges Projekt, bei dem nichts offen ist, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden. Höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine Pause und die Liste bleibt leer. Während sie prüft, wird sie aktiv und zeigt das an. Wenn eine Prüfung fehlgeschlagen ist oder sich verzögert, steht das in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Kategorie anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter „Alle“ angezeigt.

Mit der Zeile oben in der Liste kannst du direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Titel deiner letzten morgendlichen oder abendlichen Zusammenfassung und die darin gezählten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf all deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für die ausgewählte Kategorie.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie lesen und senden darf, wird mitverschoben. Mit **Rückgängig** in der Mitteilung verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um fortzufahren, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, zählt als Privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein persönliches Konto erreicht, etwa eine Kundin auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einem Arbeitsthema, gehört von Anfang an zur Arbeit.

Eine Aufgabe, die du selbst verschoben oder erstellt hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo die Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo sich die Unterhaltung befindet, auch nach dem Verschieben, außer du wählst eine andere Möglichkeit.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail gesendet wurde. Sie wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, führt dich **Durchgehen** in der Kopfzeile von „Für dich“ eine nach der anderen durch, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ wird die Aufgabe als erledigt markiert und du kommst zur nächsten. Mit „Rückgängig“ lässt sich das rückgängig machen. Auf einem Computer sendet die Eingabetaste, was gerade auf dem Bildschirm steht, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Ablauf. In der Kopfzeile steht, wie lange die Aufgaben in deinem Tempo dauern, zum Beispiel „etwa 2 Min.“.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Mit Ctrl+Enter (⌘Enter auf dem Mac) sendest du deine Eingabe. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deine Eingabe. Mit der Eingabetaste gehst du weiter, während der Entwurf überarbeitet wird. Sobald der neue Entwurf fertig ist, kommt er am Ende des Ablaufs mit der Kennzeichnung **Neuer Entwurf** zurück.

Auch eine Aufgabe, die dir eine Frage stellt, ist Teil des Ablaufs: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle Tag und Nacht alle paar Minuten. Neue Nachrichten auf WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft neue Inhalte, sobald 40 Nachrichten eingegangen sind oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 Uhr gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang weg warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie zusammen mit **Details** zu sehen. **Details** öffnet die Prüfungen unter „Verbindungen“. Wenn Aufgaben offen sind, findest du die Zeile oben auf dem Computer. Eine kurze Zeile wird dort nur während einer Prüfung angezeigt oder wenn eine Prüfung fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was in allen gelesenen Quellen gefunden wurde, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste standen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt warten soll, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen, 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen: Absender, Betreff oder erste Wörter sowie die neue Aufgabe oder der Grund, warum nichts zu tun war, etwa „Nur in CC, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht schon fest“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), zeigt an, wie viele neue Nachrichten dieser Chat hat. Eine Android-Benachrichtigung zu einer bereits aufgelisteten Nachricht wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis auf eine Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnung, Testphase oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** gibst du an, was geändert werden soll: wie etwas ausgeführt werden soll oder, sobald ein Entwurf bereitsteht, was daran geändert werden soll. Wenn du die Eingabe nicht abschickst, bleibt sie erhalten, bis du zurückkommst. Mit **Abbrechen** wird sie verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer fertigen Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt zu sehen. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort mit **Rückgängig** in der Mitteilung aus der Liste entfernt. Wische die Mitteilung weg oder ziehe sie mit der Maus aus dem Fenster, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder in einem Meeting? Bis zu einem Tag nach **Als erledigt markieren** verknüpft deine Machine deine Aktivität an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten des Arbeits- oder Privatbereichs. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Datenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat** der Aufgabe. In der Antwort wird nur genannt, was geändert wurde, etwa dass die Aufgabe zurückgestellt wurde und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel: „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** wird eine geschlossene Aufgabe wieder geöffnet. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, aber nicht, wenn du selbst antwortest. Die Aufgabe zeigt dann an, wann sie zurückgekommen ist, und wird wie eine neue sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsdetails aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Bevor eine Nachricht oder Übergabe für eine andere Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem dein Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Drücke noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine Aufgabe, die weiterhin relevant ist, passt sich dem neuen Plan an. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Erklärung. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** drückst. Der Tipp wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × drückst.

Am ersten Tag begrüßt dich oben in „Aufgaben“ eine Nachricht. Sie nennt die Person, die am längsten auf deine Antwort wartet. Der Entwurf für diese Antwort wird zuerst erstellt, damit er bereit ist, wenn du ankommst.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, gegebenenfalls die Organisation, das Projekt, Arbeit oder Privat sowie der Eingangszeitpunkt. Eine Organisation wird nur angezeigt, wenn sie tatsächlich relevant ist, nicht allein deshalb, weil jemand dort arbeitet. Tippe auf einen Namen, um die zugehörige Seite im Graph zu öffnen.

Wenn es im Graph ein Foto oder Logo gibt, wird es neben dem Namen und der Organisation angezeigt. Andernfalls werden die Initialen angezeigt. Ist ein Logo in dieser Größe nicht lesbar, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortzeichen, werden ebenfalls Initialen angezeigt.

Manchmal wird in einer unauffälligen Zeile angegeben, was unbekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts“. Sie erscheint, wenn der letzte Kontakt lange zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer dezenten Zeile, aus welcher Nachricht er stammt, samt Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten und hat ein Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Beim Entwurf ist das Logo des Ziels zu sehen, damit du sofort erkennst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von jemand anderem an anderer Stelle beruht, etwa auf einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, die ältesten Nachrichten zuerst: die Nachrichten vor der betreffenden Aufgabe und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten zur Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ gekennzeichnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail ist der Rest des Threads ober- und unterhalb der Nachricht eingeklappt. **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt die Unterhaltung und zeigt die Aufgabe wieder an.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du die Büroklammer verwenden, einen Screenshot in die Antwort einfügen oder Dateien in die Unterhaltung ziehen. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kommst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Drücke darauf, um sie anzuzeigen. Links und Adressen werden als Links dargestellt, nie als roher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während die Bilder noch geladen werden.

Eine Nachricht wird auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung geöffnet und mit „Diese Nachricht“ (oder „Neue Nachrichten“) gekennzeichnet.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, an das sie gesendet wurde. Unter Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht bereits in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, wird **Details** nicht angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Dort findest du auch deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die zugehörige Nachricht findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ führt ein Link zu deiner letzten Nachricht an die Person, auf die du wartest, zum Beispiel „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N`) kannst du alles als Aufgabe hinzufügen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der Person und des Themas dem passenden Bereich zugeordnet. Außerdem wird die E-Mail gefunden, auf die sie sich bezieht, auch wenn sie schon älter ist.

Wenn du die Aufgabe schließt, bevor du sie hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten, aber keine Dateien. Mit **Verwerfen** in der Mitteilung werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Das Kalendersymbol bietet schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis siehst du, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Bis zu fünf Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Es reichen auch Dateien allein: The Machine erstellt die Aufgabe anhand einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
