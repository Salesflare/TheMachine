---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, um die du dich kümmern musst, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 535edd221e88a5a2
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn du gebraucht wirst. Eine Aufgabe pro Thema, unabhängig davon, über wie viele Nachrichten es sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben wird ein letzter Schritt angezeigt, den du bestätigt hast und der während deiner Abwesenheit ausgeführt wurde, etwa ein Formular oder ein Vorgang. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, worauf du noch reagieren musst, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit und **Ausführen** oder **Senden** setzt es um), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du beisteuern kannst, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Briefing für ein Meeting oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts weiter zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen als Nächstes jemand anderes dran ist (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Weitere Infos unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die schon erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal steht bei einer vorbereiteten Aufgabe ein kurzer Hinweis zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Sie verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt privat gehaltene Quellen aus.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Montag auf Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gingen, auch unter Später und Erledigt.

Unter **Für dich** stehen überfällige oder bis morgen fällige Aufgaben zuerst, dann Fragen aus deiner Fleet, anschließend Nachfassaktionen aus einem Board und dann der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest ist nach Neuigkeit sortiert. In der Seitenleiste bleibt die Reihenfolge gleich.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du ein Versprechen gegeben hast, ob es diese Woche eine Frist gibt, wie nah du den Beteiligten stehst und ob Warten die Lage verschlimmert oder die Relevanz verringert. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor den anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, bringt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet die Aufgabe auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der ersten geplanten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, die nur eine Antwort erfordert, wird automatisch geschlossen, sobald deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die behauptet, eine Datei angehängt zu haben, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur einer bekannten Person ähnelt, etwa sam@acme-corp.example statt sam@acmecorp.example, steht das ganz klar in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft eine solche Nachricht bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der jeweilige Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder hervorholt. Das Gleiche gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, bei einer noch heute fälligen Frist zum Fälligkeitszeitpunkt oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Außerdem steht dort, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil erledigst, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Danach wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zu dem Zeitpunkt, an dem du nachhaken solltest, nichts eintrifft, erscheint sie mit **Schreib eine kurze Erinnerung** im Chat. Sag im Chat Bescheid, wenn du ändern möchtest, was als erledigt gilt.

Bevor deine Machine die Aufgabe schließt, prüft sie das Ergebnis anhand der Vereinbarungen im zugehörigen Thread, etwa anhand des Preises, Texts oder Links, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, erscheint die Aufgabe wieder und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Aufgabe, in der du auf eine Antwort wartest, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wurde, etwa einem Artikel, in dem du erwähnt wirst, liest deine Machine diese Seite, sobald es Zeit ist, nachzufragen. Wenn es dort steht und noch nicht dort stand, als die Aufgabe zu warten begann, wird es vor dem Schließen auf die gleiche Weise überprüft. Deine Machine liest die Seite nur wie jede andere Besucherin auch und sendet nichts.

Wenn es noch nicht auf der Seite steht und die Frist noch nicht abgelaufen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die betreffende Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wird von Für dich nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben an erster Stelle. Als nichts Neues gelten weder neue Nachrichten zur Aufgabe noch deine Aktivitäten, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Wenn du die Aufgabe nur ansiehst, zählt das nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Sendung bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben mit einem Versprechen und Aufgaben, die einem Ziel dienen, sofern sie nicht an Bedeutung verlieren. Mit **Alle verwerfen** werden alle Aufgaben unter Älter nach einer Bestätigung als nicht nötig markiert. Mit **Nicht nötig** geht das einzeln. Mit **Rückgängig** kannst du es rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, erscheint sie wieder unter Für dich.

Wenn sich eine Woche lang niemand um eine Aufgabe gekümmert hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird die Aufgabe geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt die Aufgabe bestehen, und es wird nie wieder nachgefragt. Kommt eine weitere Woche lang keine Antwort, wird die Aufgabe unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, erscheint sie wieder.

Ein Projekt, bei dem es seit einer Woche ruhig ist und keine offenen Aufgaben gibt, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten, höchstens drei pro Woche. Weitere Infos unter [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit erfordert, macht deine Machine ein Nickerchen und lässt die Liste leer. Während sie prüft, wird sie wach und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht das in der Zeile. Darunter erscheint **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art davon anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, kehrst du mit **Alle anzeigen** zur Gesamtansicht zurück. Eine Meldung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile ganz oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

In der Zeile ganz oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin gezählten Aufgaben, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf all deinen Geräten, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe in einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder die Aufgabe aus dem Projekt entfernen. Weitere Infos unter [Aufgaben in einem Projekt](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Quellen, aus denen sie lesen und an die sie senden darf, ändern sich entsprechend. Mit **Rückgängig** im Hinweis kannst du sie zurückverschieben.

Wenn eine Aufgabe deinen anderen Bereich benötigt, um fortgesetzt zu werden, und alle Nachrichten, aus denen sie entstanden ist, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls erscheint **Nach Arbeit verschieben**. Die Aufgabe wird erst verschoben, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch verschoben, sobald deine Machine erkennt, wohin sie gehört. Bis dahin ist sie weder Arbeit noch Privat zugeordnet und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie andere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als Privat markiert hast, zählt als Privat. E-Mails an eines deiner anderen Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, gehört von Anfang an zu Privat.

Arbeit, die dich über ein privates Konto erreicht, etwa von einem Kunden auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zur Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat legt fest, wo eine Aufgabe erscheint und mit wem sie geteilt wird, aber nie, wohin die Antwort geht. Eine Antwort wird immer dort gesendet, wo das Gespräch stattfindet, auch nach dem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche Aufgabe unter Privat antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail gesendet wurde. Sie erscheint niemals in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, führt **Durchgehen** in der Kopfzeile von Für dich sie nacheinander durch, in der Reihenfolge der Liste. Jede Aufgabe wird vollständig mit ihrem Entwurf angezeigt und bietet **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit Erledigt wird die Aufgabe als erledigt markiert und du kommst zur nächsten. Mit Rückgängig kannst du das rückgängig machen. Am Computer sendet Enter, was gerade angezeigt wird. Mit `C` kannst du Änderungen anfragen, mit `D` die Aufgabe als erledigt markieren, mit `S` sie zurückstellen, mit `→` sie überspringen und mit Esc den Vorgang beenden. In der Kopfzeile steht, wie lange es bei deinem Tempo dauert, etwa „etwa 2 Min.“.

Mit **Änderungen anfragen** erscheint statt der Schaltflächen ein Eingabefeld. Mit Ctrl+Enter (⌘Enter auf dem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit Enter gehst du weiter, während der Text überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint die Aufgabe am Ende des Durchgangs wieder und ist mit **Neuer Entwurf** markiert.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie direkt anzufragen.

Eine Aufgabe, bei der eine Antwort von dir gefragt ist, wird ebenfalls in den Durchgang aufgenommen: Mit **Antworten** gibst du deine Antwort. Aufgaben, die noch vorbereitet werden, kommen hinzu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle paar Minuten jede Quelle, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft neue Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert. Um 06:30 werden sie gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen bei Prüfungen steht dann „Nachts pausiert, Fortsetzung um 06:30“. Wenn du nachts in der App klickst, schreibst, scrollst, im Chat etwas eingibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, steht die Zeile am Computer oben. Sie wird nur angezeigt, solange eine Prüfung läuft oder wenn sie fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was in allen gelesenen Quellen gefunden wurde, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 zurückgestellt“.

Tippe auf den Hinweis, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum keine Aufgabe nötig war, etwa „Nur in Cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht bereits“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn mit dem dazugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Der Hinweis bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen geprüft, gelten aber nicht als neue E-Mails. E-Mails, die The Machine selbst an dich sendet, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zur Abrechnung, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Weitere Infos unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Wenn eine Aufgabe mit einem Gespräch im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen der Aufgabe auch das Gespräch zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch das Gespräch als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder das Zurückstellen aufhebst, erscheint auch das Gespräch wieder.

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was darin geändert werden soll. Wenn du den Text nur teilweise eingibst, bleibt er erhalten, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** stehen. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche zusammen mit den anderen, wenn alle in eine Zeile passen. Auf dem Handy ist sie bei Aufgaben, die bereit sind und keinen Entwurf haben oder bei denen eine Frage an dich offen ist, direkt zu sehen. Sonst findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt. In der Meldung kannst du sie mit **Rückgängig** wiederherstellen. Wisch die Meldung weg oder zieh sie mit der Maus zur Seite, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die Beteiligten oder ein Meeting, an dem du mit ihnen teilgenommen hast, über die Konten für Arbeit oder Privat. Die Aktivitäten werden nicht in der Aufgabe angezeigt. Sie sind Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** werden sie entfernt.

Wenn du die Aufgabe anders erledigen möchtest, sag es im **Chat**. In der Antwort wird nur genannt, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa mit „Benenne sie in … um“. Dein Titel bleibt bestehen.

Mit **Wieder öffnen** erscheint eine geschlossene Aufgabe wieder. Sie erscheint auch von selbst wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht, wenn du selbst antwortest. Dann steht dort, wann sie wieder erschienen ist, und sie wird wie eine neue Aufgabe sortiert. Im Chat geht es dort weiter, wo du aufgehört hast, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsdetails aus der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird als „Nicht mehr nötig“ nach **Erledigt / verworfen** verschoben. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemand anderen als bereit angezeigt wird, prüft deine Machine deine aktuellen Chats mit den Beteiligten, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und Ja gesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe wird an den neuen Plan angepasst. Wenn nichts mehr zu tun ist, wird sie als „Nicht nötig“ nach **Erledigt / verworfen** verschoben. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp erklärt, was du Wichtiges tun kannst: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Machine oben unter Aufgaben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen die Person, um die es geht, die Organisation, falls die Aufgabe eine betrifft, das Projekt, Arbeit oder Privat und der Zeitpunkt des Eingangs. Die Organisation wird nur angezeigt, wenn sie tatsächlich eine Rolle spielt. Tippe auf einen Namen, um die Personenseite im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, sofern im Graph eines vorhanden ist, sonst die Initialen. Ein Logo, das in kleiner Darstellung schwer zu erkennen wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initiale ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn die letzte Nachricht an die Person schon länger her ist oder unbeantwortet blieb. Außerdem werden nicht verbundene Kanäle genannt, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer hellen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um das Gespräch im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit einem Eingabefeld darunter. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Im Entwurf steht das Logo des Zielorts, damit du sofort siehst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als ein Gespräch angezeigt, vom ältesten zum neuesten Beitrag: erst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Nachrichten zur Aufgabe sind im geöffneten Eintrag, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail ist der übrige Thread darüber und darunter eingeklappt. **Zurück zur Aufgabe** im Menü **⋮**, mit einem Zurück-Pfeil markiert, schließt das Gespräch und zeigt wieder die Aufgabe.

Füge in einem E-Mail- oder WhatsApp-Gespräch Dateien über die Büroklammer hinzu, füge einen Screenshot in die Antwort ein oder zieh Dateien auf das Gespräch. Weitere Infos unter [Posteingang](inbox.md#open-and-reply).

Wenn das Gespräch im Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** es dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden zitierte ältere Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links dargestellt, nie als roher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) findest du weitere Infos zu langen Gesprächstiteln, Absendernamen und breiten Tabellen.

Eine Nachricht lässt sich auf dieselbe Weise über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung öffnen. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** oben rechts im Menü **⋮** wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, falls du sie installiert hast.

Unter **Details** einer E-Mail werden nur Informationen angezeigt, die nicht schon im Header stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor dem Start des Threads gesagt wurde. **In Slack öffnen** oder die Nachricht in ihrer eigenen App findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Dort findest du auch deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die ursprüngliche Nachricht steht unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die andere Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du für alles eine Aufgabe erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird sie je nach Person und Thema dem passenden Bereich zugeordnet. Außerdem wird die E-Mail gefunden, auf die du nachfasst, auch wenn sie älter ist.

Wenn du die Aufgabe vor dem Hinzufügen schließt, bleiben dein Text und deine Auswahl für das nächste Mal erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Meldung werden sie verworfen.

- **Fällig**: Gib ein Datum oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Das Kalendersymbol bietet Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Weitere Infos unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Füge die Nachricht hinzu, um die es geht, etwa eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, auf die The Machine Zugriff hat. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und The Machine liest sie, wenn sie daran arbeitet. Auch Dateien allein reichen aus: Aus einer PDF- oder Textdatei erstellt sie die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
