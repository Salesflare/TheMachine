---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: aee5e2085e3da453
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Thema gibt es eine Aufgabe, egal über wie viele Nachrichten es sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, nach dem niemand gefragt hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben angezeigt werden

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wird angezeigt, wenn ein letzter Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Problem, während deiner Abwesenheit abgeschlossen wurde. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch auf deinem Handy bekommst du Bescheid.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit nicht weitergehen oder verwendet werden kann, ohne dass du etwas beisteuerst, zum Beispiel einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Aufgaben ohne Neuigkeiten seit einer Woche werden eingeklappt angezeigt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du anderen versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die offenbar schon abgeschlossen sind, sind mit **Sieht erledigt aus** gekennzeichnet.

Manchmal steht bei einer vorbereiteten Aufgabe ein kurzer Hinweis zu einer Entscheidung deiner Machine, zum Beispiel dazu, warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die vorherige Nachricht zu lesen oder zu sehen, was deine Machine herausgefunden hat. Bei normalen Schritten gibt es keinen Hinweis. Deine Machine nutzt Quellen aus dem jeweiligen Bereich der Aufgabe und lässt Quellen aus, die privat bleiben.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, zum Beispiel „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ **Öffnen** führt dich zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gingen, auch unter Später und Erledigt.

Unter **Für dich** stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, ganz oben, gefolgt von Fragen aus deinem Fleet, Nachfassnachrichten eines Boards und allen übrigen Aufgaben. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Kennzeichnung ändert sich. In den anderen offenen Gruppen stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, zuerst, danach die neuesten. In der Seitenleiste gilt dieselbe Reihenfolge.

Auf die bald fälligen Aufgaben folgen die wichtigsten. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine schätzt das anhand dessen ein, was sie bereits weiß: wie wichtig die Aufgabe ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie nah du den beteiligten Personen stehst und ob sich die Lage durchs Warten verschlechtert oder an Bedeutung verliert. Du musst nichts einstellen und es fallen keine zusätzlichen KI-Kosten an.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das entsprechende Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, kannst du sie mit **Wieder öffnen** zurück auf deine Liste holen. Deine Machine lernt daraus. Solche Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch abgeschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet die Aufgabe darauf, dass du sie als **Erledigt markieren** markierst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** abgeschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die behauptet, eine Datei angehängt zu haben, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse stammt, die nur wie die Adresse einer Person aussieht, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ganz klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft so eine Nachricht bei der Person, deren Adresse du bereits hast, und nicht bei der Person, die sie geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** mit dem nächsten Schritt. Sie wird unter **Wartet auf andere** eingeklappt angezeigt, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder nach oben holt.

Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor ihrer Frist zurück, bei einer Frist noch am selben Tag zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt, auf wen sie noch wartet, und der Button heißt **Erinnerung verfassen**. Damit erstellst du einen kurzen Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, wenn du selbst eine Erinnerung schreiben möchtest. Sobald sie gesendet wurde, erscheint die Aufgabe wieder unter **Wartet auf andere**, bis zur nächsten Prüfung. Wenn du mit deiner Antwort an der Reihe warst, kann die Aufgabe nach deiner Antwort zu **Erledigt** verschoben werden. Eine Antwort, die nur verspricht, die Arbeit zu erledigen, lässt sie offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, zum Beispiel einen unterschriebenen Vertrag, steht es unter **Details** bei **Fertig, wenn**. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Wenn bis zu dem Zeitpunkt, an dem du nachfassen solltest, nichts eingeht, erscheint die Aufgabe wieder mit **Erinnerung verfassen**. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit den Vereinbarungen im jeweiligen Thread, zum Beispiel mit dem Preis, dem Text oder dem Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, erscheint die Aufgabe wieder und erklärt, warum.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, zum Beispiel als Antwort auf eine Nachricht, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe auf die Antwort wartete, wird es vor dem Schließen genauso überprüft. Deine Machine liest die Seite nur, wie jeder andere Besucher auch, und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ sowie die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gab, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben oben. Als Neuigkeit zählt eine neue Nachricht zur Aufgabe oder etwas, das du damit gemacht hast, zum Beispiel eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Das bloße Öffnen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen gerade etwas gesendet wird, bleiben unter „Für dich“. Auch wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, bei denen du etwas versprochen hast, und Aufgaben, die ein Ziel unterstützen, bleiben dort, es sei denn, sie verlieren an Bedeutung. Mit **Alle verwerfen** kannst du nach einer Bestätigung alle Aufgaben unter „Älter“ als nicht nötig markieren. Mit **Nicht nötig** geht das einzeln. Du kannst es jeweils mit **Rückgängig** rückgängig machen. Sobald es bei einer Aufgabe etwas Neues gibt, erscheint sie wieder unter „Für dich“.

Bei einer Aufgabe, die seit einer Woche niemand angerührt hat, fragt deine Machine einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Mit **Behalten** bleibt sie bestehen und wird nie wieder nachgefragt. Wenn du eine weitere Woche lang nicht antwortest, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann weder auf dem App-Symbol noch in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht eingeht, erscheint sie wieder.

Einmal pro Woche kann es für ein Projekt, bei dem nichts mehr offen und schon länger nichts passiert ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Das passiert höchstens dreimal pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und lässt die Liste leer. Während sie etwas prüft, wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen oder überfällig ist, steht es in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine der beiden Arten anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung über deine Machine selbst, zum Beispiel über einen Teil, der ständig neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und erscheint nur unter „Alle“.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin enthaltenen Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an anderer Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, wird sie auf all deinen Geräten ausgeblendet, bis die nächste Zusammenfassung erscheint.

Wenn dort mehr als drei zusätzliche Elemente zusammenkommen, zum Beispiel die Zusammenfassung, die Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie in einer Zeile mit ihren Namen zusammengefasst. Das Wichtigste steht zuerst. Tippe auf einen Namen, um das jeweilige Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu öffnen, auch diejenigen, deren Name nicht angezeigt wird. Drei oder weniger Elemente werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es bei **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** kannst du mit **Bereich** eine Aufgabe in deinen anderen Bereich verschieben. Was deine Machine lesen und senden darf, wird ebenfalls verschoben. Mit **Rückgängig** im Hinweis kannst du sie zurückverschieben.

Wenn eine Aufgabe deinen anderen Bereich braucht, um fortzufahren, und alle Nachrichten, auf denen sie beruht, zu diesem Bereich gehören, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird nichts verschoben, bis du darauf tippst. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, auf denen sie beruht. Wenn sie andere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, gilt als privat. E-Mails für eines deiner anderen Unternehmen werden den Aufgaben dieses Unternehmens zugeordnet. Eine Aufgabe zu deinem Privatleben, zum Beispiel wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, zum Beispiel von einem Kunden auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt wird und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail gesendet wurde. Sie wird nie in einem Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ die Aufgaben nacheinander durchgehen, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

Mit „Erledigt“ und „Nicht nötig“ wird die Aufgabe geschlossen und die nächste angezeigt. Mit „Rückgängig“ kannst du das rückgängig machen. Auf einem Computer startet `O` den Ablauf. Mit der Eingabetaste wird das angezeigt, was gerade auf dem Bildschirm steht, gesendet. Mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `N` markierst du sie als nicht nötig, mit `→` überspringst du sie, mit `←` gehst du zu einer übersprungenen Aufgabe zurück, mit `Z` machst du die letzte Aktion rückgängig. Mit Esc wird der Ablauf beendet. Bei jedem Button steht die zugehörige Taste. Der Button zeigt an, wie lange die Aufgaben bei deinem Tempo dauern, zum Beispiel „2 Min.“. Es wird nichts gesendet, bevor du es freigibst.

Mit **Änderungen anfragen** wird anstelle der Buttons ein Textfeld geöffnet. Mit Strg+Eingabetaste (⌘Eingabetaste auf dem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Danach wird bei der Aufgabe **Wird umgeschrieben…** mit deinem Text angezeigt. Mit der Eingabetaste gehst du weiter, während der Text überarbeitet wird. Sobald der neue Entwurf fertig ist, erscheint er am Ende des Ablaufs mit der Kennzeichnung **Neuer Entwurf**.

Wenn unter dem Textfeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Eine Aufgabe mit einer Frage an dich wird ebenfalls in den Ablauf aufgenommen: Mit **Antworten** gibst du deine Antwort. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle tagsüber und nachts alle paar Minuten. Neue Nachrichten aus WhatsApp, Telegram und Signal gehen innerhalb von etwa 15 Sekunden ein. Sobald 40 Nachrichten vorliegen oder die älteste Nachricht einer Person 15 Minuten gewartet hat, prüft deine Machine die eingegangenen Nachrichten. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30 Uhr, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 Uhr gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen: „Nachts pausiert, Aufholen um 06:30 Uhr“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu öffnen. Damit kommst du zu „Prüfungen“ unter „Verbindungen“. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam. Außerdem gibt es **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen oder überfällig ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde. Die Zeile umfasst alle gelesenen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Sie bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben davon unberührt. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt zurückgehalten wird, zum Beispiel bis zur morgendlichen Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen, 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen. Angezeigt wird, wer geschrieben hat, der Betreff oder die ersten Wörter sowie die neue Aufgabe oder der Grund, warum keine nötig war, zum Beispiel „Nur in CC, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht schon“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen ungenauen Grund ergeben hat. Tippe auf ein Element, um es mit dem bisherigen Gesprächsverlauf zu lesen.

Die ersten 10 Elemente werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails, die an dich gesendet wurden. Deine eigenen Antworten werden als Kontext und für Versprechen gelesen, gelten aber nicht als neue E-Mails. E-Mails deiner Machine an dich, zum Beispiel deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Rechnungen, deiner Testphase oder einer Einladung werden wie gewohnt gelesen.

## Die Buttons

Bei einer Aufgabe steht der nächste Schritt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**. Daneben findest du **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht geht. Bei einer Gruppe steht zuerst, dass es sich um eine Gruppe handelt, mit Name und Mitgliederzahl, zum Beispiel „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Kanal steht der Kanal unter **Wo**. Bei einem privaten Chat steht dort die Person.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, sobald die letzte offene Aufgabe abgeschlossen ist. Wenn du die Aufgabe wieder öffnest, erscheint auch die Unterhaltung wieder. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die dazugehörige Unterhaltung nicht zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: die Vorgehensweise oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nicht abschickst, bleibt er erhalten, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf wird weiterhin blass dargestellt angezeigt, so wie du ihn verlassen hast. Das Textfeld wird geschlossen und deine Änderungswünsche stehen unter **Deine Änderung wird umgesetzt …**. **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** stehen. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Bearbeitung anfragst.

Mit **Als erledigt markieren** wird angegeben, dass die Aufgabe erledigt ist. Auf einem Computer steht diese Option bei den anderen Buttons, wenn sie in eine Zeile passen. Auf dem Handy wird sie bei einer vorbereiteten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage an dich direkt angezeigt. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt und in einer Nachricht mit **Rückgängig** angezeigt. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Liste, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du etwas an anderer Stelle erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine E-Mail oder Chatnachricht an die beteiligten Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des zugehörigen Arbeits- oder Privatbereichs. Diese Aktivitäten werden bei der Aufgabe nicht angezeigt. Sie gehören zu deinem [Wissensexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** werden sie entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, zum Beispiel die Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst das auch im Chat schreiben, zum Beispiel „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie erscheint auch von selbst wieder, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie wieder geöffnet wurde, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird an der Stelle fortgesetzt, an der er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsdaten aus der Rechnung. Rechnungen, die automatisch bezahlt werden, zum Beispiel per Lastschrift oder mit einer gespeicherten Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, zum Beispiel eine Zahlungsbestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, zum Beispiel eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine aktuellen Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie einliest. Wenn eine spätere Nachricht zeigt, dass etwas bereits erledigt ist, zum Beispiel weil jemand gefragt wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem dein Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wird, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe richtet sich nach dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit der Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Schritten: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du darin, dass nichts gesendet wird, bevor du auf **Senden** tippst. Der Tipp wird dauerhaft ausgeblendet, sobald du den zugehörigen Button verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Machine oben unter „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie bereit ist, wenn du die App öffnest.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen, um wen es geht, gegebenenfalls die Organisation, aber nicht allein deshalb, weil dort jemand arbeitet, das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt, zu dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die zugehörige Seite im Graph zu öffnen.

Wenn es im Graph ein Foto oder Logo gibt, werden der Name und die Organisation damit angezeigt. Andernfalls erscheinen die Initialen. Wenn ein Logo in dieser Größe nicht lesbar wäre, zum Beispiel weiße Schrift auf durchsichtigem Hintergrund oder ein breites Wortzeichen, wird stattdessen ebenfalls die Initiale angezeigt.

Manchmal gibt eine unauffällige Zeile an, was nicht bekannt ist, zum Beispiel „Letzter Kontakt vor 12 Tagen per E-Mail; seitdem nichts.“ Sie erscheint, wenn das letzte Wort mit der Person schon lange zurückliegt oder noch unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie erledigt wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten und hat ein Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Am Logo des Entwurfs erkennst du, wohin er geht, also zum Beispiel, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von anderer Stelle beruht, zum Beispiel auf einem Vorschlag einer Teamkollegin in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, mit den ältesten Nachrichten zuerst: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten der Aufgabe sind in Chats und E-Mail-Threads mit „Diese Aufgabe“ gekennzeichnet und geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Scrollen nach oben werden ältere Nachrichten hinzugefügt. In einer E-Mail werden die übrigen Nachrichten im Thread oberhalb und unterhalb eingeklappt angezeigt. **Zurück zur Aufgabe** im Menü **⋮**, gekennzeichnet mit einem Zurück-Pfeil, schließt die Unterhaltung und zeigt wieder die Aufgabe.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du mit der Büroklammer eine Datei anhängen, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang liegt, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Taste des Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie anzuzeigen. Links und Adressen werden als Links angezeigt, nie als reiner `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und darin scrollen, während die Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auf dieselbe Weise geöffnet, wenn du sie über die Suche, den Graph, Antworten in Ask oder die letzte Prüfung aufrufst. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) gekennzeichnet.

**In Gmail öffnen** im Menü **⋮** oben rechts öffnet die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Unter Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht schon in ihrer Kopfzeile auftauchen, zum Beispiel vollständige CC-Adressen, BCC oder eine abweichende Antwortadresse. Wenn es nichts hinzuzufügen gibt, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** findest du den Namen, das Projekt, den Bereich (tippe darauf, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ führt ein Link von deiner letzten Nachricht an die Person zu der Nachricht, auf die du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und ihres Inhalts dem passenden Bereich zugeordnet. Außerdem wird die E-Mail gefunden, an die sie anknüpft, auch wenn sie schon älter ist.

Wenn du das Fenster vor dem Hinzufügen schließt, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Über das Kalendersymbol findest du schnelle Optionen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht, zum Beispiel eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die deine Machine Zugriff hat. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der danebenstehenden Kamera ein Foto aufnehmen. Wie im Chat kannst du bis zu fünf Dateien hinzufügen (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Auch Dateien allein genügen: Deine Machine erstellt die Aufgabe anhand einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe anzusehen.
