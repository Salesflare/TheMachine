---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 118b39b7c0a34f3d
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Thema, unabhängig davon, wie viele Nachrichten dazugehören.

Ein Chat, auf den du schon geantwortet hast, ein Support-Gespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wird angezeigt, wenn ein letzter Schritt, den du bestätigt hast, wie ein Formular oder ein Vorgang, in deiner Abwesenheit abgeschlossen wurde. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Dein Handy meldet es dir ebenfalls.
- **Für dich**: Alles, was auf dich wartet, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit und wird mit **Ausführen** oder **Senden** umgesetzt), **Braucht dich** (zuerst ist deine Entscheidung oder Antwort nötig; wenn die Arbeit ohne etwas nicht weitergehen oder genutzt werden kann, das nur du hast, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts tun brauchst (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, bei denen es seit einer Woche nichts Neues gab (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Weitere Informationen findest du unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits abgeschlossen zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal steht in einer vorbereiteten Aufgabe ein kurzer Hinweis zu einer Entscheidung deiner Machine, zum Beispiel, warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine daraus gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Es werden Quellen aus dem jeweiligen Bereich der Aufgabe verwendet. Als privat markierte Quellen bleiben außen vor.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die die Arbeit nur verspricht, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Über **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, dann Fragen aus deiner Fleet, dann Nachfassnachrichten eines Boards und schließlich alles andere. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und auch dann, wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge bei.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten Aufgaben. Aufgaben, die bald nicht mehr relevant sind, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du etwas versprochen hast, ob es diese Woche eine Frist gibt, wie nah du den beteiligten Personen stehst und ob Warten die Lage verschlimmert oder etwas weniger relevant macht. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine ein Zeichen dafür gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, bringt **Wieder öffnen** sie zurück auf deine Liste und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass etwas erledigt ist, wird die Aufgabe nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine deine gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die einen Anhang erwähnt, obwohl keiner vorhanden ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ein eindeutiger Hinweis: „Das ist nicht Sam Lee.“ Die Person wird anhand ihrer tatsächlichen Adresse und nie anhand des verwendeten Namens angezeigt. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der betreffende Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder hervorholt.

Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer später am selben Tag liegenden Frist genau dann oder am nächsten Morgen, wenn die Frist bereits abgelaufen ist. Sie nennt, auf wen sie noch wartet, und die Schaltfläche lautet **Erinnerung verfassen**. Damit kannst du einen kurzen Entwurf prüfen und senden. Die vorherige Zusammenfassung steht unter **Details**.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** den Punkt **Fertig, wenn**. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eintrifft, kommt sie mit **Erinnerung verfassen** zurück. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im dazugehörigen Thread vereinbart wurde, etwa dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und nennt, was sie geprüft hat. Gibt es Abweichungen, wurde deine Zustimmung übersprungen oder ist dein eigener Teil eines Tauschs noch offen, kommt die Aufgabe mit einem entsprechenden Hinweis zurück.

Wenn die Antwort bereits in einer anderen Aufgabe steht, zum Beispiel als Antwort an die betreffende Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** darauf verwiesen. So führt eine Antwort zu genau einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, zum Beispiel ein Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, sobald es Zeit ist, nachzufassen. Wenn das Ergebnis dort steht und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur so, wie es auch Besucher tun würden, und sendet nichts.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, bei der es eine Woche lang nichts Neues gab, wird von Für dich nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben zuerst. Als neu gilt eine Nachricht zur Aufgabe oder eine Aktion von dir, etwa eine Chatnachricht, eine Änderung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende und bald fällige Aufgaben sowie Aufgaben, bei denen eine Nachricht unterwegs ist, bleiben unter Für dich. Dasselbe gilt für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben mit deinem Versprechen und Aufgaben, die ein Ziel voranbringen, sofern sie nicht bald irrelevant werden. Mit **Alle verwerfen** markierst du nach einer Bestätigung alle Aufgaben unter Älter als nicht nötig. Mit **Nicht nötig** geht das einzeln. **Rückgängig** macht die Aktion rückgängig. Gibt es bei einer Aufgabe etwas Neues, kommt sie wieder unter Für dich.

Bei einer Aufgabe, die eine Woche lang niemand angefasst hat, fragt deine Machine einmal **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. **Behalten** lässt sie offen. Danach fragt deine Machine nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, etwas bearbeitest, sie zurückstellst oder eine neue Nachricht eingeht, kommt sie wieder zurück.

Einmal pro Woche kann für ein Projekt, bei dem nichts mehr offen ist und das still geworden ist, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden, höchstens drei pro Woche. Weitere Informationen findest du unter [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und deine Liste bleibt leer. Während sie etwas prüft, wird sie wach und teilt dir das mit. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht es in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur Aufgaben einer Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Ein Hinweis zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Wenn **Nur privat** angezeigt wird, tippe auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen deine letzte morgendliche oder abendliche Zusammenfassung und die darin gezählten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Über **Kopieren** kannst du sie an anderer Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn dort mehr als drei zusätzliche Hinweise zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder Gerade erledigt, werden sie zu einer Zeile mit ihren Namen zusammengefasst. Was dich am meisten braucht, steht zuerst. Tippe auf einen Namen, um den jeweiligen Hinweis zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu öffnen, auch die, deren Name nicht mehr in die Zeile passt. Drei oder weniger Hinweise werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie zusammengefasst.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und noch offen ist, für Arbeit und Privat oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Weitere Informationen findest du unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Die Quellen, aus denen sie lesen und an die sie senden darf, werden mit verschoben. **Rückgängig** in der Benachrichtigung verschiebt sie zurück.

Wenn eine Aufgabe den Wechsel in deinen anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, aus denen sie entstanden ist, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein geschäftliches Postfach, das du als Privat gekennzeichnet hast, zählt als Privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine geschäftliche Adresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundennachricht auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nicht, wohin die Antwort geht. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, sofern du nichts anderes auswählst.

Eine solche private Aufgabe antwortet weiterhin von der geschäftlichen Adresse aus, an die die E-Mail gesendet wurde. Sie wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben warten, kannst du sie über **Durchgehen** in der Kopfzeile von Für dich nacheinander in der Reihenfolge der Liste bearbeiten. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf einem Handy findest du Zurückstellen und Nicht nötig unter **⋯**.

Mit Erledigt und Nicht nötig wird die Aufgabe geschlossen und die nächste angezeigt. Du kannst die Aktion rückgängig machen. Am Computer startet `O` die Aufgabe. Mit der Eingabetaste sendest du, was auf dem Bildschirm steht, mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `N` markierst du sie als nicht nötig, mit `→` überspringst du sie, mit `←` kehrst du zu einer übersprungenen Aufgabe zurück, mit `Z` machst du die letzte Aktion rückgängig und mit Esc beendest du den Vorgang. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt, wie lange die Aufgaben bei deinem Tempo dauern, etwa „2 Min.“. Nichts wird gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Mit Strg+Eingabe (⌘Eingabe auf dem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** zusammen mit deinem Text. Mit der Eingabetaste geht es weiter, während der Text überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufordern.

Auch eine Aufgabe mit einer Frage an dich ist Teil des Durchgangs: Mit **Antworten** gibst du deine Antwort. Aufgaben, die noch vorbereitet werden, kommen hinzu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, tagsüber und nachts. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**. An dieser Stelle wird auch angezeigt, wann eine Prüfung läuft, fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde. Angezeigt werden alle gelesenen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem passenden Zeitpunkt zurückgehalten wird, etwa bis zur morgendlichen Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Prüfung nur einen vagen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), zeigt, wie viele neue Nachrichten in diesem Chat sind. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. Die eigenen E-Mails von The Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Probezeit oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben steht **Zurückstellen**. Weitere Informationen findest du unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe stehen zuerst ein Hinweis, der Name und die Gruppengröße, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Kanal steht der Kanal unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung beim Zurückstellen ebenfalls zurückgestellt. Wenn die letzte offene Aufgabe erledigt ist, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt auch die Unterhaltung zurück.

Mit **Änderungen anfragen** gibst du an, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereitsteht, was daran geändert werden soll. Wenn du den Text nur teilweise eingibst und zurückkommst, ist er noch da. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz. Der aktuelle Entwurf bleibt sichtbar, verblasst und geöffnet, so wie du ihn zurückgelassen hast. Unter **Deine Änderung wird umgesetzt …** steht, was du angefragt hast. Sobald der neue Entwurf bereit ist, erscheint wieder **Senden**. Der neue Entwurf ersetzt den alten. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einem kurzen Hinweis erhalten.

Zu einem vorbereiteten Entwurf kann darunter **Anderer Ansatz** angeboten werden. Öffne es, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

Mit **Als erledigt markieren** gibst du an, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage an dich direkt sichtbar. Sonst findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste und in der Benachrichtigung erscheint **Rückgängig**. Wische die Benachrichtigung weg oder ziehe sie mit der Maus weg, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die beteiligten Personen oder ein Meeting, an dem du mit ihnen teilgenommen hast, in den Konten des Arbeits- oder Privatbereichs. Die Verknüpfung wird nicht in der Aufgabe angezeigt. Sie ist Teil deines [Wissen-Exports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn du die Aufgabe auf andere Weise erledigen lassen möchtest, sag es im **Chat**. In der Antwort steht nur, was sich geändert hat, etwa eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied oder an [Claude Code oder Codex](hand-to-agent.md), oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in einem bestimmten Rhythmus zurück](recurring.md).
- **Nicht nötig**: Die Aufgabe verschwindet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel: „Benenne sie in … um.“ Dein Titel bleibt erhalten.

Mit **Wieder öffnen** kommt eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues geschieht, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsdaten aus der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder hinterlegter Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie einliest. Wenn eine spätere Nachricht zeigt, dass die Sache bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Wenn jemand anderes nach dem Erstellen deines Entwurfs in dieselbe Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke noch einmal auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel eine Feier an einem anderen Ort stattfindet oder eine Buchung storniert wird, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ und der Grund. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp erklärt, wie du **Änderungen anfragen** und **Nicht nötig** verwendest und dass nichts gesendet wird, bevor du **Senden** drückst. Der Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × drückst.

Am ersten Tag begrüßt dich deine Machine oben auf der Seite Aufgaben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen und ist bereit, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, gegebenenfalls die Organisation (nicht allein deshalb, weil jemand dort arbeitet), das Projekt, Arbeit oder Privat und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die entsprechende Seite im Graph zu öffnen.

Wenn im Graph ein Foto oder Logo vorhanden ist, wird es neben einem Namen oder einer Organisation angezeigt. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht gut zu erkennen wäre, zum Beispiel weiße Schrift auf transparentem Hintergrund oder ein breiter Schriftzug, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blasseren Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Der Entwurf zeigt das Logo des Ziels. So siehst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht es in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Verknüpfung verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, beginnend mit den ältesten Nachrichten: zuerst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten zur Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert und geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei einer E-Mail sind die übrigen Nachrichten des Threads darüber und darunter eingeklappt. **Zurück zur Aufgabe**, im Menü **⋮** mit einem Zurück-Pfeil markiert, schließt die Unterhaltung und zeigt wieder die Aufgabe.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung Dateien über die Büroklammer hinzu, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Weitere Informationen findest du unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Über die Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Drücke darauf, um sie anzuzeigen. Links und Adressen werden als Links angezeigt, nicht als unformatierter Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und darin scrollen, während die Bilder noch geladen werden.

Weitere Informationen zu langen Unterhaltungstiteln, Absendernamen und breiten Tabellen findest du unter [Posteingang](inbox.md#open-and-reply).

Eine Nachricht wird auch aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, bei dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht in ihrem Kopfzeilenbereich auftauchen, etwa vollständige cc-Adressen, bcc oder eine abweichende Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe (tippe darauf, um sie zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) erstellst du eine Aufgabe zu einem beliebigen Thema. Beim Erstellen wird nichts gesendet. Wenn du nicht **Arbeit** oder **Privat** auswählst, wird sie anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Sie findet auch die E-Mail, auf die sie sich bezieht, selbst wenn diese schon älter ist.

Wenn du das Formular schließt, bevor du die Aufgabe hinzugefügt hast, bleiben dein Text und deine Auswahl für deinen nächsten Besuch erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Benachrichtigung werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Über das Kalendersymbol findest du Schnellzugriffe und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in einem bestimmten Rhythmus zurück. Weitere Informationen findest du unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, etwa eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der danebenstehenden Kamera ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt aus einer PDF- oder Textdatei eine Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
