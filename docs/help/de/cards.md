---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, für die du gebraucht wirst, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 36b1e29d5b3c28a5
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn du gebraucht wirst. Eine Aufgabe pro Sache, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, den du schon beantwortet hast, ein Support-Gespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, der während deiner Abwesenheit abgeschlossen wurde. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt eine Mitteilung.
- **Für dich**: Alles, worauf du wartest, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist eine Entscheidung oder Antwort von dir nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst. Es gibt nichts zu tun (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die anscheinend schon abgeschlossen sind, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe einen kurzen Hinweis zu einer Entscheidung deiner Machine, zum Beispiel warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die vorherige Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Deine Machine verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt Quellen aus, die privat bleiben.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn deine Antwort geprüft werden muss, steht in der Aufgabe „Gesendet. Es wird geprüft, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, in der du nur versprichst, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. Der Sendehinweis erklärt warum. **Öffnen** bringt dich zur Aufgabe. Über die Suche findest du sie anhand des Titels oder der Person, an die sie ging, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest ist nach Aktualität sortiert. Auch die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten Aufgaben. Aufgaben, die zunehmend an Bedeutung verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig die Sache ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie nahe du den beteiligten Personen stehst und ob sich die Lage durch Warten verschlimmert oder an Relevanz verliert. Du musst nichts einstellen, und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine ein Anzeichen dafür gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, bringt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Arbeit erledigt ist, schließt sich die Aufgabe nach einem Tag von selbst. Du kannst sie mit **Rückgängig** wiederherstellen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, sobald deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein einzelnes Emoji oder eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer bekannten Person aussieht, etwa sam@acme-corp.example statt sam@acmecorp.example, steht in der Aufgabe klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft so eine Nachricht bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der jeweilige Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der Zeitpunkt der nächsten Nachfrage sie zurückbringt. Wenn du nur auf eine Antwort warten möchtest, bitte im Chat der Aufgabe darum, keine Erinnerung zu senden.

Eine Aufgabe, die auf ein Datum wartet, steht unter **Kommt später zurück** und zeigt, wann sie wieder erscheint. Wenn deine Machine eine Prüfung versprochen hat, führt sie sie dann durch und zeigt dir das Ergebnis. Siehe [Zurückstellen](snooze.md).

Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, wenn diese später am selben Tag liegt, oder am nächsten Morgen, wenn die Frist schon vorbei ist. Sie nennt, auf wen sie noch wartet. Als Schaltfläche wird **Erinnerung verfassen** angezeigt: ein kurzer Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung steht unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, um selbst eine Erinnerung zu verfassen. Sobald sie gesendet wurde, kehrt die Aufgabe bis zur nächsten Prüfung zu **Wartet auf andere** zurück. Wenn du die Antwort schuldest, kann die Aufgabe zu **Erledigt** wechseln, sobald deine Antwort die Sache klärt. Eine Antwort, in der du nur versprichst, die Arbeit zu erledigen, lässt die Aufgabe offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eintrifft, kommt sie mit **Erinnerung verfassen** zurück. Sag im Chat, wenn etwas anderes als erledigt gelten soll.

Bevor sie geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, zum Beispiel dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe mit einer Erklärung zurück.

Wenn die Antwort bereits auf einer anderen Aufgabe steht, etwa als Antwort auf deine Nachricht, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du erwähnt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufragen. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jeder andere Besucher und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück, mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wechselt von „Für dich“ zu **Älter**. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben ganz oben. „Nichts Neues“ heißt: keine neue Nachricht zur Aufgabe und nichts, was du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende, bald fällige und gerade versendete Aufgaben bleiben unter „Für dich“. Dasselbe gilt für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, für die du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, außer wenn sie an Bedeutung verlieren. **Alle verwerfen** markiert nach einmaliger Bestätigung alle nicht benötigten Aufgaben unter „Älter“ als **Nicht nötig**. Einzelne Aufgaben kannst du ebenfalls so markieren. Mit **Rückgängig** lässt sich das zurücknehmen. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu „Für dich“.

Eine Aufgabe, die eine Woche lang niemand angerührt hat, fragt einmal nach: **Noch nötig?** **Nicht nötig** schließt sie mit **Rückgängig**. **Behalten** behält sie, und deine Machine fragt nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Einmal pro Woche kann für ein ruhendes Projekt ohne offene Aufgaben eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn du nichts tun musst, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während einer Prüfung wacht sie auf und zeigt dir das an. Wenn eine Prüfung fehlgeschlagen oder überfällig ist, steht es in der Zeile, darunter **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und was sie umfasst hat, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, wird sie auf all deinen Geräten ausgeblendet, bis die nächste Zusammenfassung kommt.

Wenn dort mehr als drei zusätzliche Elemente zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie in einer Zeile mit ihren Namen eingeklappt. Was dich am dringendsten braucht, steht zuerst. Tippe auf einen Namen, um das jeweilige Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu sehen, auch wenn ein Name nicht hineinpasst. Bei höchstens drei Elementen werden sie einzeln angezeigt. Nutzungslimits, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die gefilterte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie lesen und senden darf, wird mit verschoben. **Rückgängig** im Hinweis verschiebt sie zurück.

Wenn eine Aufgabe deinen anderen Bereich benötigt und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald deine Machine herausfindet, wohin sie gehört. Bis dahin ist sie weder „Arbeit“ noch „Privat“ zugeordnet und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, von denen sie stammt. Wenn sie andere Nachrichten aus deinem jeweils anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein persönliches Konto erreicht, etwa eine Nachricht von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) im Zusammenhang mit der Arbeit, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe erscheint und mit wem sie geteilt wird, niemals, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, außer du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin über die Arbeitsadresse, an die ihre E-Mail gesendet wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander durch sie, eine nach der anderen in Listenreihenfolge. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

„Erledigt“ und „Nicht nötig“ schließen die Aufgabe und führen zur nächsten. Das lässt sich mit „Rückgängig“ zurücknehmen. Am Computer startet `O` den Durchgang. Enter sendet, was auf dem Bildschirm steht, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` kehrt zu einer übersprungenen Aufgabe zurück, `Z` macht etwas rückgängig und Esc beendet den Durchgang. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt, wie lange die Aufgaben bei deinem Tempo dauern, etwa „2 Min.“. Nichts wird gesendet, bevor du es freigibst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Ctrl+Enter (⌘Enter auf einem Mac) sendet deine Eingabe, Esc führt zurück zur Aufgabe. Anschließend zeigt die Aufgabe **Wird umgeschrieben…** und deine Worte. Mit Enter gehst du weiter, während der Text überarbeitet wird. Wenn der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Eine Aufgabe, die dir eine Frage stellt, ist ebenfalls dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen hinzu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, werden Prüfungen angehalten. Neue Nachrichten werden trotzdem gelesen und gespeichert und um 06:30 Uhr gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei Prüfungen: „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht aktiv warst. **Jetzt prüfen** startet immer sofort eine Prüfung.

**Jetzt prüfen** liest alle Quellen sofort. Wenn keine Aufgabe offen ist, tippe auf die Zeile deiner Machine, um sie anzuzeigen. Mit **Details** öffnest du „Prüfungen“ unter „Verbindungen“. Wenn Aufgaben offen sind, tippe oben auf **Geprüft um 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**.

An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen oder überfällig ist. Tippe erneut darauf, um die Details zu schließen, auch wenn eine Prüfung läuft. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was deine Machine in allen gelesenen Quellen gefunden hat, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt zurückgehalten wird, etwa bis zur morgendlichen Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht bereits“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn mit dem Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), zeigt, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails, die an dich gesendet wurden. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails, die deine Machine selbst an dich sendet, etwa deine morgendliche Zusammenfassung oder eine Fehlermeldung, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnung, Testzeitraum oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe stehen zuerst der Gruppenname und die Mitgliederzahl, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe abschließt. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die Unterhaltung nie zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie die Aufgabe erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nicht fertig schreibst, ist er bei deiner Rückkehr noch da. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrer Stelle und der aktuelle Entwurf bleibt sichtbar, abgeblendet und so geöffnet, wie du ihn verlassen hast. Das Eingabefeld schließt sich, und deine Änderungswünsche stehen unter **Deine Änderung wird umgesetzt …** (bei einer Nachricht aus dem Chat der Aufgabe steht **Bin dran…**, auch wenn die Nachricht eine Frage enthält). **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Erklärung erhalten.

Bei einem vorbereiteten Entwurf kann darunter **Anderer Ansatz** angeboten werden. Öffne die Option, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche neben den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar. Sonst findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Meldung kannst du mit **Rückgängig** den Vorgang zurücknehmen. Wisch die Meldung weg oder zieh sie mit der Maus aus dem Fenster, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des Arbeits- oder Privatbereichs. Diese Verknüpfung wird nicht in der Aufgabe angezeigt. Sie ist Teil deines [Datenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat** der Aufgabe. Die Antwort nennt nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, etwa das Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Kümmere dich darum**: Übergib das gesamte Ergebnis, nicht nur diesen Schritt. Das Fenster wird über der Aufgabe geöffnet. Beschreibe, woran Erfolg zu erkennen ist, wie lange es dauern soll und welche Grenzen gelten. Deine Machine plant, bereitet Aufgaben vor und hakt nach, bis das Ziel erreicht ist oder du den Vorgang stoppst. Jede Nachricht gibst du weiterhin selbst frei. Siehe [Ziele](dashboard.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um ihn zu ändern. Oder bitte im Chat darum, etwa: „Benenne die Aufgabe in … um.“ Dein Titel bleibt erhalten.

**Wieder öffnen** bringt eine geschlossene Aufgabe zurück. Sie kommt auch von selbst zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Die Aufgabe zeigt dann, wann sie zurückgekommen ist, und wird wie eine neue sortiert. Der Chat wird an derselben Stelle fortgesetzt, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, dem Fälligkeitsdatum und den Zahlungsdaten aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und lässt Slack diese Chats lesen. Wenn eine spätere Nachricht zeigt, dass eine Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Nach **Ausführen** wird der Entwurf sofort angezeigt. Bis die Prüfung abgeschlossen ist, steht dort „Slack wird noch geprüft“. Du kannst ihn schon senden. Wenn sich durch Slack etwas ändert, wird der Entwurf aktualisiert, es sei denn, du hast ihn bearbeitet, zum Senden geöffnet oder gesendet. Stellt sich heraus, dass die Aufgabe schon erledigt ist, wird sie nicht geschlossen. Stattdessen wird sie mit **Sieht erledigt aus** und einer Erklärung angezeigt, damit du entscheiden kannst. Ein im Voraus vorbereiteter Entwurf wartet zuerst auf die Prüfung durch Slack.

Wenn jemand nach Erstellung deines Entwurfs in derselben Unterhaltung geschrieben hat, wird **Senden** angehalten. Es steht dort: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Eine Antwort, die du über **Lesen** sendest, zählt zur selben Aufgabe. Drücke erneut auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe wird an den neuen Plan angepasst. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit dem Hinweis „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Erklärung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben werden in einem kurzen Tipp die wichtigsten Aktionen vorgestellt: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird erklärt, dass nichts gesendet wird, bevor du auf **Senden** drückst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × drückst.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie bereit ist, wenn du ankommst.

Jede Aufgabe beginnt mit ihrem Titel. Die Zeile darunter zeigt, wo die Aufgabe steht, wann sie fällig ist, wie oft sie wiederkehrt, um wen es geht, die Organisation, wenn eine beteiligt ist (nicht nur, weil jemand dort arbeitet), das Projekt, „Privat“, wenn du alle Aufgaben ansiehst, und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Unter **Details** siehst du, dass du die Aufgabe selbst hinzugefügt hast, zu welchem Bereich sie gehört und ihren vollständigen Wiederholungsrhythmus. Wenn The Machine noch daran arbeitet, etwa „Wird vorbereitet…“ oder „3 Nachfassnachrichten werden geschrieben…“, pulsiert ein kleiner Punkt neben dem Text sanft. Wenn dein Gerät weniger Bewegung anzeigt, bleibt er ruhig.

Bei längeren Zusammenfassungen oder Entwürfen werden die ersten Zeilen angezeigt, gefolgt von „…“. Mit **Mehr anzeigen** öffnest du den Rest.

Für einen Namen und eine Organisation wird das Foto oder Logo angezeigt, falls es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Wenn ein Logo in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls die Initiale angezeigt.

Die Person bei einer Aufgabe ist die Person, um die es geht: wer die Nachricht geschrieben hat, aus der die Aufgabe stammt, der Gast des zugehörigen Meetings oder jemand, der im Titel oder Text erwähnt wird. Bei einem Anruf, in dem nur eine Uhrzeit genannt wird, wird der Gast nicht hinzugefügt. Wenn deine Machine die Person nicht kennt, zeigt sie den Namen des Chats oder gar niemanden an.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Das wird angezeigt, wenn der letzte Kontakt mit der Person lange zurückliegt oder unbeantwortet ist. Genannt werden auch nicht verbundene Kanäle, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Ein Titel beschreibt, was zu tun ist, und wird nur geändert, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich dort direkt beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Der Entwurf zeigt das Logo des Ziels. So siehst du sofort, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf einer Eingabe an anderer Stelle basiert, etwa auf einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, mit den ältesten Nachrichten zuerst: den Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und den Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Nachrichten zur Aufgabe sind mit „Diese Aufgabe“ markiert und werden in der Ansicht, im Chat und im E-Mail-Thread geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail wird der Rest des Threads darüber und darunter eingeklappt angezeigt. **Zurück zur Aufgabe**, gekennzeichnet mit einem Zurück-Pfeil im Menü **⋮**, schließt die Unterhaltung und zeigt wieder die Aufgabe.

Verwende in einer E-Mail- oder WhatsApp-Unterhaltung die Büroklammer, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang liegt, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Drücke darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als roher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung geöffnet. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, falls du diese installiert hast.

Unter **Details** einer E-Mail siehst du nur Angaben, die nicht schon in ihrem Kopfbereich stehen, etwa vollständige cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** siehst du Name, Projekt und Bereich (tippe auf einen Eintrag, um ihn zu ändern), Wiederholungsrhythmus, Eingangszeitpunkt und wer die Aufgabe hinzugefügt hat, deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie stammt, steht unter **Details**.

Werte, die in eigenen Codefeldern angezeigt werden, haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren wird nur der Wert in die Zwischenablage übernommen, einschließlich Zeilenumbrüchen.

Bei einer Aufgabe mit dem Hinweis „Wartet auf“ ist deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Deine Machine findet auch ältere E-Mails, auf die sie sich bezieht.

Schließt du das Fenster vor dem Hinzufügen, sind dein Text und deine Auswahl beim nächsten Mal noch da. Dateien bleiben nicht erhalten. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner Sprache. Über das Kalendersymbol findest du schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine beliebige andere Nachricht, auf die The Machine Zugriff hat. Suche nach Text oder Absender. Bei jedem Treffer siehst du die Quelle, den Absender und den Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der danebenstehenden Kamera ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie die Aufgabe bearbeitet. Auch Dateien allein reichen aus: The Machine erstellt anhand einer PDF- oder Textdatei eine Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
