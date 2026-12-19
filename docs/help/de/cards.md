---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 15ccb907ff5085ec
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Sache gibt es eine Aufgabe, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, den du schon beantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wird ein letzter Schritt angezeigt, den du bestätigt hast und der erledigt wurde, während du weg warst, zum Beispiel ein Formular oder ein Vorgang. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Dein Handy wird ebenfalls benachrichtigt.
- **Für dich**: Alles, was auf dich wartet, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (du musst erst eine Entscheidung treffen oder antworten; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, bei denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die wahrscheinlich schon erledigt sind, sind mit **Sieht erledigt aus** gekennzeichnet.

Manchmal enthält eine vorbereitete Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, zum Beispiel warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine daraus gelernt hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Sie verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt Quellen aus, die privat bleiben.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Wenn deine Antwort noch überprüft werden muss, steht bei der Aufgabe „Gesendet. Wird geprüft, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, die nur verspricht, die Arbeit zu erledigen, zum Beispiel „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. In der Sendenachricht steht warum. Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du sie nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deinem Fleet, danach Nachfassaufgaben eines Boards und dann der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur die Markierung ändert sich. In den anderen offenen Gruppen stehen zuerst überfällige oder bis morgen fällige Aufgaben, der Rest ist nach Aktualität sortiert. Die Seitenleiste hat dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten Aufgaben. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig die Sache ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie eng du mit den Beteiligten verbunden bist und ob sich die Sache durch Warten verschlimmert oder an Bedeutung verliert. Du musst nichts einrichten und es fallen keine zusätzlichen KI-Kosten an.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben ohne nahen Fälligkeitstermin. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, kannst du sie mit **Wieder öffnen** zurück auf deine Liste setzen. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Du kannst sie mit **Rückgängig** wieder öffnen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, bei der du nur noch antworten musst, wird automatisch geschlossen, sobald deine Machine die gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die einen Anhang erwähnt, obwohl keiner vorhanden ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer bekannten Person aussieht, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ganz klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie angegeben hat. Deine Machine überprüft eine solche Nachricht bei der Person unter der Adresse, die du bereits gespeichert hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** mit dem nächsten Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der nächste Prüfzeitpunkt sie wieder hervorholt. Wenn du nur auf eine Antwort warten möchtest, bitte im Chat der Aufgabe um keine Erinnerung.

Eine Aufgabe, die bis zu einem bestimmten Datum warten muss, erscheint unter **Kommt später zurück** und zeigt an, wann sie wiederkommt. Wenn deine Machine eine Prüfung versprochen hat, führt sie sie dann aus und zeigt dir das Ergebnis. Siehe [Zurückstellen](snooze.md).

Dasselbe gilt, nachdem du eine Frage zurückgestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Fälligkeitstag, wenn dieser noch heute ist, oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt, auf wen sie noch wartet, und die Schaltfläche heißt **Erinnerung verfassen**. Damit kannst du einen kurzen Entwurf prüfen und senden. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, um selbst eine Erinnerung zu verfassen. Sobald sie gesendet wurde, kehrt die Aufgabe bis zur nächsten Prüfung zu **Wartet auf andere** zurück. Wenn du mit deiner Antwort an der Reihe warst, kann die Aufgabe zu **Erledigt** wechseln, sobald deine Antwort die Sache klärt. Eine Antwort, die nur verspricht, die Arbeit zu erledigen, lässt die Aufgabe offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts kommt, erscheint sie wieder mit **Erinnerung verfassen**. Um zu ändern, was als erledigt gilt, schreib es in den Chat.

Bevor deine Machine die Aufgabe schließt, vergleicht sie das Ergebnis mit den Vereinbarungen im zugehörigen Thread, zum Beispiel mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie überprüft hat. Wenn etwas abweicht, die andere Person deine Freigabe übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, erscheint die Aufgabe wieder und erklärt warum.

Wenn die Antwort bereits bei einer anderen Aufgabe vorliegt, etwa als Antwort auf eine Nachricht, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere Aufgabe. So entsteht aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel ein Artikel, in dem du erwähnt wirst, liest deine Machine die Seite, sobald es Zeit ist, nachzufragen. Wenn es dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe mit Warten begann, wird es vor dem Schließen auf dieselbe Weise überprüft. Deine Machine liest die Seite nur wie jeder andere Besucher und sendet nichts.

Wenn das Ergebnis noch nicht auf der Seite steht und die Frist noch nicht abgelaufen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder. Im Chat stehen dann „Überprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, bei der es seit einer Woche nichts Neues gibt, wird von Für dich nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit erst einmal die neuen Aufgaben im Vordergrund. Als neu gilt eine Nachricht zur Aufgabe oder etwas, das du daran getan hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur sie anzusehen zählt nicht.

Dringende, bald fällige und bereits gesendete Aufgaben bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, bei denen du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, solange sie nicht an Bedeutung verlieren. **Alle verwerfen** markiert nach einmaliger Bestätigung alle Aufgaben unter Älter als nicht nötig. Mit **Nicht nötig** kannst du sie einzeln verwerfen. Mit **Rückgängig** kannst du sie wiederherstellen. Gibt es bei einer Aufgabe etwas Neues, erscheint sie wieder unter Für dich.

Eine Aufgabe, die eine Woche lang niemand angefasst hat, fragt einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du sie wiederherstellen. **Behalten** lässt sie bestehen, und sie fragt nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird sie unter Kommt später zurück eingeklappt. Die Zahl auf dem App-Symbol und in der morgendlichen Zusammenfassung zählt sie dann nicht mehr mit. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht dazu kommt, erscheint sie wieder.

Ein Projekt, bei dem es still geworden ist und nichts mehr offen ist, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten. Das sind höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während sie prüft, wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen oder überfällig ist, steht das in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, zum Beispiel wenn ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und erscheint nur unter Alle.

Über die Zeile ganz oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste nennt deine letzte Zusammenfassung vom Morgen oder Abend und ihre Anzahl, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf all deinen Geräten sichtbar, bis die nächste Zusammenfassung erscheint.

Wenn dort mehr als drei zusätzliche Einträge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder Gerade erledigt, werden sie zu einer Zeile mit ihren Namen eingeklappt. Was dich am dringendsten braucht, steht zuerst. Tippe auf einen Namen, um den jeweiligen Eintrag zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu sehen, auch die, deren Name nicht in die Zeile passt. Drei oder weniger Einträge werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn keine aktuelle Zusammenfassung vorliegt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe, die zu einem Projekt gehört, steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du das **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** kannst du mit **Bereich** eine Aufgabe in den anderen Bereich verschieben. Der Zugriff auf Nachrichten, die sie lesen und senden darf, wird mitverschoben. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um fortgesetzt zu werden, und alle Nachrichten, auf denen sie basiert, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald deine Machine herausfindet, welcher das ist. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann die Nachrichten, auf denen sie basiert, immer lesen. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, gilt als Privat. E-Mails für ein anderes deiner Unternehmen werden den Aufgaben dieses Unternehmens zugeordnet. Bei Aufgaben, die dein Privatleben betreffen, zum Beispiel wenn deine Familie an deine Arbeitsadresse schreibt, wird von Anfang an Privat verwendet.

Arbeit, die dich über ein privates Konto erreicht, zum Beispiel ein Kunde über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitsangelegenheit, wird von Anfang an Arbeit zugeordnet.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat legt fest, wo die Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo sich die Unterhaltung befindet, auch nach einer Verschiebung, sofern du keinen anderen Weg auswählst.

Auch bei einer solchen privaten Aufgabe wird weiterhin von der Arbeitsadresse aus geantwortet, an die die E-Mail gesendet wurde. Sie erscheint nie in einem Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von Für dich sie nacheinander in der Listenreihenfolge durch. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du Zurückstellen und Nicht nötig unter **⋯**.

Mit Erledigt und Nicht nötig wird die Aufgabe geschlossen und die nächste geöffnet. Mit Rückgängig kannst du sie wiederherstellen. Auf einem Computer startet `O` den Vorgang. Mit der Eingabetaste wird der angezeigte Inhalt gesendet, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` kehrt zu einer übersprungenen Aufgabe zurück, `Z` macht den letzten Schritt rückgängig und Esc beendet den Vorgang. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt an, wie lange die Aufgaben in deinem Tempo dauern, zum Beispiel „2 Min.“. Nichts wird gesendet, bevor du es freigibst.

Mit **Änderungen anfragen** erscheint anstelle der Schaltflächen ein Eingabefeld. Mit Strg+Enter (⌘Enter auf dem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Bei der Aufgabe steht dann **Wird umgeschrieben…** und dein Text. Mit der Eingabetaste gehst du weiter, während der Entwurf überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Auch Aufgaben, bei denen eine Antwort von dir erwartet wird, sind dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle paar Minuten jede Quelle, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal kommen nach etwa 15 Sekunden an. Sobald 40 Nachrichten vorliegen oder die älteste Nachricht einer Person 15 Minuten gewartet hat, prüft sie die eingegangenen Nachrichten. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden trotzdem gelesen und gespeichert. Um 06:30 Uhr werden sie gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen bei den Prüfungen steht dann „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang inaktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

**Jetzt prüfen** liest sofort alle Quellen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Damit werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft um 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was daraus hervorging, sowie **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung startet, fehlgeschlagen oder überfällig ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare folgen ihrem eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde und aus welchen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem besseren Zeitpunkt zurückgehalten wird, etwa bis zur morgendlichen Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, zum Beispiel „Nur in Kopie, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird für den Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem dazugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails, die an dich gesendet wurden. Deine eigenen Antworten werden als Kontext und für Versprechen gelesen, gelten aber nicht als neue E-Mails. E-Mails von The Machine an dich, zum Beispiel deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. Nachrichten zu Abrechnung, Testzeitraum oder Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe steht zuerst, dass es sich um eine Gruppe handelt, mit Name und Größe, zum Beispiel „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Kanal steht der Kanal unter **Wo**. In einem privaten Chat steht dort die Person.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe als erledigt markierst. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nicht zurückgestellt.

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nur teilweise eingibst, ist er noch da, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem bisherigen Platz. Der aktuelle Entwurf bleibt abgeblendet sichtbar und unverändert. Das Eingabefeld wird geschlossen und deine Änderungsanfrage erscheint unter **Deine Änderung wird umgesetzt …**. **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** angeboten werden. Öffne die Option, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zwischen den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dich etwas fragt, direkt zu sehen. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste und in einer Nachricht erscheint **Rückgängig**. Wische die Nachricht weg oder ziehe sie mit der Maus zur Seite, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder durch ein Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktionen an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die Beteiligten oder ein Meeting mit ihnen, an dem du teilgenommen hast, und zwar in den Konten des Arbeits- oder Privatbereichs der Aufgabe. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung aufgehoben.

Wenn du die Aufgabe anders erledigen möchtest, sag es im **Chat** dazu. Die Antwort nennt nur, was sich geändert hat, zum Beispiel dass die Aufgabe zurückgestellt wurde und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Kümmere dich darum**: Übergib das gesamte Ergebnis, nicht nur diesen Schritt. Beschreibe, woran Erfolg zu erkennen ist und welche Grenzen gelten. Deine Machine plant und bereitet Aufgaben vor und fasst nach, bis das Ziel erreicht ist oder du den Vorgang stoppst. Jede Nachricht musst du weiterhin freigeben. Siehe [Ziele](dashboard.md).
- **Nicht nötig**: Die Aufgabe wird verworfen. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst das auch im Chat anfragen, zum Beispiel mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie erscheint auch automatisch wieder, wenn etwas Neues passiert, etwa wenn die andere Person eine Nachricht sendet, aber nicht, wenn du selbst antwortest. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, egal aus welchem Land, wird zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsangaben auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den Beteiligten, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, zum Beispiel weil jemand gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Versand zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Eine Antwort, die du über **Lesen** sendest, zählt zur selben Aufgabe. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Aufgaben, die weiterhin wichtig sind, folgen dem neuen Plan. Wenn nichts mehr zu tun ist, wird die Aufgabe unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben zeigt ein kurzer Tipp die wichtigsten Schritte: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

Am ersten Tag begrüßt dich oben unter Aufgaben eine Nachricht. Sie nennt, wer am längsten auf deine Antwort wartet. Der Entwurf für diese Antwort wird zuerst erstellt, damit er bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, welchen Status sie hat, wann sie fällig ist, ob und wie oft sie wiederholt wird, um wen es geht, welche Organisation beteiligt ist, wenn es um eine Organisation geht (nicht nur, weil jemand dort arbeitet), zu welchem Projekt sie gehört, ob sie privat ist, wenn du alle Aufgaben ansiehst, und wann sie eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Unter **Details** steht, dass du die Aufgabe selbst hinzugefügt hast, zu welchem Bereich sie gehört und wie ihr vollständiger Wiederholungsrhythmus aussieht. Wenn The Machine noch daran arbeitet, zum Beispiel mit „Wird vorbereitet…“ oder „3 Nachfassnachrichten werden geschrieben…“, pulsiert ein kleiner Punkt neben dem Text. Wenn dein Gerät weniger Bewegung eingestellt hat, bleibt der Punkt stehen.

Eine längere Zusammenfassung oder ein Entwurf zeigt die ersten Zeilen und endet mit „…“. Mit **Mehr anzeigen** öffnest du den Rest.

Wenn im Graph ein Foto oder Logo vorhanden ist, wird es neben dem Namen und der Organisation angezeigt. Andernfalls erscheinen die Initialen. Bei Logos, die in dieser Größe nicht lesbar wären, etwa weiße Logos auf transparentem Hintergrund oder breite Wortmarken, werden ebenfalls die Initialen angezeigt.

Manchmal wird in einer unauffälligen Zeile genannt, was nicht bekannt ist, zum Beispiel „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts“. Sie erscheint, wenn die letzte Nachricht der Person schon länger zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat kann direkt im Chat beantwortet werden, mit einem Eingabefeld. Bei einer E-Mail wird der Thread angezeigt, darunter **Antworten**. Das Logo über dem Entwurf zeigt, wohin er gesendet wird. So siehst du sofort, ob du auf Slack oder per E-Mail antwortest.

Wenn der Entwurf auf dem basiert, was jemand anderes an anderer Stelle gesagt hat, zum Beispiel auf dem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie verschwindet, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, in chronologischer Reihenfolge: zuerst die Nachrichten vor der Nachricht, auf die sich die Aufgabe bezieht, dann die Antworten darauf. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Nachrichten zur Aufgabe sind mit „Diese Aufgabe“ markiert und werden in der Ansicht, in einem Chat und in einem E-Mail-Thread geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei einer E-Mail wird der restliche Thread darüber und darunter eingeklappt. Mit **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung. Die Aufgabe bleibt sichtbar.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du die Büroklammer verwenden, einen Screenshot in die Antwort einfügen oder Dateien in die Unterhaltung ziehen. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn sich die Unterhaltung im Posteingang befindet, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie anzuzeigen. Links und Adressen werden als Links angezeigt, nie als einfacher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und darin scrollen, während die Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Nachrichten werden auch aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet. Sie sind mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, falls du diese installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht bereits im E-Mail-Header stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, wird auch nichts angezeigt.

Bei einer Antwort in einem Slack-Thread werden auch die Nachrichten vor dem Thread angezeigt. **In Slack öffnen** oder die App, aus der die Nachricht stammt, findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe (tippe auf einen Eintrag, um ihn zu ändern), der Wiederholungsrhythmus, wann die Aufgabe eingegangen ist, wer sie hinzugefügt hat, deine letzte Notiz und das Ergebnis eines Coding-Agenten. Wenn du auf den Titel tippst, wird der Chat geöffnet. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Werte, die in eigenen Codefeldern angezeigt werden, haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren wird nur der Wert in die Zwischenablage kopiert, einschließlich Zeilenumbrüchen.

Bei einer Aufgabe mit dem Status „Wartet auf“ wird deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (auf einem Computer unter **Suchen**, auf einem Handy unter **+** oder über `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Dabei wird nichts gesendet. Wenn du nicht **Arbeit** oder **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Außerdem findet sie die E-Mail, auf die sie sich bezieht, auch wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzugefügt hast, bleiben dein Text und deine Auswahl beim nächsten Öffnen erhalten. Dateien bleiben nicht erhalten. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib ein Datum oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr“, „3. Nov“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Schnelloptionen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Jedes Ergebnis zeigt die Quelle, den Absender und den Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du über die Kamera daneben ein Foto aufnehmen. Bis zu fünf Dateien sind möglich, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Es genügt, Dateien hinzuzufügen: The Machine erstellt anhand einer PDF- oder Textdatei die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
