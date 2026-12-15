---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Hier erfährst du, was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c0eb7f4797d44259
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Angelegenheit, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Pitch, um den niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du einen letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Vorgang, der erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, worauf du warten lässt, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** setzt du ihn um), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass sie nur zum Lesen ist und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Jede abgeschlossene Aufgabe, die neueste zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, zum Beispiel, warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Sie verwendet Quellen aus dem Bereich der Aufgabe und lässt private Quellen außen vor.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige Aufgaben oder solche, die bis morgen fällig sind, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und auch, wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige Aufgaben und solche, die bis morgen fällig sind, zuerst, der Rest nach Aktualität. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du ein Versprechen gegeben hast, ob diese Woche eine Frist ansteht, wie eng du mit den Personen verbunden bist und ob es durch Warten schlimmer oder weniger relevant wird. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor den anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, sobald deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der steht, dass eine Datei angehängt ist, obwohl keine angehängt wurde, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur einer Person ähnelt, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht das deutlich in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine überprüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nie bei der absendenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie erscheint eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder einblendet. Das gilt auch, nachdem du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, am Tag der Frist, wenn diese noch heute ist, oder am nächsten Morgen, wenn die Frist verstrichen ist. Außerdem steht dabei, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefert, zum Beispiel einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis automatisch geschlossen und **Rückgängig** wird angezeigt. Wenn bis zum Zeitpunkt für eine Erinnerung nichts eintrifft, erscheint sie wieder mit **Schreib eine kurze Erinnerung** im Chat. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, prüft deine Machine das Ergebnis anhand der Absprachen im zugehörigen Thread, zum Beispiel des Preises, Textes oder Links, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie geprüft hat. Gibt es Abweichungen, wurde dein Okay übersprungen oder ist dein eigener Teil eines Austauschs noch offen, erscheint die Aufgabe wieder und erklärt warum.

Wenn die Antwort schon zu einer anderen Aufgabe gehört, etwa einer Antwort an die andere Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** darauf verwiesen. So wird aus einer Antwort eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite zum Zeitpunkt der Erinnerung. Wenn das Ergebnis dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen genauso geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nie etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder, mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wandert von Für dich zu **Älter**. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben oben. „Nichts Neues“ bedeutet: keine neue Nachricht zur Aufgabe und nichts, was du damit gemacht hast, etwa eine Chatnachricht, eine Änderung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, deren Nachricht gerade gesendet wird, bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben mit einem Versprechen und Aufgaben, die einem Ziel helfen, sofern sie nicht an Bedeutung verlieren. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter Älter als nicht nötig. Mit **Nicht nötig** geht das einzeln. Mit **Rückgängig** kannst du es rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, erscheint sie wieder unter Für dich.

Wenn eine Woche lang niemand eine Aufgabe angefasst hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Mit **Behalten** bleibt sie bestehen und es wird nie wieder nachgefragt. Kommt eine weitere Woche lang keine Antwort, wird sie unter Kommt später zurück eingeklappt und nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie änderst oder zurückstellst oder eine neue Nachricht eintrifft, erscheint sie wieder.

Einmal pro Woche kann für ein Projekt, bei dem es ruhig geworden ist und nichts offen ist, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden. Höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, ruht deine Machine und die Liste bleibt leer. Während sie prüft, wird sie aktiv und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht das in der Zeile, darunter erscheint **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste werden alle Aufgaben oder nur eine Art angezeigt. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Ein Hinweis zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Namen deiner letzten Zusammenfassung vom Morgen oder Abend und was darin gezählt wurde, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, wird sie auf all deinen Geräten angezeigt, bis die nächste Zusammenfassung kommt.

Ohne aktuelle Zusammenfassung wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Mit **Projekt** unter **Details** kannst du es ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Quellen, aus denen sie lesen und an die sie senden darf, werden mitverschoben. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, aus denen sie stammt, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird sie verschoben. Eine Aufgabe, die du selbst hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald dieser gefunden wurde. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie stammt. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, gilt als Privat. E-Mails für ein anderes Unternehmen von dir gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo die Aufgabe erscheint und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach einer Verschiebung, es sei denn, du wählst eine andere Möglichkeit.

Eine solche private Aufgabe antwortet weiterhin über die Arbeitsadresse, an die ihre E-Mail gesendet wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, kannst du mit **Durchgehen** in der Kopfzeile von Für dich nacheinander durch sie gehen, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, dazu **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit Erledigt markierst du die Aufgabe als erledigt und gehst weiter. Mit Rückgängig kannst du das rückgängig machen. Am Computer sendet die Eingabetaste, was auf dem Bildschirm steht. Mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `→` überspringst du sie und mit Esc beendest du den Vorgang. Die Schaltfläche zeigt an, wie lange es in deinem Tempo dauert, zum Beispiel „2 Min.“. Es wird nichts gesendet, bevor du es freigibst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Feld geöffnet. Mit Strg+Eingabe (⌘Eingabe auf einem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** mit deinen Worten. Mit der Eingabetaste gehst du weiter, während der Text umgeschrieben wird. Sobald der neue Entwurf fertig ist, erscheint die Aufgabe am Ende des Durchgangs wieder, markiert mit **Neuer Entwurf**.

Wenn unter dem Feld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufordern.

Auch Aufgaben, die dir eine Frage stellen, sind dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie fertig sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege kommen bei der nächsten Prüfung dazu, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden trotzdem gelesen und gespeichert und um 06:30 Uhr gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, schreibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang inaktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um die Prüfung mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was daraus entstanden ist, mit **Jetzt prüfen**. An derselben Stelle steht auch, wann eine Prüfung stattfindet, fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde. Die Zeile berücksichtigt alle gelesenen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Sie bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt wartet, etwa auf die morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen zu sehen, jeweils mit dem Symbol der Quelle: wer geschrieben hat, der Betreff oder die ersten Wörter und die neue Aufgabe oder der Grund, warum nichts zu tun war, zum Beispiel „Nur in Cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht schon fest“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem zugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer bereits aufgelisteten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden berücksichtigt, um den Kontext und Versprechen zu verstehen, zählen aber nicht als neue E-Mails. Die eigenen E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnung, Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe steht das zuerst dabei, zusammen mit Name und Größe, zum Beispiel „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat steht die Person.

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung beim Zurückstellen ebenfalls zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, erscheint die Unterhaltung ebenfalls wieder.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie die Aufgabe erledigt werden soll oder, sobald ein Entwurf bereit ist, was darin geändert werden soll. Wenn du den Text nur teilweise eingibst, bleibt er erhalten, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Bei einem vorbereiteten Entwurf wird manchmal darunter **Anderer Ansatz** angeboten. Öffne die Option, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anforderst.

Mit **Als erledigt markieren** zeigst du, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche zusammen mit den anderen Schaltflächen in einer Zeile, wenn genug Platz ist. Auf dem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dir eine Frage stellt, direkt sichtbar. Andernfalls steht sie oben unter **…**. Die Aufgabe verschwindet sofort von der Liste. In der Nachricht erscheint **Rückgängig**. Wisch die Nachricht weg oder zieh sie mit der Maus aus der Ansicht, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine, was du anderswo gemacht hast, mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des zugehörigen Arbeits- oder Privatbereichs. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Datenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. Die Antwort nennt nur, was sich geändert hat, etwa eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird ausgeblendet. Optional kannst du den Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel: „Benenne sie um in …“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** erscheint eine geschlossene Aufgabe wieder. Sie erscheint auch von selbst wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie wiederkam, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird für jedes Land zu einer Aufgabe mit dem Betrag, dem Fälligkeitsdatum und den Zahlungsangaben auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den betreffenden Personen, auch Gruppenchats, und wartet darauf, dass Slack die Nachrichten gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und Ja gesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen**. Tippe noch einmal auf **Senden**, um den Entwurf unverändert abzuschicken.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ und der Grund. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben zeigt ein kurzer Tipp die wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem steht darin, dass erst dann etwas gesendet wird, wenn du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben in Aufgaben eine Nachricht. Sie nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf vorbereitet, damit sie bei deiner Ankunft bereit ist.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, bei Bedarf die Organisation, aber nicht nur deshalb, weil jemand dort arbeitet, außerdem das Projekt, Arbeit oder Privat und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, wenn es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht gut lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn die letzte Nachricht mit der Person lange her oder unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie erledigt wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread angezeigt, mit **Antworten** darunter. Beim Entwurf zeigt das Logo, wohin er gesendet wird. So erkennst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von anderer Stelle beruht, etwa auf dem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird ausgeblendet, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, die ältesten Nachrichten zuerst: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram und Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten zur Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Scrollen nach oben werden ältere Nachrichten hinzugefügt. Bei einer E-Mail wird der restliche Thread darüber und darunter eingeklappt. **Zurück zur Aufgabe** im Menü **⋮**, gekennzeichnet durch einen Zurück-Pfeil, schließt die Unterhaltung und zeigt wieder die Aufgabe.

Verwende in einer E-Mail- oder WhatsApp-Unterhaltung die Büroklammer, füge einen Screenshot in die Antwort ein oder zieh Dateien auf die Unterhaltung. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten hinter **•••** eingeklappt, wie in Gmail. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als roher Text `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, in dem sie eingegangen ist. Auf Android wird sie in der Gmail App geöffnet, wenn du sie installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht schon in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die eigene App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Auch deine letzte Notiz und das Ergebnis eines Coding-Agenten werden angezeigt. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die zugehörige Nachricht steht unter **Details**.

Eine Aufgabe mit dem Hinweis „Wartet auf“ verknüpft deine letzte Nachricht an die andere Person mit der Nachricht, auf die du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für beliebige Dinge erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** ausgewählt hast, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Außerdem findet sie die E-Mail, auf die sie sich bezieht, auch wenn sie schon älter ist.

Wenn du die Aufgabe schließt, bevor du sie hinzufügst, bleiben dein Text und deine Auswahl beim nächsten Mal erhalten, Dateien aber nicht. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Das Kalendersymbol bietet schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Unternehmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder sonstige Nachricht, die The Machine kennt. Suche nach Text oder Absender. Bei jedem Ergebnis steht, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Es sind bis zu 5 Dateien möglich, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und The Machine liest sie, während sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
