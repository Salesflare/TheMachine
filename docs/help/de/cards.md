---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: c9763afd4876ec72
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Thema, unabhängig davon, wie viele Nachrichten dazugehören.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben steht ein letzter Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem. Er wurde erledigt, während du weg warst. Er bleibt dort, bis du auf **Verstanden** tippst, höchstens einen Tag lang. Dein Handy wird ebenfalls darüber informiert.
- **Für dich**: Alles, was auf dich wartet, zuerst mit Fälligkeit bis morgen. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Tatsache oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist. **Erledigt** blendet sie aus.
- **Älter**: Zusammengeklappt. Hier stehen Aufgaben, bei denen es seit einer Woche nichts Neues gab (weiter unten).
- **Wartet auf andere**: Zusammengeklappt. Hier stehen Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die anscheinend schon erledigt sind, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Sie verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt private Quellen außen vor.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur die Arbeit verspricht, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gingen, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassaktionen eines Boards und anschließend die übrigen Aufgaben. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, die übrigen nach Aktualität. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die bald nicht mehr relevant sind, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, welches Versprechen du gegeben hast, ob diese Woche eine Frist ansteht, wie nah du den beteiligten Personen stehst und ob Warten die Sache verschlimmert oder weniger relevant macht. Du musst nichts einstellen, und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor den anderen Aufgaben ohne baldige Fälligkeit. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Arbeit erledigt ist, wird die Aufgabe nach einem Tag automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, sobald deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die einen Anhang erwähnt, obwohl keiner dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer bekannten Person aussieht, etwa sam@acme-corp.example statt sam@acmecorp.example, steht das ganz klar bei der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, niemals mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, und niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** gefolgt von diesem Schritt. Sie steht zusammengeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder nach oben holt.

Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist noch heute am Tag der Frist oder am nächsten Morgen, wenn die Frist schon vorbei ist. Sie nennt, auf wen sie noch wartet, und die Schaltfläche lautet **Erinnerung verfassen**. So kannst du einen kurzen Entwurf prüfen und senden. Die vorherige Zusammenfassung steht unter **Details**.

Geht es bei einer Aufgabe um ein Ergebnis, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingeht, kommt sie mit **Erinnerung verfassen** zurück. Um zu ändern, was als erledigt gilt, schreib es im Chat.

Bevor sie geschlossen wird, prüft deine Machine das Ergebnis anhand dessen, was im Thread vereinbart wurde, etwa Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt, was sie geprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe zurück und nennt den Grund.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, etwa bei einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** darauf. So ergibt eine Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jeder andere Besucher und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, bei der es seit einer Woche nichts Neues gab, wandert von „Für dich“ nach **Älter**, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst erscheinen. Als nichts Neues zählen weder neue Nachrichten zur Aufgabe noch Aktionen von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende und bald fällige Aufgaben sowie Aufgaben mit einer Nachricht, die gerade gesendet wird, bleiben unter „Für dich“. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben mit einem Versprechen von dir und Aufgaben, die einem Ziel helfen, es sei denn, sie verlieren an Relevanz. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. **Nicht nötig** tut das einzeln, jeweils mit **Rückgängig**. Wenn es bei einer Aufgabe etwas Neues gibt, kommt sie zurück zu „Für dich“.

Bei einer Aufgabe, die eine Woche lang niemand angefasst hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen, mit **Rückgängig**. **Behalten** behält sie bei, und die Frage wird nie wieder gestellt. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter „Kommt später zurück“ zusammengeklappt. Sie wird dann nicht mehr in der Zahl auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Ein Projekt, bei dem es seit einer Woche ruhig ist und keine offenen Aufgaben hat, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und lässt die Liste leer. Während einer Prüfung wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen oder überfällig ist, steht das in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Kategorie anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa dass ein Teil ständig neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste wechselst du auch direkt zur anderen Ansicht: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die oberste Zeile in der Liste zeigt den Titel und die Anzahl deiner letzten morgendlichen oder abendlichen Zusammenfassung, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf **×** tippst, ist sie auf all deinen Geräten verfügbar, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Quellen, aus denen sie lesen und an die sie senden darf, werden mitverschoben. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe nur in deinem anderen Bereich fortgesetzt werden kann und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch verschoben, sobald feststeht, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, gilt als privat. E-Mails für eine deiner anderen Firmen gehören zu den Aufgaben der jeweiligen Firma. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin oder ein Kunde auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ legt fest, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber niemals, wohin sie antwortet. Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach einer Verschiebung, sofern du nichts anderes auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die die E-Mail gesendet wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ nacheinander durch sie gehen, in der Reihenfolge der Liste. Dabei wird jeder Entwurf vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ markierst du die Aufgabe als erledigt und machst mit der nächsten weiter. Du kannst die Aktion rückgängig machen. Am Computer sendet Enter den Inhalt auf dem Bildschirm, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Ablauf. Die Schaltfläche zeigt an, wie lange es bei deinem Tempo dauert, etwa „2 Min.“. Es wird nichts gesendet, bis du es bestätigst.

Mit **Änderungen anfragen** erscheint anstelle der Schaltflächen ein Eingabefeld. Mit Ctrl+Enter (⌘Enter auf einem Mac) sendest du deinen Text. Esc führt zurück zur Aufgabe. Anschließend wird bei der Aufgabe **Wird umgeschrieben…** und dein Text angezeigt. Mit Enter gehst du weiter, während sie umgeschrieben wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Ablaufs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Feld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Auch eine Aufgabe, bei der du eine Frage beantworten sollst, ist Teil des Ablaufs: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten aus WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei den Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, schreibst, scrollst, im Chat etwas schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt, bis du eine Stunde lang nicht aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgabe offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, sowie **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung ausgeführt wird, fehlgeschlagen ist oder überfällig ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare folgen ihrem eigenen Zeitplan.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was in allen gelesenen Quellen gefunden wurde, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, wird angezeigt, bis wann sie wartet: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht schon fest“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn samt dem Gesprächskontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um die übrigen zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Probezeit oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Eine Aufgabe zeigt den nächsten Schritt an, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe steht das zuerst da, mit Name und Anzahl der Personen, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. In einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einem Gespräch im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen auch das Gespräch zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch das Gespräch als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt auch das Gespräch zurück.

Mit **Änderungen anfragen** gibst du an, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nur teilweise eingibst, ist er noch da, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrer Stelle und der aktuelle Entwurf bleibt sichtbar, verblasst und so geöffnet, wie du ihn hinterlassen hast. Deine Änderungswünsche stehen dort, wo du sie eingegeben hast, unter **Deine Änderung wird umgesetzt …**. **Senden** wird mit dem neuen Entwurf wieder eingeblendet. Er ersetzt den alten. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** stehen. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Bearbeitung anfragst.

Mit **Als erledigt markieren** kennzeichnest du eine Aufgabe als erledigt. Am Computer steht die Schaltfläche neben den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage direkt sichtbar. Andernfalls steht sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt und in der Meldung erscheint **Rückgängig**. Wische die Meldung weg oder ziehe sie mit der Maus weg, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa durch eine Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktionen mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die beteiligten Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, jeweils auf den Konten für „Arbeit“ oder „Privat“. Diese Aktionen werden nicht bei der Aufgabe angezeigt. Sie sind Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** werden sie entfernt.

Wenn du die Aufgabe anders erledigen möchtest, schreib es in ihrem **Chat**. Die Antwort nennt nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Übertrage die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsdaten auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ aufgeführt. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder Übergabe an jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil die Person gefragt wurde und Ja gesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand nach dem Erstellen deines Entwurfs im selben Gespräch geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig** sowie der Hinweis, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × drückst.

An deinem ersten Tag begrüßt dich deine Aufgabenliste oben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du ankommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, gegebenenfalls die Organisation (nicht einfach nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, sofern es im Graph vorhanden ist. Andernfalls werden die Initialen angezeigt. Wenn ein Logo in dieser Größe nicht gut zu erkennen wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird stattdessen auch die Initiale angezeigt.

Manchmal weist eine unauffällige Zeile darauf hin, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Kontakt lange zurückliegt oder unbeantwortet ist. Außerdem nennt sie nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, anstatt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um das Gespräch im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter geöffnet. Beim Entwurf wird das Logo des Ziels angezeigt. So siehst du sofort, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf den Beiträgen einer anderen Person an anderer Stelle beruht, etwa auf dem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als ein Gespräch gelesen, chronologisch von alt nach neu: zuerst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Nachrichten zur Aufgabe sind mit „Diese Aufgabe“ markiert und werden in der Übersicht, im Chat und in einem E-Mail-Thread geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei einer E-Mail ist der übrige Thread oberhalb und unterhalb davon zusammengeklappt. **Zurück zur Aufgabe** im Menü **⋮**, gekennzeichnet mit einem Zurück-Pfeil, schließt die Nachricht und zeigt wieder die Aufgabe.

Verwende in einem E-Mail- oder WhatsApp-Gespräch die Büroklammer, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf das Gespräch. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn das Gespräch in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** es dort bei derselben Nachricht. Mit der Zurück-Schaltfläche des Browsers gelangst du wieder zur Aufgabe.

In einer reinen Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** zusammengeklappt. Drücke darauf, um sie anzuzeigen. Links und Adressen werden als Links dargestellt, niemals als roher `<mailto:…>`-Text.

Lies und durchsuche E-Mails, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Gesprächstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung geöffnet und mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, bei dem sie eingegangen ist. Auf Android wird sie in der Gmail App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail werden nur Informationen angezeigt, die nicht bereits in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Eine Aufgabe mit „Wartet auf“ verknüpft deine letzte Nachricht an die andere Person mit der Nachricht, auf die du wartest: „E-Mail an Pat · Di.“

## Eigene Aufgabe erstellen

Mit **Neue Aufgabe** unter **Suchen** am Computer, **+** auf dem Handy oder `N` fügst du eine Aufgabe hinzu. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Außerdem findet sie die E-Mail, an die sie anknüpft, auch wenn sie älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl beim nächsten Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Meldung werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner eigenen Sprache. Das Kalendersymbol bietet Kurzauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Firmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Nachricht aus Slack, Teams, WhatsApp, Telegram oder einem anderen Dienst, auf den The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Treffer wird angezeigt, woher er stammt, wer ihn gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Bis zu 5 Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe. The Machine liest sie, wenn sie daran arbeitet. Auch Dateien allein reichen aus: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
