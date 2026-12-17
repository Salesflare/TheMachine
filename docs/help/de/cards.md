---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, um die du dich kümmern musst, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: af1e90e7d0662fb7
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas deine Aufmerksamkeit braucht. Pro Sache eine Aufgabe, unabhängig davon, wie viele Nachrichten dazugehören.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben steht ein letzter Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Vorgang, der erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Du bekommst auch auf deinem Handy Bescheid.
- **Für dich**: Alles, worauf du warten musst. Was bis morgen fällig ist, kommt zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst brauchst du eine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du liefern kannst, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einer Besprechungszusammenfassung oder der täglichen Zusammenfassung der Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen jemand anderes am Zug ist (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, zum Beispiel warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine herausgefunden hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Die Aufgabe nutzt Quellen aus ihrem eigenen Bereich und lässt private Quellen aus.

Nach dem Senden steht in einer kurzen Notiz, wo die Aufgabe gelandet ist, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, zum Beispiel „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gesendet wurden, auch unter Später und Erledigt.

Unter **Für dich** kommen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, anschließend Nachfassaufgaben eines Boards und danach alle anderen. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. In der Seitenleiste bleibt die Reihenfolge gleich.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die bald nicht mehr relevant sind, stehen ganz unten. Deine Machine schätzt das anhand dessen ein, was sie bereits weiß: wie wichtig etwas ist, ob du etwas versprochen hast, ob es diese Woche eine Frist gibt, wie eng du mit den Personen verbunden bist und ob es durch Warten schlimmer oder weniger relevant wird. Du musst nichts einstellen, und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben ohne nahen Fälligkeitstermin. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, kannst du sie mit **Wieder öffnen** zurück auf deine Liste setzen. Deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, bei der nur noch eine Antwort fehlt, wird automatisch geschlossen, sobald deine Machine die gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die eine angehängte Datei erwähnt, obwohl keine angehängt ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ganz klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nicht bei der schreibenden Person.

Bei einer Aufgabe, bei der noch jemand anderes am Zug ist, zum Beispiel mit einer Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt.

Das gilt auch, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor ihrer Frist zurück, zum Zeitpunkt der Frist, wenn diese noch heute ist, oder am nächsten Morgen, wenn sie bereits verstrichen ist. Sie zeigt, auf wen sie noch wartet, und die Schaltfläche **Erinnerung verfassen** öffnet einen kurzen Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne die Unterhaltung über die Quellenzeile der Aufgabe, um selbst eine Erinnerung zu verfassen. Sobald sie gesendet wurde, wandert die Aufgabe zurück zu **Wartet auf andere**, bis zur nächsten Prüfung. Wenn du die Antwort schuldest, kann die Aufgabe zu **Erledigt** wechseln, sobald die Antwort alles klärt. Eine Antwort, die nur die Erledigung der Arbeit verspricht, lässt die Aufgabe offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, zum Beispiel einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eintrifft, kommt sie mit **Erinnerung verfassen** zurück. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit den Absprachen im zugehörigen Thread, zum Beispiel mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe mit einem entsprechenden Hinweis zurück.

Wenn die Antwort bereits auf einer anderen Aufgabe steht, etwa als Antwort auf eine Nachricht an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So gehört zu einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wurde, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite zum Zeitpunkt des Nachfassens. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin oder jeder andere Besucher und sendet nichts.

Wenn das Ergebnis auf der Seite noch nicht zu sehen ist und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ sowie die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wandert von „Für dich“ zu **Älter**. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst. Als neu gilt eine Nachricht auf der Aufgabe oder etwas, das du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Sendung bleiben unter „Für dich“. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, für die du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, es sei denn, sie verlieren an Bedeutung. Mit **Alle verwerfen** kannst du nach einer Bestätigung alle nicht mehr nötigen Aufgaben unter „Älter“ als **Nicht nötig** markieren. Mit **Rückgängig** kannst du das rückgängig machen. Bei etwas Neuem auf einer Aufgabe wandert sie zurück zu „Für dich“.

Wenn du eine Aufgabe eine Woche lang nicht berührt hast, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** behält sie bei. Danach fragt sie nie wieder. Kommt eine weitere Woche lang keine Antwort, wird sie unter „Kommt später zurück“ eingeklappt und nicht mehr in der Zahl auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Einmal pro Woche kann es für ein Projekt, bei dem nichts mehr offen ist und das zum Stillstand gekommen ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, wartet deine Machine mit einer leeren Liste. Während sie etwas prüft, wird sie aktiv und zeigt das an. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht es in der Zeile, darunter **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer wird dieselbe Auswahl verwendet. Wenn „Arbeit“ oder „Privat“ aktiviert ist, führt **Alle anzeigen** zurück zur vollständigen Liste. Eine Meldung zu deiner Machine selbst, etwa zu einem Teil, das ständig neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Wenn **Nur privat** aktiviert ist, tippe auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Titel deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin erfassten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf das **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn dort mehr als drei zusätzliche Elemente zusammenkommen, zum Beispiel die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie zu einer Zeile mit ihren Namen eingeklappt. Was am dringendsten deine Aufmerksamkeit braucht, steht zuerst. Tippe auf einen Namen, um das Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu sehen, auch die, deren Name nicht angezeigt wird. Bei drei oder weniger Elementen werden sie direkt angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die gefilterte Ansicht.

Bei einer Aufgabe in einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben in einem Projekt](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Berechtigungen, mit denen sie lesen und senden kann, ändern sich mit. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich benötigt, um weiterzugehen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du selbst hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch dorthin verschoben, wo sie hingehört, sobald deine Machine das herausgefunden hat. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, von denen sie stammt. Wenn sie weitere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein geschäftliches Postfach, das du als „Privat“ gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe über dein Privatleben, zum Beispiel eine Nachricht von deiner Familie an deine Geschäftsadresse, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa von einer Kundin oder einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) in Zusammenhang mit der Arbeit, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder angelegt hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach einem Wechsel, sofern du nichts anderes auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Geschäftsadresse, an die ihre E-Mail gesendet wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, kannst du sie über **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander in der Reihenfolge der Liste durchgehen. Jeder Entwurf wird vollständig angezeigt, zusammen mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

Mit „Erledigt“ und „Nicht nötig“ wird die Aufgabe geschlossen und du kommst zur nächsten. Mit „Rückgängig“ kannst du das rückgängig machen. Am Computer startet `O` den Durchgang, Enter sendet, was gerade angezeigt wird, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` kehrt zu einer übersprungenen Aufgabe zurück, `Z` macht die letzte Aktion rückgängig und Esc beendet den Durchgang. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt an, wie lange die Aufgaben in deinem Tempo dauern, zum Beispiel „2 Min.“. Nichts wird gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird ein Eingabefeld anstelle der Schaltflächen geöffnet. Strg+Enter (⌘Enter auf dem Mac) sendet deine Eingabe, mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deine Worte. Mit Enter gehst du weiter, während der Entwurf überarbeitet wird. Wenn der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufordern.

Eine Aufgabe, die dir eine Frage stellt, ist ebenfalls dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle paar Minuten jede Quelle, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts pausieren die Prüfungen von 00:00 bis 06:30. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 zusammen geprüft. So sind deine Aufgaben vor der morgendlichen Zusammenfassung bereit. Unter „Verbindungen“ steht bei den Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Damit werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft um 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung ausgeführt wird, fehlgeschlagen ist oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde. Dazu gehören alle gelesenen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung: Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt wartet, zum Beispiel auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgestellt“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der Quelle zu sehen: Wer geschrieben hat, der Betreff oder die ersten Worte sowie die neue Aufgabe oder der Grund, warum nichts nötig war. Zum Beispiel „Nur in CC, eine Teamkollegin antwortet“ oder „Besprechung für Donnerstag steht bereits“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem zugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Wenn du darunter tippst, erscheinen die übrigen. Eine Zahl hinter einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen geprüft, gelten aber nicht als neue E-Mails. E-Mails von The Machine an dich, zum Beispiel deine morgendliche Zusammenfassung oder ein Hinweis zu einer Korrektur, werden nie gelesen oder aufgelistet. Nachrichten zu Abrechnung, Testphase oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht geht. Bei einer Gruppe stehen zuerst der Gruppentyp, der Name und die Größe, zum Beispiel „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel wird der Channel unter **Wo** angezeigt. In einem privaten Chat steht die Person.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe als erledigt markierst. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nicht zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe nicht fertig schreibst, ist sie noch da, wenn du zurückkommst. Mit **Abbrechen** wird sie verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz, und ihr aktueller Entwurf bleibt sichtbar, ausgegraut und so geöffnet, wie du ihn verlassen hast. Das Eingabefeld wird geschlossen. Unter **Deine Änderung wird umgesetzt …** steht, was du angefragt hast. **Senden** erscheint wieder, sobald der neue Entwurf bereit ist und den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einem kurzen Grund erhalten.

Unter einem vorbereiteten Entwurf wird möglicherweise **Anderer Ansatz** angeboten. Öffne die Option, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwenden oder eine Änderung anfragen kannst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer erscheint die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei Aufgaben, die bereit sind, keinen Entwurf haben oder dir eine Frage stellen, direkt sichtbar. Ansonsten findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt, und in der Meldung erscheint **Rückgängig**. Wische die Meldung weg oder ziehe sie mit der Maus weg, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe an anderer Stelle erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder bei einer Besprechung? Einen Tag lang verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast, auf den Konten für den Arbeits- oder Privatbereich der Aufgabe. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn du die Aufgabe anders erledigen lassen möchtest, sag es im **Chat**. Die Antwort nennt nur, was geändert wurde, zum Beispiel das Zurückstellen und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied zu, übergib sie an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel: „Benenne sie in … um.“ Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Die Aufgabe zeigt dann, wann sie zurückgekommen ist, und wird wie eine neue sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, dem Fälligkeitsdatum und den Zahlungsdetails aus der Rechnung. Rechnungen, die automatisch bezahlt werden, zum Beispiel per Lastschrift oder gespeicherter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs durch den Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, zum Beispiel eine Bestätigung vor einer Besprechung, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder Übergabe für eine andere Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, zum Beispiel weil jemand gefragt wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe noch einmal auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin relevant ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp erklärt, wie **Änderungen anfragen** und **Nicht nötig** funktionieren und dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die entsprechende Schaltfläche verwendest oder auf × tippst.

Am ersten Tag begrüßt dich deine Aufgabenliste oben auf der Seite und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen die betreffende Person, die Organisation, wenn es um eine geht (nicht einfach nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt, zu dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei einem Namen und einer Organisation wird das Foto oder Logo angezeigt, falls es im Graph vorhanden ist. Ansonsten erscheinen die Initialen. Wenn ein Logo in dieser Größe unleserlich wäre, zum Beispiel weiß auf transparentem Hintergrund oder ein breites Wortzeichen, wird ebenfalls die Initiale angezeigt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, zum Beispiel „Letzter Kontakt vor 12 Tagen per E-Mail; seither nichts.“ Sie wird angezeigt, wenn der letzte Kontakt mit der Person schon länger zurückliegt oder unbeantwortet ist. Außerdem nennt sie nicht verbundene Kanäle, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn dort ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Ein Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Bei einem Chat kannst du direkt im Chat antworten, mit einem Eingabefeld zum Schreiben. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Beim Entwurf wird das Logo des Ziels angezeigt, damit du sofort siehst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf etwas basiert, das jemand an anderer Stelle gesagt hat, zum Beispiel auf dem Vorschlag eines Teammitglieds in Slack, steht dort beispielsweise „Basiert auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie verschwindet, sobald ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom usw.) wird als eine Unterhaltung angezeigt, von der ältesten Nachricht bis zur neuesten: mit den Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und den Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die zur Aufgabe gehörenden Nachrichten sind in einer Unterhaltung oder einem E-Mail-Thread mit „Diese Aufgabe“ markiert und geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen kannst du ältere Nachrichten laden. Bei einer E-Mail ist der übrige Thread oberhalb und unterhalb eingeklappt. Mit **Zurück zur Aufgabe** im Menü **⋮**, gekennzeichnet durch einen Zurück-Pfeil, schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung Dateien über die Büroklammer hinzu, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als solche angezeigt, nie als roher `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung auf dieselbe Weise geöffnet. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Unter Android wird sie in der Gmail-App geöffnet, sofern du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht bereits in der Kopfzeile zu sehen sind, zum Beispiel vollständige CC-Adressen, BCC oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread werden auch die Nachrichten vor dem Beginn des Threads angezeigt. **In Slack öffnen** oder die eigene App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich (tippe darauf, um etwas zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die ursprüngliche Nachricht findest du unter **Details**.

Werte in eigenen Codefeldern haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Mit „Kopieren“ wird nur der Wert in die Zwischenablage kopiert, einschließlich Zeilenumbrüchen.

Bei einer Aufgabe mit „Wartet auf“ wird deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, abhängig davon, um wen und was es geht. Die Aufgabe findet auch die E-Mail, auf die sie sich bezieht, selbst wenn sie älter ist.

Wenn du das Fenster vor dem Hinzufügen schließt, bleiben deine Eingabe und Auswahl beim nächsten Mal erhalten, Dateien allerdings nicht. Mit **Verwerfen** im Fenster werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Kurzauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Füge die Nachricht hinzu, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, die The Machine hat. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat kannst du bis zu 5 Dateien hinzufügen (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, während sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
