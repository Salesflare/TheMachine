---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, bei der du gefragt bist, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 1de90b8d9b8d0023
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich betrifft. Pro Anliegen gibt es eine Aufgabe, unabhängig davon, wie viele Nachrichten dazugehören.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben steht ein letzter Schritt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, der erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, worauf du warten musst. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist eine Entscheidung oder Antwort von dir nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht es unter dem Titel), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du nur lesen musst und nichts tun musst (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal steht bei einer vorbereiteten Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine herausgefunden hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Verwendet werden Quellen aus dem jeweiligen Bereich der Aufgabe. Private Quellen bleiben außen vor.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn deine Antwort überprüft werden muss, steht bei der Aufgabe „Gesendet. Prüfe, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, in der du nur die Arbeit versprichst, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. In der Sendebestätigung steht warum. **Öffnen** führt dich zur Aufgabe. Über die Suche findest du sie anhand des Titels oder der Person, an die sie ging, auch unter Später und Erledigt.

Unter **Für dich** stehen überfällige und bis morgen fällige Aufgaben zuerst, danach Fragen aus deiner Fleet, dann Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige und bis morgen fällige Aufgaben zuerst, der Rest ist nach Aktualität sortiert. Die Seitenleiste hat dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die ihren Sinn verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du es versprochen hast, ob diese Woche eine Frist ansteht, wie eng du den Personen stehst und ob sich etwas durch Warten verschlimmert oder an Relevanz verliert. Du musst nichts einstellen und es fallen keine zusätzlichen KI-Kosten an.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, bringt **Wieder öffnen** sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Dabei gibt es **Rückgängig**. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, bei der nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei erwähnt wird, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse stammt, die nur einer Person ähnelt, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe deutlich darauf hin: „Das ist nicht Sam Lee.“ Als Absender wird die eigene Adresse angezeigt, nie der verwendete Name. Deine Machine prüft so eine Nachricht bei der Person unter der Adresse, die du bereits hast, und nie bei der Person, die sie geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der nächste Zeitpunkt für eine Nachfrage sie zurückbringt. Wenn du nur auf eine Antwort warten möchtest, bitte im Chat der Aufgabe darum, keine Erinnerung zu senden.

Eine Aufgabe, die auf ein bestimmtes Datum wartet, steht unter **Kommt später zurück**. Dort siehst du, wann sie wiederkommt. Wenn deine Machine eine Prüfung versprochen hat, führt sie sie dann durch und bringt das Ergebnis zurück. Siehe [Zurückstellen](snooze.md).

Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, falls sie später am selben Tag liegt, oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie nennt, auf wen sie noch wartet. Die Schaltfläche heißt **Erinnerung verfassen**: ein kurzer Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne über die Quellenzeile der Aufgabe das Gespräch, um selbst eine Erinnerung zu schreiben. Sobald sie gesendet wurde, kehrt die Aufgabe bis zur nächsten Prüfung zu **Wartet auf andere** zurück. Wenn deine Antwort noch ausstand, kann die Aufgabe zu **Erledigt** wechseln, sobald die Antwort sie abschließt. Eine Antwort, die nur die Arbeit verspricht, lässt sie offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt der Nachfrage nichts eintrifft, kommt sie mit **Erinnerung verfassen** zurück. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor sie geschlossen wird, vergleicht deine Machine das Ergebnis mit der Vereinbarung im zugehörigen Thread, etwa mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und sagt, was sie geprüft hat. Wenn etwas abweicht, deine Zustimmung übersprungen wurde oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, etwa bei einer Antwort an die betreffende Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So führt eine Antwort nur zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite zum Zeitpunkt der Nachfrage. Ist es dort zu sehen und war es zu Beginn der Wartezeit noch nicht zu sehen, wird es vor dem Schließen genauso geprüft. Die Seite wird nur gelesen, wie es jede Besucherin tun würde. Es wird nichts gesendet.

Wenn es nicht auf der Seite steht und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gab, wandert von Für dich zu **Älter**. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben zuerst. „Nichts Neues“ bedeutet, dass es keine neue Nachricht und keine Aktivität von dir gab, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende und bald fällige Aufgaben sowie Aufgaben, bei denen eine Nachricht unterwegs ist, bleiben unter Für dich. Auch wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben mit einem Versprechen von dir und Aufgaben, die einem Ziel helfen, bleiben dort, sofern sie nicht ihren Sinn verlieren. Mit **Alle verwerfen** werden nach einmaliger Bestätigung alle Aufgaben unter Älter als nicht nötig markiert. Mit **Nicht nötig** geht das einzeln. Es gibt jeweils **Rückgängig**. Sobald es bei einer Aufgabe etwas Neues gibt, kommt sie zurück zu Für dich.

Wenn eine Aufgabe seit einer Woche niemand bearbeitet hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Es gibt **Rückgängig**. Mit **Behalten** bleibt sie bestehen und es wird nie wieder nachgefragt. Wenn du eine weitere Woche nicht antwortest, wird sie unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht sendest, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Einmal pro Woche kann für ein Projekt, bei dem es ruhiger geworden ist und keine Aufgaben offen sind, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, hält deine Machine ein Nickerchen und die Liste bleibt leer. Während einer Prüfung wird sie wieder aktiv und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verzögert, steht es in der Zeile. Darunter gibt es **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Warnung zu deiner Machine selbst, etwa wenn ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin erfassten Aufgaben, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf das **×** tippst, wird sie auf all deinen Geräten ausgeblendet, bis die nächste Zusammenfassung kommt.

Wenn sich dort mehr als drei weitere Elemente sammeln, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder Gerade erledigt, werden sie zu einer Zeile mit ihren Namen eingeklappt. Was deine Aufmerksamkeit am meisten braucht, steht zuerst. Tippe auf einen Namen, um das Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle Elemente zu öffnen, auch die, deren Name nicht hineinpasst. Drei oder weniger Elemente werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den gefilterten Bereich.

Bei einer Aufgabe für ein Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Nachrichten, die sie lesen und von denen aus sie senden kann, wechseln mit. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um fortgesetzt zu werden, und alle zugehörigen Nachrichten dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann die Nachrichten, aus denen sie entstanden ist, immer lesen. Wenn sie andere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, gilt als privat. E-Mails für eine andere Firma von dir gehören zu den Aufgaben dieser Firma. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein persönliches Konto erreicht, etwa eine Kundin über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zur Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder eingeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe erscheint und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Die Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach dem Verschieben, sofern du nichts anderes auswählst.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail gesendet wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von Für dich nacheinander durch sie gehen, in der Reihenfolge der Liste. Jede wird mit dem vollständigen Entwurf angezeigt. Du kannst **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** oder **Überspringen** wählen. Auf dem Handy findest du Zurückstellen und Nicht nötig unter **⋯**.

Mit Erledigt und Nicht nötig wird die Aufgabe geschlossen und die nächste geöffnet. Du kannst die Aktion rückgängig machen. Auf einem Computer startest du mit `O`. Enter sendet, was gerade angezeigt wird, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` führt zurück zu einer übersprungenen Aufgabe, `Z` macht die letzte Aktion rückgängig und Esc beendet den Ablauf. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt, wie lange die Aufgaben bei deinem Tempo dauern, etwa „2 Min.“. Nichts wird gesendet, bevor du es freigibst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Feld geöffnet. Ctrl+Enter (⌘Enter auf dem Mac) sendet deinen Text, mit Esc kehrst du zur Aufgabe zurück. Bei der Aufgabe steht dann **Wird umgeschrieben…** mit deinem Text. Mit Enter gehst du weiter, während der Text überarbeitet wird. Sobald der neue Entwurf fertig ist, erscheint die Aufgabe am Ende des Durchgangs wieder, markiert mit **Neuer Entwurf**.

Wenn unter dem Feld eine Bearbeitung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Auch eine Aufgabe, die dir eine Frage stellt, ist dabei: Mit **Antworten** gibst du deine Antwort. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, werden Prüfungen angehalten. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei Prüfungen „Nachts pausiert, Aufholen um 06:30“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt, bis du eine Stunde lang nicht mehr aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie samt **Details** zu sehen. Damit werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, sowie **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile mit den Ergebnissen aus allen gelesenen Quellen, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Sie bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt wartet, etwa bis zur morgendlichen Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung samt Symbol der Quelle zu sehen: Absender, Betreff oder erste Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Für einen Thread wird kein Grund angezeigt, wenn bei der Prüfung nur ein vager Grund angegeben wurde. Tippe auf einen Eintrag, um ihn mit dem Gesprächskontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Mit einem Tipp darunter siehst du den Rest. Eine Zahl nach einem Namen, etwa (3), zeigt an, wie viele neue Nachrichten dieser Chat hat. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, gelten aber nicht als neue E-Mails. Die eigenen E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder eine Benachrichtigung zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu deiner Abrechnung, Testphase oder Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**. Daneben gibt es **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe steht zuerst, dass es eine Gruppe ist, mit Name und Größe, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Kanal steht der Kanal unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Konversation im [Posteingang](inbox.md) verknüpft ist, wird die Konversation als erledigt markiert, sobald die letzte offene Aufgabe erledigt ist. Wenn du die Aufgabe wieder öffnest, kommt die Konversation zurück. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Konversation nie zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: die Art der Ausführung oder, sobald ein Entwurf fertig ist, was daran geändert werden soll. Wenn du den Text nicht fertig schreibst, ist er bei deiner Rückkehr noch da. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf bleibt sichtbar, ausgegraut und so geöffnet, wie du ihn verlassen hast. Das Feld wird geschlossen. Unter **Deine Änderung wird umgesetzt …** steht, was du angefragt hast. **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Bei einem vorbereiteten Entwurf kann darunter **Anderer Ansatz** stehen. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Bearbeitung anfragst.

Mit **Als erledigt markieren** bestätigst du, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar, andernfalls oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Nachricht gibt es **Rückgängig**. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Ansicht, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa durch eine Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten an anderer Stelle mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des Arbeits- oder Privatbereichs der Aufgabe. Das wird nicht bei der Aufgabe angezeigt. Es gehört zu deinem [Wissenexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn du die Aufgabe auf andere Weise erledigen möchtest, sag es im **Chat**. In der Antwort werden nur die Änderungen genannt, etwa das Zurückstellen und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht es ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in einem bestimmten Rhythmus zurück](recurring.md).
- **Nicht nötig**: Die Aufgabe verschwindet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa mit „Benenne sie in … um“. Der Titel bleibt erhalten.

Mit **Wieder öffnen** kommt eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird an der Stelle fortgesetzt, an der er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsangaben aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt ist, etwa eine Bestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Unter **Erledigt / verworfen** wird sie als „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemand anderen als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den betreffenden Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: Neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Eine Antwort, die du über **Lesen** sendest, zählt zur selben Aufgabe. Tippe erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp gezeigt, was du tun kannst: **Änderungen anfragen** und **Nicht nötig**. Außerdem steht dort, dass nichts gesendet wird, bevor du auf **Senden** tippst. Der Tipp wird dauerhaft ausgeblendet, sobald du die Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben auf der Seite Aufgaben eine Nachricht und nennt die Person, die am längsten auf deine Antwort wartet. Der Entwurf für diese Antwort wird zuerst erstellt, damit er bereit ist, wenn du ankommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, die Organisation, wenn sie relevant ist und nicht nur der Arbeitsplatz der Person, das Projekt, Arbeit oder Privat und der Zeitpunkt, an dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird ein Foto oder Logo angezeigt, wenn es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breiter Schriftzug, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Kontakt schon lange zurückliegt oder unbeantwortet ist. Außerdem werden nicht verbundene Kanäle wie WhatsApp genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blasseren Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Konversation im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, über das Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Beim Entwurf zeigt das Logo, wohin er gesendet wird, damit du sofort erkennst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn sich der Entwurf auf die Eingabe einer anderen Person stützt, etwa auf einen Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als ein Gespräch angezeigt, chronologisch von alt nach neu: erst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten darauf. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten zur Aufgabe sind in Chats und E-Mail-Threads mit „Diese Aufgabe“ gekennzeichnet und geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten geladen. Bei einer E-Mail wird der restliche Thread darüber und darunter eingeklappt angezeigt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Ansicht und kehrst zur Aufgabe zurück.

In einer E-Mail- oder WhatsApp-Konversation kannst du über die Büroklammer eine Datei anhängen, einen Screenshot in die Antwort einfügen oder Dateien auf die Konversation ziehen. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn sich die Konversation in deinem Posteingang befindet, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links dargestellt, nie als roher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Konversationstitel, Absendernamen und breite Tabellen.

Eine Nachricht lässt sich auf dieselbe Weise über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung öffnen. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht bereits in der Kopfzeile zu sehen sind, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die entsprechende App für die Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die ursprüngliche Nachricht findest du unter **Details**.

Werte in eigenen Codefeldern haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Kopiert wird nur der Wert, einschließlich der Zeilenumbrüche.

Eine Aufgabe mit dem Hinweis „Wartet auf“ verknüpft deine letzte Nachricht an die betreffende Person, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (auf einem Computer unter **Suchen**, auf einem Handy über **+** oder mit `N`) kannst du für alles eine Aufgabe erstellen. Dabei wird nichts gesendet. Wenn weder **Arbeit** noch **Privat** ausgewählt ist, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Außerdem wird die E-Mail gefunden, auf die sich die Aufgabe bezieht, auch wenn sie schon älter ist.

Schließt du das Fenster, bevor du die Aufgabe hinzufügst, sind dein Text und deine Auswahl beim nächsten Mal noch da, Dateien allerdings nicht. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Über das Kalendersymbol findest du Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in einem bestimmten Rhythmus zurück. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Firmen, um die es geht, bis zu fünf.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis siehst du, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein reichen aus: Aus einer PDF- oder Textdatei werden die Aufgabenangaben übernommen. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
