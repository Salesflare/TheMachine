---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was dich braucht, bereit für dein Okay. Das bedeuten die einzelnen Teile einer Aufgabe.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 64217a1b6e2ad938
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Sache, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem. Er wurde abgeschlossen, während du weg warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Dein Handy wird ebenfalls darüber benachrichtigt.
- **Für dich**: Alles, was auf dich wartet. Aufgaben, die bis morgen fällig sind, stehen zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Erledigt vor 5 Minuten“. Aufgaben, die anscheinend schon erledigt sind, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe einen kurzen Hinweis zu einer Entscheidung deiner Machine, zum Beispiel warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die vorherige Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Deine Machine verwendet Quellen aus dem Bereich der Aufgabe und lässt privat gehaltene Quellen aus.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn deine Antwort überprüft werden muss, steht bei der Aufgabe „Gesendet. Es wird geprüft, ob das erledigt ist…“, während deine Machine sie liest.

Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. Der Sendehinweis erklärt warum. **Öffnen** führt dich zur Aufgabe. Über die Suche findest du sie nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die bald an Bedeutung verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ein Versprechen von dir, eine Frist in dieser Woche, wie nah du den Personen stehst und ob Warten die Lage verschlimmert oder die Relevanz mindert. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass sie erledigt ist, wird die Aufgabe nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, bei der nur eine Antwort nötig ist, wird automatisch geschlossen, sobald deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei als Anhang angekündigt wird, obwohl keine angehängt ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ganz deutlich: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, niemals mit dem Namen, den sie angegeben hat. Deine Machine prüft eine solche Nachricht mit der Person unter der Adresse, die du bereits hast, niemals mit der Person, die sie geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der jeweilige Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der nächste Prüfzeitpunkt sie zurückbringt. Wenn du nur auf eine Antwort warten willst, bitte im Chat der Aufgabe um keine Erinnerung.

Eine Aufgabe, die auf ein bestimmtes Datum wartet, steht unter **Kommt später zurück** und zeigt an, wann sie wiederkommt. Wenn deine Machine eine Prüfung versprochen hat, führt sie sie dann durch und bringt das Ergebnis zurück. Siehe [Zurückstellen](snooze.md).

Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor ihrer Frist zurück, am Tag der Frist, wenn diese später am selben Tag liegt, oder am nächsten Morgen, wenn die Frist schon vorbei ist. Sie zeigt, auf wen sie noch wartet, und ihre Schaltfläche lautet **Erinnerung verfassen**: ein kurzer Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung steht unter **Details**.

Öffne die Unterhaltung über die Quellenzeile der Aufgabe, um selbst eine Erinnerung zu schreiben. Sobald sie gesendet wurde, kehrt die Aufgabe bis zur nächsten Prüfung zu **Wartet auf andere** zurück. Wenn du die Antwort schuldest, kann die Aufgabe nach deiner Antwort zu **Erledigt** wechseln. Eine Antwort, die nur verspricht, die Arbeit zu erledigen, lässt sie offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eintrifft, kommt sie mit **Erinnerung verfassen** zurück. Was als erledigt gilt, kannst du im Chat mitteilen.

Vor dem Schließen prüft deine Machine das Ergebnis anhand dessen, was im zugehörigen Thread vereinbart wurde, etwa des Preises, Textes oder Links, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, dein Okay übersprungen wurde oder dein eigener Teil eines Tauschs noch aussteht, kommt die Aufgabe mit einer Erklärung zurück.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, etwa bei einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So führt eine Antwort zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel in einem Artikel, der dich aufführt, liest deine Machine diese Seite, wenn es Zeit ist, nachzufragen. Wenn es dort erscheint und noch nicht auf der Seite stand, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise überprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet niemals etwas.

Wenn es nicht auf der Seite steht und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite in ihrem Chat zurück.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wechselt von Für dich zu **Älter**. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben zuerst. Nichts Neues bedeutet: keine neue Nachricht zur Aufgabe und nichts, was du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen etwas auf dem Weg ist, bleiben unter Für dich. Dasselbe gilt für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, die du versprochen hast, und Aufgaben, die einem Ziel helfen, es sei denn, sie verlieren an Bedeutung. Mit **Alle verwerfen** kannst du nach einer Bestätigung alle nicht mehr nötigen Aufgaben unter Älter als **Nicht nötig** markieren. Einzelne Aufgaben lassen sich ebenfalls so markieren. Mit **Rückgängig** kannst du das rückgängig machen. Sobald es bei einer Aufgabe etwas Neues gibt, kommt sie zurück zu Für dich.

Wenn eine Woche lang niemand eine Aufgabe berührt hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. **Behalten** behält die Aufgabe, und sie fragt nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du die Aufgabe öffnest, eine Chatnachricht schickst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Ein Projekt, bei dem eine Woche lang nichts los war und keine Aufgaben offen sind, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und lässt die Liste leer. Während sie etwas prüft, wird sie aktiv und sagt dir Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht das in ihrer Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Titel deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin enthaltenen Aufgaben, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf all deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn mehr als drei zusätzliche Einträge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder Gerade erledigt, werden sie in einer Zeile mit ihren Namen eingeklappt. Was dich am meisten braucht, steht zuerst. Tippe auf einen Namen, um den jeweiligen Eintrag zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu sehen, auch wenn nicht alle Namen in die Zeile passen. Drei oder weniger Einträge werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Filter.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** kannst du eine Aufgabe in deinen anderen Bereich verschieben. Der Bereich bestimmt, worauf die Aufgabe zugreifen und von wo aus sie senden darf. Mit **Rückgängig** im Hinweis kannst du sie zurückverschieben.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, zählt als privat. E-Mails für eine andere deiner Firmen gehören zu den Aufgaben dieser Firma. Eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa ein Kunde auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat legt fest, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, nicht, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach einer Verschiebung, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail gesendet wurde, und wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von Für dich sie nacheinander in der Listenreihenfolge durch. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du Zurückstellen und Nicht nötig unter **⋯**.

Mit Erledigt und Nicht nötig wird die Aufgabe geschlossen und du gehst zur nächsten. Mit Rückgängig kannst du das rückgängig machen. Auf einem Computer startet `O` den Ablauf. Enter sendet, was auf dem Bildschirm steht, `C` fragt nach Änderungen, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` führt zu einer übersprungenen Aufgabe zurück, `Z` macht den letzten Schritt rückgängig und Esc beendet den Ablauf. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt an, wie lange es bei deinem Tempo dauert, etwa „2 Min.“. Nichts wird gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Ctrl+Enter (⌘Enter auf einem Mac) sendet deinen Text, mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit Enter gehst du weiter, während der Text umgeschrieben wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Eine Aufgabe, die dir eine Frage stellt, ist ebenfalls dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue WhatsApp-, Telegram- und Signal-Nachrichten treffen innerhalb von etwa 15 Sekunden ein. Sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet, prüft deine Machine die eingegangenen Nachrichten. Newsletter, Benachrichtigungen und Belege kommen bei der nächsten Prüfung dazu, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 Uhr gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen bei den Prüfungen steht „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang inaktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgabe offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, sowie **Jetzt prüfen**.

An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen ist oder sich verspätet. Tippe erneut darauf, um die Details zu schließen, auch während eine Prüfung läuft. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde und aus welchen gelesenen Quellen, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgestellt“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn samt dem Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten in diesem Chat sind. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails, die an dich gesendet wurden. Deine eigenen Antworten werden für den Kontext und Versprechen gelesen, zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testzeitraum oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Eine Aufgabe zeigt ihren nächsten Schritt an, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe stehen zuerst ihr Name und ihre Größe, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. In einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe abschließt. Wenn du die Aufgabe wieder öffnest, wird die Unterhaltung ebenfalls wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird ihre Unterhaltung nicht zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe nur teilweise fertig lässt, ist sie bei deiner Rückkehr noch da. Mit **Abbrechen** wird sie verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz. Der aktuelle Entwurf bleibt sichtbar, abgeblendet und so geöffnet, wie du ihn verlassen hast. Das Eingabefeld wird geschlossen und deine Änderungswünsche stehen unter **Deine Änderung wird umgesetzt …** (**Bin dran…** bei einer Nachricht aus dem Chat der Aufgabe, die auch eine Frage sein kann). **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** stehen. Öffne die Option, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zusammen mit den anderen, wenn alles in eine Zeile passt. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dich etwas fragt, direkt sichtbar. Andernfalls steht sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Nachricht kannst du das mit **Rückgängig** rückgängig machen. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Ansicht, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du etwas an anderer Stelle erledigt, etwa eine Antwort in Gmail oder Slack oder ein Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine, was du anderswo getan hast, mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten des Arbeits- oder Privatbereichs der Aufgabe. Es wird nicht bei der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. Die Antwort nennt nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, etwa ein Fälligkeitsdatum, steht das ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Kümmere dich darum**: Übergib das ganze Ergebnis, nicht nur diesen Schritt. Beschreibe, woran der Erfolg zu erkennen ist, und nenne deine Grenzen. Deine Machine plant, bereitet Aufgaben vor und hakt nach, bis das Ziel erreicht ist oder du den Vorgang stoppst. Jede Nachricht wird weiterhin erst nach deiner Freigabe gesendet. Siehe [Ziele](dashboard.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** wird eine geschlossene Aufgabe zurückgebracht. Sie kommt auch von selbst zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsinformationen aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder hinterlegter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, zum Beispiel eine Bestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für eine andere Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, wird **Senden** angehalten: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Eine Antwort, die du über **Lesen** sendest, zählt zur selben Aufgabe. Drücke erneut auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wird, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp zu den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass erst etwas gesendet wird, wenn du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben in Aufgaben eine Nachricht und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. Die Zeile darunter zeigt ihren Status, das Fälligkeitsdatum, Wiederholungen, die beteiligten Personen, gegebenenfalls die Organisation (nicht nur deshalb, weil jemand dort arbeitet), das Projekt, Privat, wenn du alle Aufgaben ansiehst, und den Eingangszeitpunkt. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Unter **Details** steht, dass du die Aufgabe selbst hinzugefügt hast, sowie ihr Bereich und der vollständige Wiederholungsrhythmus. Während The Machine noch daran arbeitet, etwa bei „Wird vorbereitet…“ oder „3 Nachfassnachrichten werden geschrieben…“, pulsiert ein kleiner Punkt neben dem Text. Wenn dein Gerät weniger Animationen verwendet, bleibt er stehen.

Bei längeren Zusammenfassungen oder Entwürfen werden die ersten Zeilen angezeigt und der Text endet mit „…“. Mit **Mehr anzeigen** öffnest du den Rest.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, wenn es eines im Graph gibt. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unaufdringlichen Zeile, was unbekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Das wird angezeigt, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und wird nur geändert, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer dezenten Zeile die Nachricht, aus der er entstanden ist, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen. Ein Chat lässt sich dort direkt beantworten. Bei einer E-Mail wird der Thread mit **Antworten** darunter angezeigt. Das Logo neben dem Entwurf zeigt, wohin er gesendet wird. So erkennst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von anderer Stelle basiert, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile verschwindet, sobald eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, von der ältesten Nachricht an: zuerst Nachrichten vor der Nachricht, auf die sich die Aufgabe bezieht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten zur Aufgabe sind in der Unterhaltung und im E-Mail-Thread mit „Diese Aufgabe“ markiert und geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei E-Mails ist der Rest des Threads darüber und darunter eingeklappt. **Zurück zur Aufgabe** schließt die Unterhaltung und zeigt die Aufgabe. Die Option steht mit einem Zurück-Pfeil im Menü **⋮**.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung Dateien über die Büroklammer hinzu, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Über die Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind zitierte ältere Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, niemals als einfacher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) findest du weitere Informationen zu langen Unterhaltungstiteln, Absendernamen und breiten Tabellen.

Eine Nachricht wird aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

**In Gmail öffnen** im Menü **⋮** oben rechts öffnet die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht im Header zu finden sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread werden auch die Nachrichten vor Beginn des Threads angezeigt. **In Slack öffnen** oder die entsprechende Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich (tippe darauf, um sie zu ändern), Wiederholungen, Eingangszeitpunkt, wer die Aufgabe hinzugefügt hat, deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Werte, die in eigenen Codefeldern angezeigt werden, haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren wird nur der Wert in die Zwischenablage kopiert, einschließlich Zeilenumbrüchen.

Bei einer Aufgabe mit dem Hinweis „Wartet auf“ ist deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, **+** auf einem Handy oder `N`) kannst du eine Aufgabe zu beliebigen Themen hinzufügen. Beim Erstellen wird nichts gesendet. Wenn du nicht **Arbeit** oder **Privat** ausgewählt hast, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Die zugehörige E-Mail wird ebenfalls gefunden, auch wenn sie schon älter ist.

Wenn du das Formular schließt, bevor du die Aufgabe hinzugefügt hast, bleiben deine Eingaben und Auswahlmöglichkeiten für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner eigenen Sprache. Über das Kalendersymbol findest du schnelle Vorschläge und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Firmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, etwa eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. In jedem Ergebnis steht, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der danebenstehenden Kamera ein Foto aufnehmen. Es sind bis zu fünf Dateien möglich, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Du kannst auch nur Dateien hinzufügen. The Machine erstellt daraus eine Aufgabe, zum Beispiel aus einer PDF- oder Textdatei. Ein Foto wird als kleine Vorschau angezeigt. Tippe darauf, um es in voller Größe zu sehen.
