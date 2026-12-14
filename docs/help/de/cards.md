---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, bei der du gefragt bist, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 351a064abe034536
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas deine Aufmerksamkeit braucht. Eine Aufgabe pro Thema, egal über wie viele Nachrichten es sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben findest du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem, das während deiner Abwesenheit erledigt wurde. Er bleibt dort, bis du auf **Verstanden** tippst, höchstens einen Tag lang. Auch dein Handy bekommt davon etwas mit.
- **Für dich**: Alles, worauf du wartest, zuerst mit dem, was bis morgen fällig ist. Jede Aufgabe hat einen dieser Status: **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist deine Entscheidung oder Antwort nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht darunter, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du es nur lesen musst und nichts zu tun ist. Mit **Erledigt** wird es entfernt.
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (weiter unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe einen kurzen Hinweis zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Sie verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt private Quellen aus.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach ‚Erledigt‘ verschoben.“ oder „Gesendet. Bis Mo. nach ‚Später‘ verschoben.“ Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder danach, an wen sie gingen, auch unter „Später“ und „Erledigt“.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deinem Fleet, danach Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und auch, wenn sie erledigt ist: Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Aktualität. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten Aufgaben. Die Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig die Aufgabe ist, ob du ein Versprechen gegeben hast, ob diese Woche eine Frist ansteht, wie eng du mit den Personen verbunden bist und ob sich die Lage durch Warten verschlechtert oder die Aufgabe an Relevanz verliert. Du musst nichts einstellen, und es entstehen keine zusätzlichen KI-Kosten.

Sind [Ziele](dashboard.md) aktiviert, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie wieder auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch abgeschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein einzelnes Emoji oder eine Antwort, die auf eine angehängte Datei verweist, obwohl keine angehängt ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht in der Aufgabe unmissverständlich: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits gespeichert hast, und nie bei der Person, die geschrieben hat.

Eine Aufgabe, bei der du noch auf jemand anderen wartest, etwa auf eine Prüfung oder Antwort, zeigt unter **Wartet auf:** den nächsten Schritt an. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Das gilt auch, wenn du mit einer Rückfrage geantwortet hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, bei einer späteren Frist noch am selben Tag zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist schon verstrichen ist. Dabei steht auch, auf wen du noch wartest.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen: Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie zusammen mit dem Ergebnis automatisch geschlossen, und du kannst das mit **Rückgängig** rückgängig machen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eintrifft, erscheint sie mit **Schreib eine kurze Erinnerung** wieder in ihrem Chat. Um zu ändern, was als erledigt gilt, schreib es in den Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im Thread vereinbart wurde, etwa dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, dein Okay übersprungen wurde oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an die betreffende Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere Aufgabe. So führt eine Antwort nicht zu zwei Aufgaben.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wurde, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, sobald es Zeit ist, nachzufragen. Wenn es dort steht und zu Beginn der Wartezeit noch nicht dort stand, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jeder andere Besucher und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht erreicht ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück, mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gab, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit erst einmal neue Aufgaben oben. „Nichts Neues“ bedeutet: keine neue Nachricht zur Aufgabe und nichts, was du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Wenn du sie nur ansiehst, zählt das nicht.

Dringende und bald fällige Aufgaben sowie Aufgaben, bei denen etwas zum Senden ansteht, bleiben unter „Für dich“. Ebenso wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, für die du etwas versprochen hast, und Aufgaben, die ein Ziel unterstützen, es sei denn, sie verlieren an Bedeutung. Mit **Alle verwerfen** markierst du nach einer Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Mit **Nicht nötig** geht das einzeln. Du kannst es jeweils mit **Rückgängig** rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, kommt sie wieder zu „Für dich“.

Eine Aufgabe, die eine Woche lang niemand bearbeitet hat, fragt einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Mit **Behalten** bleibt sie bestehen und fragt nie wieder nach. Kommt eine Woche lang keine Antwort, wird sie unter „Kommt später zurück“ eingeklappt. Dann wird sie auch nicht mehr bei der Zahl am App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, kommt sie wieder zurück.

Einmal pro Woche kann es für ein Projekt, bei dem nichts mehr offen ist und das zur Ruhe gekommen ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn du nichts zu tun hast, macht deine Machine ein Nickerchen und lässt die Liste leer. Während sie etwas prüft, wacht sie auf und sagt dir Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verzögert, steht das in der Zeile. Darunter findest du **Jetzt prüfen**.

Die Ansichten **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste zeigen alle Aufgaben oder nur eine Kategorie. Auf Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa zu einem Teil, das ständig neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und erscheint nur unter „Alle“.

Über die Zeile oben in der Liste wechselst du auch direkt zur anderen Ansicht: Wenn **Nur privat** angezeigt wird, tippe auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, wird sie auf allen deinen Geräten angezeigt, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Nachrichten, die deine Machine dort lesen und von dort senden darf, ändern sich entsprechend. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, auf denen sie beruht, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Die Aufgabe wird erst verschoben, wenn du darauf tippst. Eine Aufgabe, die du selbst hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, auf denen sie beruht. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, gilt als privat. E-Mails für ein anderes Unternehmen, das dir gehört, werden zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa eine Nachricht von deiner Familie an deine Arbeitsadresse, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder einem Bereich zugeordnet hast, bleibt immer dort. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt wird und mit wem sie geteilt wird, aber nie, wohin sie antwortet: Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach einem Verschieben, es sei denn, du wählst eine andere Möglichkeit.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die die E-Mail gesendet wurde. Sie erscheint niemals in einem Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ alle nacheinander bearbeiten, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ markierst du eine Aufgabe als erledigt und gehst zur nächsten. Du kannst das mit „Rückgängig“ rückgängig machen. Am Computer sendet Enter, was auf dem Bildschirm steht. Mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `→` überspringst du sie und mit Esc beendest du den Ablauf. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, etwa „ca. 2 Min.“.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Ctrl+Enter (⌘Enter auf einem Mac) sendet deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit Enter gehst du weiter, während der Text neu geschrieben wird. Sobald der neue Entwurf fertig ist, erscheint die Aufgabe am Ende des Ablaufs wieder, markiert mit **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie direkt anzufragen.

Eine Aufgabe, bei der deine Antwort gefragt ist, gehört ebenfalls zum Ablauf: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten aus WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 Nachrichten vorliegen oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei „Prüfungen“: „Nachts pausiert, holt um 06:30 auf“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang inaktiv warst. **Jetzt prüfen** startet immer sofort eine Prüfung.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Damit öffnest du „Prüfungen“ unter „Verbindungen“. Wenn Aufgaben offen sind, findest du die Zeile oben auf dem Computer. Eine kurze Zeile wird dort nur angezeigt, während eine Prüfung läuft oder wenn eine fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht oberhalb deiner Aufgaben, was deine Machine in allen gelesenen Quellen gefunden hat, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung: Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting steht bereits für Donnerstag“. Ein Thread zeigt keinen Grund an, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn mit dem vorherigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat hat. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden für den Kontext und für Versprechen gelesen, zählen aber nicht als neue E-Mails. Eigene E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnung, Testversion oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Eine Aufgabe zeigt ihren nächsten Schritt an, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe stehen zuerst die Gruppe, ihr Name und ihre Größe, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen auch die Unterhaltung zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt die Unterhaltung ebenfalls zurück.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie die Aufgabe ausgeführt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nicht abschickst, ist er beim nächsten Öffnen noch da. Mit **Abbrechen** wird er verworfen.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** angeboten werden. Öffne die Option, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dich etwas fragt, direkt zu sehen. Sonst findest du sie oben unter **…**. Die Aufgabe wird sofort von der Liste entfernt, und in der Nachricht erscheint **Rückgängig**. Wisch die Nachricht weg oder zieh sie am Computer mit der Maus aus der Ansicht, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe an anderer Stelle erledigt, etwa mit einer Antwort in Gmail oder Slack oder in einem Meeting? Einen Tag nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten an anderen Stellen mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des jeweiligen Arbeits- oder Privatbereichs. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Knowledge-Exports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. Die Antwort nennt nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Oder bitte im Chat darum, etwa mit „Nenn sie um in …“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, nicht aber bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsdaten auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder mit hinterlegter Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant ist, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Wenn jemand nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du sie innerhalb eines Tages wieder öffnen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp verschwindet dauerhaft, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Aufgabenliste oben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf vorbereitet, damit sie bereit ist, wenn du dazukommst.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, bei Themen zu einer Organisation auch die Organisation (nicht allein deshalb, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, wenn es im Graph vorhanden ist, andernfalls die Initialen. Ein Logo, das in dieser Größe schwer lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initiale ersetzt.

Manchmal steht in einer unaufdringlichen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail; seither nichts.“ Der Hinweis erscheint, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist, und nennt Kanäle, die nicht verbunden sind, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, anstatt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Ein Titel sagt, was zu tun ist, und wird nur geändert, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie erledigt wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, neben dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit einem Eingabefeld zum Schreiben. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Neben dem Entwurf ist das Logo des Ziels zu sehen, damit du sofort erkennst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf der Eingabe einer anderen Person beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten zum neuesten Beitrag: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten zur Aufgabe sind in der geöffneten Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. In einer E-Mail ist der übrige Thread ober- und unterhalb der Nachricht eingeklappt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

In einer E-Mail oder WhatsApp-Unterhaltung kannst du die Büroklammer verwenden, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als roher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auf dieselbe Weise geöffnet, wenn du sie über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung aufrufst. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, in dem sie eingegangen ist. Unter Android wird sie in der Gmail-App geöffnet, falls du diese installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht im Kopf stehen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread ist auch zu sehen, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die betreffende Person mit der Antwort verknüpft, auf die du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** am Computer, über **+** auf dem Handy oder mit `N`) erstellst du eine Aufgabe für alles Mögliche. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe je nach Person und Thema dem passenden Bereich zugeordnet. Die zugehörige E-Mail wird ebenfalls gefunden, auch wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl beim nächsten Mal erhalten. Dateien bleiben nicht erhalten. Mit **Verwerfen** in der Nachricht werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das funktioniert auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Schnellzugriffe und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Nachricht aus Slack, Teams, WhatsApp, Telegram oder einem anderen Dienst, auf den The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
