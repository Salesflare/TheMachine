---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was dich braucht, bereit für dein Okay. Hier erfährst du, was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6be41160097731b5
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Thema eine Aufgabe, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben siehst du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Ticket, das erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy erhält eine Benachrichtigung.
- **Für dich**: Alles, was auf dich wartet, zuerst alles, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (erst ist deine Entscheidung oder Antwort gefragt; kann die Arbeit ohne etwas, das nur du weißt oder hast, nicht weitergehen oder genutzt werden, etwa ohne einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts weiter zu tun ist. Mit **Erledigt** wird sie ausgeblendet.
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (weiter unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden erscheint ein kurzer Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gesendet wurden, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deinem Fleet, danach Nachfassnachrichten aus einem Board und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe bleibt an derselben Stelle, während deine Machine sie vorbereitet und wenn sie erledigt ist: Nur die Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest ist nach Neuigkeit sortiert. In der Seitenleiste gilt dieselbe Reihenfolge.

Direkt nach bald fälligen Aufgaben kommen die wichtigsten Aufgaben. Aufgaben, die bald nicht mehr relevant sind, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du ein Versprechen gemacht hast, ob diese Woche eine Frist ansteht, wie eng du mit den Personen verbunden bist und ob Warten die Situation verschlimmert oder etwas weniger relevant macht. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft bei:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, kannst du sie mit **Wieder öffnen** zurück auf deine Liste setzen. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass etwas erledigt ist, wird die Aufgabe nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung storniert.

Auch eine Aufgabe, die du bereits selbst erledigt hast, etwa mit einer Antwort in Gmail oder Slack, wird automatisch geschlossen. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine angehängt ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe ausdrücklich darauf hin: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, niemals mit dem Namen, den sie verwendet hat. Deine Machine überprüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie wird eingeklappt unter **Wartet auf andere** angezeigt, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, bei einer Frist, die noch heute liegt, zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt dann an, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen: Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, zu dem du nachfassen solltest, nichts kommt, erscheint sie mit **Schreib eine kurze Erinnerung** im Chat wieder. Sag im Chat, wenn etwas anderes als erledigt gelten soll.

Vor dem Schließen gleicht deine Machine das Ergebnis mit dem ab, was im zugehörigen Thread vereinbart wurde, etwa mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie überprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, erscheint die Aufgabe wieder und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa als Antwort auf eine Nachricht an die Person, wird stattdessen die wartende Aufgabe geschlossen. Sie verweist mit **Rückgängig** auf die andere Aufgabe, damit eine Antwort nur eine Aufgabe auslöst.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wurde, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn es dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur, wie jeder andere Besucher auch, und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor mit „Überprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat wieder.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wandert von Für dich nach **Älter**. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben zuerst. Als nichts Neues gelten weder neue Nachrichten zur Aufgabe noch etwas, das du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder das Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende und bald fällige Aufgaben sowie Aufgaben, bei denen der Versand schon läuft, bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, bei denen Warten die Situation verschlimmert, Aufgaben mit einem Versprechen von dir und Aufgaben, die einem Ziel helfen, sofern sie nicht bald an Bedeutung verlieren. Mit **Alle verwerfen** kannst du nach einmaliger Bestätigung alle Aufgaben unter Älter als nicht nötig markieren. **Nicht nötig** erledigt das für einzelne Aufgaben. Mit **Rückgängig** kannst du es rückgängig machen. Sobald es zu einer Aufgabe etwas Neues gibt, erscheint sie wieder unter Für dich.

Wenn seit einer Woche niemand eine Aufgabe angerührt hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Mit **Behalten** bleibt sie bestehen und fragt nie wieder nach. Wenn du eine weitere Woche nicht antwortest, wird sie unter Kommt später zurück eingeklappt und weder auf dem App-Symbol noch in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht kommt, erscheint sie wieder.

Ein Projekt, zu dem seit einer Woche nichts passiert ist und bei dem nichts offen ist, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, wartet deine Machine mit einer leeren Liste. Während sie etwas überprüft, wird sie aktiv und sagt Bescheid. Wenn eine Überprüfung fehlgeschlagen ist oder sich verspätet, wird es angezeigt. Darunter steht **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Warnung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Mit der Zeile oben in der Liste wechselst du auch direkt zur anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an einer beliebigen Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, wird sie auf allen deinen Geräten angezeigt, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den Bereich, nach dem du filterst.

Bei einer Aufgabe zu einem Projekt wird der Projektname unter dem Titel angezeigt. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie dort lesen und senden darf, wird ebenfalls verschoben. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um fortzufahren, und alle Nachrichten, auf denen sie beruht, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Verschoben wird erst, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, auf denen sie beruht. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat markiert hast, zählt als Privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Nachricht von einem Kunden in WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu Arbeitsangelegenheiten, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmen, wo eine Aufgabe angezeigt wird und mit wem sie geteilt wird, niemals, wohin die Antwort geht: Eine Antwort wird immer dort gesendet, wo die Unterhaltung stattfindet, auch nach dem Verschieben, sofern du keinen anderen Weg auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail geschickt wurde. Sie wird niemals in einem Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von Für dich sie einzeln in der Reihenfolge der Liste durch. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit Erledigt wird die Aufgabe als erledigt markiert und du fährst mit der nächsten fort. Mit Rückgängig kannst du das rückgängig machen. Am Computer sendet Enter, was auf dem Bildschirm steht. Mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `→` überspringst du sie und mit Esc brichst du ab. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, etwa „ca. 2 Min.“

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Ctrl+Enter (⌘Enter auf einem Mac) sendet deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Anschließend wird bei der Aufgabe **Wird umgeschrieben…** mit deinen Worten angezeigt. Mit Enter gehst du weiter, während der Text überarbeitet wird. Wenn der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Eine Aufgabe, bei der dir eine Frage gestellt wird, gehört ebenfalls zum Durchgang: Mit **Antworten** gibst du deine Antwort. Aufgaben, die noch vorbereitet werden, kommen hinzu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Deine Machine prüft neue Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Quittungen werden bei der nächsten Überprüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Überprüfungen: Neue Nachrichten werden weiterhin gelesen und gespeichert. Um 06:30 Uhr werden sie gemeinsam überprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Überprüfungen „Nachts pausiert, Aufarbeitung um 06:30 Uhr“. Wenn du nachts in der App klickst, tippst oder scrollst, in einem Chat schreibst oder auf eine Aufgabe tippst, laufen die Überprüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie zusammen mit **Details** zu sehen. Damit öffnest du die Überprüfungen unter Verbindungen. Wenn Aufgaben offen sind, findest du sie am Computer oben. Eine kurze Zeile wird dort nur angezeigt, während eine Überprüfung läuft oder fehlgeschlagen ist beziehungsweise sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Überprüfung

Nach einer Überprüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde, aus jeder gelesenen Quelle, etwa „13 Nachrichten um 16:11 Uhr geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Überprüfung: Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem besseren Zeitpunkt zurückgehalten wird, etwa bis zur morgendlichen Zusammenfassung, wird angezeigt, bis wann: „1 Aufgabe bis morgen um 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen. Angezeigt werden Absender, Betreff oder erste Wörter sowie die neue Aufgabe oder der Grund, warum nichts zu tun war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Überprüfung nur einen allgemeinen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem dazugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten der Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Überprüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, gelten aber nicht als neue E-Mails. Die eigenen E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden niemals gelesen oder aufgeführt. E-Mails zu Rechnungen, deiner Testphase oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen der Aufgabe auch die Unterhaltung zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, wird auch die Unterhaltung wieder angezeigt.

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nur teilweise eingegeben hast, ist er noch da, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Mit **Als erledigt markieren** gibst du an, dass die Aufgabe erledigt ist. Am Computer erscheint die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Meldung kannst du mit **Rückgängig** den Vorgang rückgängig machen. Wische die Meldung weg oder ziehe sie mit der Maus zur Seite, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du es woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine, was du anderswo gemacht hast, mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten für Arbeit oder Privat. Diese Verknüpfung wird nicht bei der Aufgabe angezeigt. Sie ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort wird nur genannt, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls gesagt.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird ausgeblendet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** erscheint eine geschlossene Aufgabe wieder. Sie erscheint auch automatisch wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, nicht aber bei deiner eigenen Antwort. Dann wird angezeigt, wann sie wiederkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird an derselben Stelle fortgesetzt, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, dem Fälligkeitsdatum und den Zahlungsdetails aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht berücksichtigt. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant ist, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den betreffenden Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** ihn zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit dem Hinweis „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** drückst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × drückst.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, gegebenenfalls die Organisation (aber nicht nur, weil jemand dort arbeitet), das Projekt, Arbeit oder Privat und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, sofern im Graph vorhanden. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail; seitdem nichts.“ Sie wird angezeigt, wenn die letzte Rückmeldung der Person schon länger zurückliegt oder unbeantwortet ist. Außerdem werden nicht verbundene Kanäle wie WhatsApp genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie erledigt wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer unauffälligen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: ein Chat, auf den du direkt antworten kannst, mit Eingabefeld, oder eine E-Mail als Thread mit **Antworten** darunter. Beim Entwurf wird das Logo des Ziels angezeigt, damit du sofort siehst, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf einer Eingabe von jemand anderem an anderer Stelle beruht, etwa auf einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird ausgeblendet, wenn ein Update den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom usw.) wird als eine Unterhaltung angezeigt, chronologisch von alt nach neu: die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten zur Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten geladen. Bei einer E-Mail wird der restliche Thread darüber und darunter eingeklappt angezeigt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung. Die Aufgabe wird wieder angezeigt.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung über die Büroklammer Dateien hinzu, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn sich die Unterhaltung in deinem Posteingang befindet, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Drücke darauf, um sie anzuzeigen. Links und Adressen werden als solche dargestellt, niemals als roher Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und darin scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird aus der Suche, dem Graph, den Antworten von Ask oder der letzten Überprüfung auf dieselbe Weise geöffnet. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail werden nur Informationen angezeigt, die nicht schon in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich (tippe darauf, um sie zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Wenn du auf den Titel tippst, öffnet sich der Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Bei einer Aufgabe mit dem Hinweis „Wartet auf“ ist deine letzte Nachricht an die betreffende Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** am Computer, über **+** auf dem Handy oder mit `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der Person und des Themas dem passenden Bereich zugeordnet. Außerdem findet sie die E-Mail, auf die sie sich bezieht, auch ältere E-Mails.

Wenn du das Formular schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien bleiben nicht erhalten. Mit **Verwerfen** in der Meldung kannst du sie entfernen.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Unternehmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die dazugehörige Nachricht an, etwa eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder sonstige Nachricht, die The Machine vorliegt. Suche nach Text oder Absender. Bei jedem Ergebnis siehst du, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto machen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und The Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: Aus einer PDF- oder Textdatei erstellt The Machine die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe anzusehen.
