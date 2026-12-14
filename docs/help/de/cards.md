---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, um die du dich kümmern musst, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 07e7d10b3661a35d
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Thema, unabhängig davon, über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem, das erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Dein Handy wird ebenfalls darüber informiert.
- **Für dich**: Alles, was auf dich wartet, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einer Besprechungsübersicht oder der Tageszusammenfassung ein Hinweis, dass sie nur zum Lesen gedacht ist und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Aufgaben ohne Neuigkeiten seit einer Woche, eingeklappt weiter unten.
- **Wartet auf andere**: Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt, eingeklappt weiter unten.
- **Kommt später zurück**: zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die offenbar schon erledigt sind, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden erscheint eine kurze Nachricht, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die die Arbeit nur zusagt, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gesendet wurden, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, anschließend Nachfassnachrichten eines Boards und danach der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Aktualität. In der Seitenleiste bleibt die Reihenfolge gleich.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten Aufgaben. Aufgaben, die zunehmend ihren Sinn verlieren, stehen ganz unten. Deine Machine beurteilt das anhand ihres bisherigen Wissens: wie wichtig die Aufgabe ist, welches Versprechen du gegeben hast, ob diese Woche eine Frist ansteht, wie nah du den beteiligten Personen stehst und ob Warten die Situation verschlimmert oder die Aufgabe weniger relevant macht. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen nicht bald fälligen Aufgaben. Darunter stehen **Hilft bei:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie selbst erledigt hast, etwa mit einer Antwort in Gmail oder Slack. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur einer Person ähnelt, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe klar darauf hin: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft so eine Nachricht mit der Person unter der Adresse, die du bereits hast, niemals mit der Person, die sie geschrieben hat.

Eine Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, zeigt bei **Wartet auf:** den betreffenden Schritt an. Sie steht eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder hervorholt. Das gilt auch, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor ihrer Frist zurück, bei einer Frist noch heute erst zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt an, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** bei **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eintrifft, kommt sie mit **Schreib eine kurze Erinnerung** in ihrem Chat zurück. Sag im Chat, was als erledigt gelten soll, wenn du das ändern möchtest.

Vor dem Schließen vergleicht deine Machine das Ergebnis mit den Vereinbarungen im Nachrichtenverlauf, etwa dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt, was sie geprüft hat. Gibt es Abweichungen, wurde dein Okay übergangen oder ist dein eigener Teil eines Austauschs noch offen, kommt die Aufgabe mit einer entsprechenden Erklärung zurück.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, etwa als Antwort auf eine Nachricht an die Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** auf die andere Aufgabe verwiesen. So gehört zu einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite zum Zeitpunkt des Nachfassens. Ist der Eintrag dort sichtbar und war er es zu Beginn der Wartezeit noch nicht, wird er vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nichts.

Wenn der Eintrag auf der Seite noch fehlt und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. In ihrem Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe ohne Neuigkeiten seit einer Woche wandert von Für dich nach **Älter**, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst kommen. Als Neuigkeit zählt weder eine neue Nachricht zur Aufgabe noch etwas, das du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, zu denen etwas gesendet wird, bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, zu denen du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, sofern sie nicht ihren Sinn verlieren. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter Älter als nicht nötig. **Nicht nötig** erledigt das einzeln, jeweils mit **Rückgängig**. Bei Neuigkeiten kommt eine Aufgabe zurück zu Für dich.

Wenn eine Aufgabe eine Woche lang niemand bearbeitet hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen, mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt sie bestehen. Danach fragt sie nie wieder. Wenn du eine weitere Woche lang nicht antwortest, wird sie unter Kommt später zurück eingeklappt und nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht sendest, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Einmal pro Woche kann ein Projekt, in dem es ruhig geworden ist und zu dem keine offenen Aufgaben gehören, eine Aufgabe mit einem konkreten nächsten Schritt erhalten. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und die Liste bleibt leer. Während einer Prüfung wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, wird das angezeigt, mit **Jetzt prüfen** darunter.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste zeigst du alle Aufgaben oder nur eine Art davon an. Auf Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat aktiviert ist, bringt dich **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa zu einem Teil, das wiederholt neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der obersten Zeile stehen deine letzte morgendliche oder abendliche Zusammenfassung und die darin gezählten Aufgaben, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen und mit **Kopieren** an beliebiger Stelle einzufügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung erscheint.

Wenn es keine aktuelle Zusammenfassung gibt, erscheint **Heute bisher**: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es bei **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Der Bereich bestimmt auch, auf welche Inhalte sie zugreifen und von wo aus sie etwas senden darf. Mit **Rückgängig** in der Nachricht verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, aus denen sie stammt, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls erscheint **Nach Arbeit verschieben**, und erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch dem passenden Bereich zugeordnet, sobald sie ihn findet. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie stammt. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeitskonto für E-Mails, das du als Privat markiert hast, zählt als Privat. E-Mails für eines deiner anderen Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa eine Nachricht von deiner Familie an deine Arbeitsadresse, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Nachricht eines Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) im Zusammenhang mit der Arbeit, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach einem Verschieben, sofern du nichts anderes auswählst.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die ihre E-Mail gesendet wurde. Sie wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben auf dich warten, führt dich **Durchgehen** in der Kopfzeile von Für dich nacheinander durch sie, in Listenreihenfolge. Du siehst jeden Entwurf vollständig sowie **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit Erledigt markierst du die Aufgabe als erledigt und gehst zur nächsten. Mit Rückgängig kannst du das rückgängig machen. Auf einem Computer sendet Enter den angezeigten Inhalt, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Ablauf. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, etwa „ungefähr 2 Min.“.

Mit **Änderungen anfragen** öffnet sich anstelle der Schaltflächen ein Eingabefeld. Ctrl+Enter (⌘Enter auf einem Mac) sendet deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Anschließend wird die Aufgabe mit deinen Worten und **Wird umgeschrieben…** angezeigt. Mit Enter gehst du weiter, während der Text überarbeitet wird. Wenn der neue Entwurf fertig ist, erscheint er am Ende des Durchlaufs als **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufordern.

Auch eine Aufgabe, die dir eine Frage stellt, ist dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen hinzu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat. Newsletter, Benachrichtigungen und Quittungen werden innerhalb einer Stunde bei der nächsten Prüfung berücksichtigt.

Nachts, von 00:00 bis 06:30, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei Prüfungen „Nachts pausiert, holt um 06:30 auf“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen Prüfungen wie gewohnt, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, findest du die Zeile auf einem Computer oben. Sie erscheint nur kurz, während eine Prüfung läuft, fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was bei allen gelesenen Quellen gefunden wurde, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf die morgendliche Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um die einzelnen E-Mail-Verläufe, Chats und Benachrichtigungen mit dem Symbol ihrer Quelle zu sehen: wer geschrieben hat, der Betreff oder die ersten Worte und die dazugehörige Aufgabe oder der Grund, warum nichts zu tun war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Besprechung bereits für Donnerstag geplant“. Ein Verlauf zeigt keinen Grund, wenn die Prüfung nur einen vagen ergeben hat. Tippe auf einen Eintrag, um ihn mit dem dazugehörigen Nachrichtenverlauf zu lesen.

Die ersten 10 werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testphase oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen auch die Unterhaltung zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt die Unterhaltung zurück.

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie die Aufgabe erledigt werden soll oder, sobald ein Entwurf bereitsteht, was daran geändert werden soll. Wenn du deinen Text nicht abschickst, bleibt er erhalten, bis du zurückkommst. Mit **Abbrechen** wird er verworfen.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** stehen. Öffne den Entwurf, um den zweiten Vorschlag zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt und in der Nachricht erscheint **Rückgängig**. Wische die Nachricht weg oder ziehe sie mit der Maus zur Seite, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einer Besprechung? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die beteiligten Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast, in den Konten ihres Arbeits- oder Privatbereichs. Das wird nicht bei der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn du die Aufgabe anders erledigen möchtest, sag es im **Chat**. Die Antwort nennt nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Gib die Aufgabe an ein Teammitglied oder an [Claude Code oder Codex](hand-to-agent.md) weiter oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch in ihrem Chat darum bitten, etwa mit „Benenne sie um in …“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land als Aufgabe mit Betrag, Fälligkeitsdatum und den in der Rechnung angegebenen Zahlungsinformationen angezeigt. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht hinzugefügt. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs durch den Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einer Besprechung, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird als „Nicht mehr nötig“ unter **Erledigt / verworfen** verschoben. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: Neue Nachricht im Verlauf“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe erneut auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa eine Feier an einen anderen Ort verlegt oder eine Buchung storniert, aktualisiert The Machine ihre Aufgaben automatisch. Eine Aufgabe, die weiterhin wichtig ist, wird an den neuen Plan angepasst. Wenn nichts mehr zu tun ist, wird sie als „Nicht nötig“ unter **Erledigt / verworfen** verschoben. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Sobald du die Schaltfläche des Tipps verwendest oder auf × tippst, wird der Tipp dauerhaft ausgeblendet.

An deinem ersten Tag begrüßt dich oben in Aufgaben eine Nachricht und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. Die Zeile darunter nennt, worum es geht, gegebenenfalls die Organisation (aber nicht einfach nur, weil jemand dort arbeitet), das Projekt, Arbeit oder Privat und den Eingangszeitpunkt. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Namen und Organisationen werden mit Foto oder Logo angezeigt, sofern im Graph vorhanden, andernfalls mit ihren Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Schriftlogo, wird ebenfalls mit Initiale angezeigt.

Manchmal weist eine unauffällige Zeile darauf hin, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Kontakt schon lange zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer unauffälligen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit Eingabefeld. Eine E-Mail wird als Verlauf mit **Antworten** darunter angezeigt. Beim Entwurf zeigt das Logo, wohin er gesendet wird. So erkennst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe an anderer Stelle basiert, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten zum neuesten Beitrag: erst die Nachrichten vor der Aufgabe, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Nachrichten, die zur Aufgabe gehören, sind in der Übersicht, im Chat und im E-Mail-Verlauf mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei E-Mails ist der Rest des Verlaufs darüber und darunter eingeklappt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du die Büroklammer verwenden, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung im Posteingang liegt, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten hinter **•••** eingeklappt, wie in Gmail. Tippe darauf, um sie anzuzeigen. Links und Adressen werden als Links angezeigt, nie als reiner `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und darin scrollen, während die Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung geöffnet. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail im Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht bereits in der Kopfzeile enthalten sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der jeweiligen Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Dort findest du auch deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel wird der Chat geöffnet. Eine erledigte Aufgabe bleibt kurz. Die zugehörige Nachricht steht unter **Details**.

Eine Aufgabe mit „Wartet auf“ verknüpft deine letzte Nachricht an die Person, auf die du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (auf einem Computer unter **Suchen**, auf einem Handy über **+** oder mit `N`) kannst du für alles eine Aufgabe erstellen. Dabei wird nichts gesendet. Wenn **Arbeit** oder **Privat** nicht ausgewählt ist, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Außerdem wird die E-Mail gefunden, auf die sich die Aufgabe bezieht, auch wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl beim nächsten Öffnen erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht entfernst du sie.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Schnelloptionen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die dazugehörige Nachricht an: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, die The Machine kennt. Suche nach Text oder Absender. Bei jedem Ergebnis wird angezeigt, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Bis zu fünf Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie daran arbeitet. Auch nur mit Dateien kannst du eine Aufgabe erstellen: The Machine erstellt sie aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
