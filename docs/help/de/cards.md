---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein OK. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: a73eddb3a3be4e59
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Sache, auch wenn sie sich über mehrere Nachrichten erstreckt.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben wurde ein letzter Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Vorgang, ausgeführt, während du weg warst. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch auf deinem Handy wird dir das angezeigt.
- **Für dich**: Alles, was auf dich wartet, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** führst du es aus), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, zum Beispiel ohne einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Briefing für ein Meeting oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Zugeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (weiter unten).
- **Wartet auf andere**: Zugeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits abgeschlossen zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal steht bei einer vorbereiteten Aufgabe ein kurzer Hinweis zu einer Entscheidung deiner Machine, zum Beispiel, warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine dazugelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Deine Machine verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt private Quellen außen vor.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach ‚Erledigt‘ verschoben.“ oder „Gesendet. Bis Mo. auf ‚Später‘ verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, zum Beispiel „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter „Später“ und „Erledigt“.

Unter **Für dich** stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, ganz oben, danach Fragen aus deiner Fleet, dann Nachfassnachrichten eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur die Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge bei.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die ihren Zweck verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig es ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie gut du die betreffenden Personen kennst und ob sich die Situation durch Warten verschlechtert oder an Bedeutung verliert. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben ohne baldige Fälligkeit. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet die Aufgabe darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe geschlossen. Mit **Rückgängig** kannst du das rückgängig machen und die Benachrichtigung wird abgebrochen.

Eine Aufgabe, bei der nur eine Antwort nötig ist, wird automatisch geschlossen, sobald deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei erwähnt wird, obwohl keine angehängt ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur so aussieht, als gehöre sie jemandem, den du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht in der Aufgabe ein deutlicher Hinweis: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt zugeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder nach oben bringt.

Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, bei einer Frist später am selben Tag zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie nennt, auf wen sie noch wartet, und die Schaltfläche lautet **Erinnerung verfassen**. Damit erstellst du einen kurzen Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Wenn eine Aufgabe ein Ergebnis betrifft, das jemand anderes liefern soll, zum Beispiel einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie mit dem Ergebnis automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingegangen ist, erscheint sie mit **Erinnerung verfassen** wieder. Sag im Chat, wenn du ändern möchtest, was als erledigt gilt.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im dazugehörigen Thread vereinbart wurde, zum Beispiel mit dem Preis, Text oder Link, den du gesendet hast. Die Aufgabe wird nur geschlossen, wenn alles übereinstimmt, und deine Machine nennt, was sie geprüft hat. Wenn etwas abweicht, die andere Person deine Zustimmung übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, erscheint die Aufgabe mit einem entsprechenden Hinweis wieder.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, zum Beispiel zu einer Antwort an die andere Person, wird stattdessen die wartende Aufgabe geschlossen und verweist auf die andere Aufgabe. Mit **Rückgängig** kannst du das rückgängig machen. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur, wie jede andere Besucherin auch, und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat wieder.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst. Als „nichts Neues“ gelten weder neue Nachrichten zur Aufgabe noch etwas, das du daran gemacht hast, zum Beispiel eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Sendung bleiben unter „Für dich“. Dasselbe gilt für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlechtern, Aufgaben, zu denen du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, solange sie nicht ihren Zweck verlieren. Mit **Alle verwerfen** markierst du nach einer Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Mit **Nicht nötig** machst du das einzeln. Mit **Rückgängig** kannst du es rückgängig machen. Wenn es zu einer Aufgabe etwas Neues gibt, erscheint sie wieder unter „Für dich“.

Eine Aufgabe, die eine Woche lang niemand bearbeitet hat, fragt einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt die Aufgabe bestehen. Sie fragt dann nie wieder nach. Wenn du eine weitere Woche nicht antwortest, wird die Aufgabe unter „Kommt später zurück“ zugeklappt. Sie wird dann nicht mehr in der Zahl auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht sendest, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, erscheint sie wieder.

Einmal pro Woche kann ein Projekt, zu dem es keine Aktivität und keine offenen Aufgaben gibt, eine Aufgabe mit einem konkreten nächsten Schritt erhalten. Insgesamt sind höchstens drei solcher Aufgaben pro Woche möglich. Mehr dazu unter [Projekte](projects.md).

Wenn dich nichts braucht, ruht deine Machine und deine Liste ist leer. Während sie prüft, wird sie aktiv und zeigt dir das an. Wenn eine Prüfung fehlgeschlagen ist oder sich verzögert, steht das in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Kategorie anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Warnung zu deiner Machine selbst, zum Beispiel, dass ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Tippe unter **Nur privat** auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin erfassten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen, und mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, wird sie auf all deinen Geräten angezeigt, bis die nächste Zusammenfassung erscheint.

Wenn oben mehr als drei zusätzliche Elemente zusammenkommen, zum Beispiel die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie zu einer Zeile mit ihren Namen zusammengeklappt. Was dich am dringendsten braucht, steht zuerst. Tippe auf einen Namen, um das Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle Elemente anzuzeigen, auch wenn ihr Name nicht in die Zeile passt. Bei drei oder weniger Elementen werden sie einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie zusammengeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du das **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Quellen, aus denen deine Machine lesen und an die sie senden darf, werden mitverschoben. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt und nichts wird verschoben, bis du darauf tippst. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch dem passenden Bereich zugeordnet, sobald deine Machine herausfindet, wohin sie gehört. Bis dahin ist sie weder als „Arbeit“ noch als „Privat“ gekennzeichnet und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, gilt als privat. E-Mails für ein anderes Unternehmen von dir gehören zu den Aufgaben dieses Unternehmens. Bei einer Aufgabe aus deinem Privatleben, zum Beispiel wenn dir deine Familie an deine Arbeitsadresse schreibt, wird von Anfang an „Privat“ verwendet.

Arbeit, die dich über ein privates Konto erreicht, zum Beispiel eine Nachricht von einer Kundin über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, wird von Anfang an als „Arbeit“ eingestuft.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin die Antwort gesendet wird. Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach dem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die die E-Mail gesendet wurde, und wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ die Aufgaben nacheinander in der Listenreihenfolge bearbeiten. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

Mit „Erledigt“ und „Nicht nötig“ wird die Aufgabe geschlossen und die nächste angezeigt. Mit „Rückgängig“ kannst du das rückgängig machen. Auf einem Computer startest du mit `O`, Enter sendet, was auf dem Bildschirm steht, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` geht zu einer übersprungenen Aufgabe zurück, `Z` macht den letzten Schritt rückgängig und Esc beendet den Vorgang. Bei jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt an, wie lange die Aufgaben bei deinem Tempo dauern, zum Beispiel „2 Min.“ Es wird nichts gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird ein Eingabefeld anstelle der Schaltflächen geöffnet. Mit Ctrl+Enter (⌘Enter auf einem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit Enter gehst du weiter, während der Text umgeschrieben wird. Sobald der neue Entwurf fertig ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Bearbeitung vorgeschlagen wird, tippe darauf, um diese Änderung sofort anzufordern.

Auch eine Aufgabe, bei der deine Antwort gefragt ist, ist Teil des Durchgangs: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie fertig sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Deine Machine prüft neue Nachrichten, sobald 40 Nachrichten vorliegen oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, sind Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 gemeinsam geprüft. So sind deine Aufgaben bereit, bevor du morgens deine Zusammenfassung erhältst. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt, bis du eine Stunde lang inaktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um die Prüfungen und **Details** zu sehen. **Details** öffnet die Prüfungen unter „Verbindungen“. Wenn Aufgaben offen sind, tippe oben auf **Geprüft um 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was daraus entstanden ist, sowie **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was deine Machine in allen gelesenen Quellen gefunden hat, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt zurückgehalten wird, zum Beispiel bis zu deiner morgendlichen Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um die E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen. Angezeigt werden die Absenderin oder der Absender, der Betreff oder die ersten Wörter und die neue Aufgabe oder der Grund, warum keine nötig war, zum Beispiel „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Für einen Thread wird kein Grund angezeigt, wenn bei der Prüfung nur ein allgemeiner Grund angegeben wurde. Tippe auf einen Eintrag, um ihn mit dem Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, zum Beispiel (3), zeigt, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails, die deine Machine selbst an dich sendet, zum Beispiel deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testversion oder Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Bei **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe steht zuerst, dass es sich um eine Gruppe handelt, mit Name und Größe, zum Beispiel „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe als erledigt markierst. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nicht zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf fertig ist, was daran geändert werden soll. Wenn du den Text nicht fertig schreibst, bleibt er erhalten, bis du zurückkommst. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf ist weiterhin zu sehen, verblasst und offen, so wie du ihn verlassen hast. Unter **Deine Änderung wird umgesetzt …** steht, was du angefragt hast. **Senden** erscheint wieder, sobald der neue Entwurf fertig ist. Er ersetzt den alten Entwurf. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einem kurzen Hinweis erhalten.

Bei einem vorbereiteten Entwurf wird möglicherweise darunter **Anderer Ansatz** angeboten. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Bearbeitung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche neben den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dich etwas fragt, direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt und in der Meldung erscheint **Rückgängig**. Wische die Meldung weg oder ziehe sie mit der Maus heraus, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, auf den Konten für „Arbeit“ oder „Privat“. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn du die Aufgabe auf andere Weise erledigen möchtest, sag es im **Chat** der Aufgabe. In der Antwort steht nur, was geändert wurde, zum Beispiel das Zurückstellen und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel mit „Benenne sie in … um“. Der Titel bleibt erhalten.

Mit **Wieder öffnen** erscheint eine geschlossene Aufgabe wieder. Sie erscheint auch automatisch wieder, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie wieder geöffnet wurde, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, dem Fälligkeitsdatum und den Zahlungsinformationen auf der Rechnung. Automatisch bezahlte Rechnungen, zum Beispiel per Lastschrift oder mit einer hinterlegten Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, zum Beispiel eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird als „Nicht mehr nötig“ nach **Erledigt / verworfen** verschoben. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für eine andere Person als bereit angezeigt wird, prüft deine Machine deine aktuellen Chats mit den betreffenden Personen, auch Gruppenchats, und wartet darauf, dass Slack sie einliest. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, zum Beispiel weil jemand gefragt wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, wird an den neuen Plan angepasst. Wenn nichts mehr zu tun ist, wird sie als „Nicht nötig“ nach **Erledigt / verworfen** verschoben. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben erscheint ein kurzer Hinweis zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig** sowie der Hinweis, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Hinweis wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × tippst.

Am ersten Tag begrüßt dich deine Machine oben unter „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, gegebenenfalls die Organisation, das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Die Organisation wird nur angezeigt, wenn sie relevant ist, nicht einfach, weil jemand dort arbeitet. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei einem Namen und einer Organisation wird das Foto oder Logo angezeigt, sofern es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe schlecht lesbar wäre, zum Beispiel weiße Schrift auf transparentem Hintergrund oder ein breiter Schriftzug, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, zum Beispiel „Letzter Kontakt vor 12 Tagen per E-Mail, danach nichts.“ Sie erscheint, wenn die letzte Nachricht an die Person schon länger zurückliegt oder unbeantwortet ist, und nennt Kanäle, die nicht verbunden sind, zum Beispiel WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn dort ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile die Nachricht, aus der er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt als Chat beantworten, mit einem Eingabefeld. Bei einer E-Mail wird der Thread mit **Antworten** darunter geöffnet. Am Logo des Ziels erkennst du im Entwurf sofort, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf den Beiträgen einer anderen Person an anderer Stelle beruht, zum Beispiel auf einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basiert auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Wenn ein Update den Entwurf ersetzt, wird die Zeile entfernt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, mit den ältesten Nachrichten zuerst: den Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und den Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten der Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail wird der restliche Thread oberhalb und unterhalb der Nachricht zugeklappt. Mit **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du die Büroklammer verwenden, einen Screenshot in die Antwort einfügen oder Dateien in die Unterhaltung ziehen. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nicht als reiner `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und darin scrollen, während die Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, bei dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht bereits in der Kopfzeile zu sehen sind, zum Beispiel vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads geschrieben wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich (tippe darauf, um sie zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Der Titel öffnet den Chat. Eine erledigte Aufgabe wird kompakt angezeigt. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Eine Aufgabe mit „Wartet auf“ verknüpft deine letzte Nachricht an die andere Person mit der Nachricht, auf die du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N`) erstellst du eine Aufgabe für alles Mögliche. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Deine Machine findet auch die E-Mail, auf die sich die Aufgabe bezieht, selbst wenn sie schon älter ist.

Wenn du die Aufgabe schließt, bevor du sie hinzugefügt hast, bleiben dein Text und deine Auswahl für das nächste Mal erhalten, nicht aber Dateien. Mit **Verwerfen** in der Meldung werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst auch deine eigene Sprache verwenden. Über das Kalendersymbol findest du Vorschläge und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, die deine Machine hat. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien in das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Du kannst bis zu 5 Dateien hinzufügen, wie im Chat (mehr dazu unter [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe. Deine Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
