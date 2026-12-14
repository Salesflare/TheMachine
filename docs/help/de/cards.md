---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, bei der du gefragt bist, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 175705e6ca77ddb6
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Thema, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du den letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Anliegen, das während deiner Abwesenheit erledigt wurde. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Dein Handy wird ebenfalls benachrichtigt.
- **Für dich**: Alles, was auf dich wartet. Aufgaben, die bis morgen fällig sind, stehen zuerst. Bei jeder steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist eine Entscheidung oder Antwort von dir nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Briefing für ein Meeting oder der Tageszusammenfassung ein Hinweis, dass du nur lesen musst und nichts zu tun ist. Mit **Erledigt** kannst du sie schließen.
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (weiter unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die schon erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal steht bei einer vorbereiteten Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, zum Beispiel, warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine dazugelernt hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Sie verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt Quellen aus, die privat bleiben.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die nur die Arbeit zusagt, zum Beispiel „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, danach Fragen aus deiner Fleet, dann Nachfassaufgaben eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Aktualität. In der Seitenleiste bleibt die Reihenfolge gleich.

Direkt nach Aufgaben, die bald fällig sind, kommen die wichtigsten. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine entscheidet anhand ihres bisherigen Wissens: wie wichtig etwas ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie nahe du den betreffenden Personen stehst und ob Warten die Sache verschlimmert oder weniger relevant macht. Du musst nichts einstellen, und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben ohne nahende Fälligkeit. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Dabei kannst du mit **Rückgängig** die Änderung rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, die du bereits selbst erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, in der steht, dass eine Datei angehängt ist, obwohl keine angehängt wurde, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer bekannten Person aussieht, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ein klarer Hinweis: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft so eine Nachricht bei der Person, deren Adresse du bereits hast, niemals bei der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie erscheint eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist später am selben Tag zum Zeitpunkt der Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt dann, auf wen sie noch wartet.

Wenn eine Aufgabe ein Ergebnis betrifft, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eintrifft, kommt sie mit **Schreib eine kurze Erinnerung** im Chat zurück. Sag im Chat Bescheid, wenn etwas anderes als erledigt gelten soll.

Bevor die Aufgabe geschlossen wird, prüft deine Machine das Ergebnis anhand der Vereinbarungen im jeweiligen Thread, etwa anhand des Preises, Textes oder Links, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt, was sie geprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe mit einem entsprechenden Hinweis zurück.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, zum Beispiel zu einer Antwort an die betreffende Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** dorthin verlinkt. So gehört zu einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gab, wird von Für dich nach **Älter** verschoben, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst kommen. Als neu gilt nur eine neue Nachricht oder eine Aktion von dir, etwa eine Chatnachricht, eine Bearbeitung oder eine Zurückstellung. Nur die Aufgabe anzusehen zählt nicht.

Dringende, bald fällige und bereits zum Senden vorgesehene Aufgaben bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, deine Versprechen und Aufgaben, die einem Ziel helfen, solange sie nicht an Bedeutung verlieren. **Alle verwerfen** markiert nach einmaliger Bestätigung alle Aufgaben unter Älter als nicht nötig. Das geht auch einzeln mit **Nicht nötig**. Mit **Rückgängig** kannst du die Aktion rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, kommt sie wieder unter Für dich.

Wenn eine Woche lang niemand eine Aufgabe berührt hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** behält sie bei und die Frage wird nicht noch einmal gestellt. Kommt eine weitere Woche lang keine Antwort, wird die Aufgabe unter Kommt später zurück eingeklappt. Die Zahl auf dem App-Symbol und in der morgendlichen Zusammenfassung zählt sie dann nicht mehr mit. Wenn du die Aufgabe öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht kommt, wird sie wieder angezeigt.

Einmal pro Woche kann ein Projekt, in dem es nichts Offenes mehr gibt und das eingeschlafen ist, eine Aufgabe mit einem konkreten nächsten Schritt bekommen. Das passiert höchstens dreimal pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und die Liste bleibt leer. Während sie etwas prüft, wacht sie auf und zeigt das an. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht es in der entsprechenden Zeile, mit **Jetzt prüfen** darunter.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art davon anzeigen. Auf Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, bringt **Alle anzeigen** dich zurück zur Gesamtansicht. Eine Benachrichtigung über deine Machine selbst, etwa über einen Teil, der ständig neu startet, gehört weder zu Arbeit noch zu Privat und ist nur unter Alle zu sehen.

Die Zeile oben in der Liste wechselt auch direkt zur anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

Die oberste Zeile der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen und sie mit **Kopieren** an beliebiger Stelle einzufügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Filter.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder die Aufgabe daraus entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** kannst du eine Aufgabe in deinen anderen Bereich verschieben. Die Quellen, die deine Machine lesen und aus denen sie senden darf, ändern sich entsprechend. Mit **Rückgängig** in der Notiz kannst du die Aufgabe zurückverschieben.

Wenn eine Aufgabe deinen anderen Bereich benötigt, um weiterzugehen, und alle Nachrichten, auf denen sie beruht, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls erscheint **Nach Arbeit verschieben**. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch dem passenden Bereich zugeordnet, sobald deine Machine ihn erkennt. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie hervorgegangen ist. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als Privat markiert hast, zählt als Privat. E-Mails für ein anderes Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa eine Nachricht deiner Familie an deine Arbeitsadresse, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zur Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe erscheint und mit wem sie geteilt wird, nicht, wohin eine Antwort gesendet wird. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, außer du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet trotzdem von der Arbeitsadresse aus, über die die E-Mail eingegangen ist, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben anstehen, kannst du mit **Durchgehen** in der Kopfzeile von Für dich alle der Reihe nach durchgehen, jeweils einen Entwurf vollständig, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit Erledigt markierst du eine Aufgabe als erledigt und gehst weiter. Mit Rückgängig kannst du das rückgängig machen. Auf dem Computer sendet Enter den angezeigten Inhalt, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Ablauf. In der Kopfzeile steht, wie lange die Aufgaben in deinem Tempo dauern, zum Beispiel „etwa 2 Min.“.

Mit **Änderungen anfragen** wird das Eingabefeld anstelle der Schaltflächen geöffnet. Strg+Enter (⌘Enter auf dem Mac) sendet deine Eingabe. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deine Nachricht. Mit Enter gehst du weiter, während der Text überarbeitet wird. Wenn der neue Entwurf fertig ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Auch eine Aufgabe, die dir eine Frage stellt, gehört zum Ablauf: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft neue Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

**Jetzt prüfen** liest sofort alle Quellen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, steht die Zeile auf dem Computer ganz oben. Sie wird nur kurz angezeigt, solange eine Prüfung läuft oder wenn sie fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was deine Machine in allen gelesenen Quellen gefunden hat, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die schon auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um die einzelnen E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum keine nötig war, zum Beispiel „Nur in CC, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn eine Prüfung nur einen vagen Grund ergeben hat, wird für einen Thread kein Grund angezeigt. Tippe auf einen Eintrag, um die Nachricht mit dem Gesprächskontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer Nachricht, die bereits in der Liste steht, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails, die an dich gesendet wurden. Deine eigenen Antworten werden als Kontext und für Versprechen gelesen, zählen aber nicht als neue E-Mails. E-Mails, die The Machine selbst an dich sendet, etwa deine morgendliche Zusammenfassung oder eine Benachrichtigung zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu deiner Abrechnung, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Wenn eine Aufgabe mit einer Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird beim Zurückstellen auch die Unterhaltung zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch die Unterhaltung als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder ihre Zurückstellung aufhebst, kommt auch die Unterhaltung zurück.

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was darin geändert werden soll. Wenn du die Eingabe unvollständig lässt, ist sie beim nächsten Öffnen noch da. Mit **Abbrechen** wird sie verworfen.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** angeboten werden. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

Mit **Als erledigt markieren** gibst du an, dass die Aufgabe erledigt ist. Auf dem Computer steht die Schaltfläche bei den anderen, wenn alles in eine Zeile passt. Auf dem Handy ist sie bei einer fertigen Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt zu sehen. Andernfalls steht sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Nachricht kannst du die Aktion mit **Rückgängig** rückgängig machen. Wische die Nachricht weg oder zieh sie mit der Maus zur Seite, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe an anderer Stelle erledigt, zum Beispiel mit einer Antwort in Gmail oder Slack oder in einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, auf den Konten des Arbeits- oder Privatbereichs. Das wird nicht bei der Aufgabe angezeigt. Es ist Teil deines [Datenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn du die Aufgabe auf andere Weise erledigen lassen möchtest, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, zum Beispiel die Zurückstellung und bis wann. Wenn deine Machine etwas nicht ändern konnte, etwa ein Fälligkeitsdatum, sagt sie das.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied oder [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in regelmäßigen Abständen zurück](recurring.md).
- **Nicht nötig**: Die Aufgabe verschwindet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, zum Beispiel „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der betreffenden Person, nicht aber bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch wenn mehrere Wochen vergangen sind.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsdetails aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, zum Beispiel eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil die betreffende Person gefragt wurde und zugesagt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem dein Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe noch einmal auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, wird an den neuen Plan angepasst. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben zeigt ein kurzer Tipp die wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem weist er darauf hin, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × tippst.

Am ersten Tag begrüßt dich deine Machine oben in Aufgaben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bei deiner Ankunft bereit ist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen die betreffende Person, bei Bedarf ihre Organisation (nicht nur, weil jemand dort arbeitet), das Projekt, Arbeit oder Privat und der Zeitpunkt des Eingangs. Tippe auf einen Namen, um die Seite dieser Person im Graph zu öffnen.

Wenn im Graph ein Foto oder Logo vorhanden ist, wird es neben einem Namen und einer Organisation angezeigt. Andernfalls erscheinen die Initialen. Ein Logo, das in kleiner Größe nicht lesbar wäre, zum Beispiel weiße Schrift auf transparentem Hintergrund oder ein breites Wortzeichen, wird ebenfalls durch den Anfangsbuchstaben ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail; seitdem nichts.“ Sie erscheint, wenn die letzte Nachricht von der Person schon länger zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt etwas zu vermuten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, zum Beispiel „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile die Nachricht, aus der er entstanden ist, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Beim Entwurf ist das Logo des Empfängerdienstes zu sehen. So erkennst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einem Beitrag an anderer Stelle beruht, etwa auf dem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basiert auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie verschwindet, sobald eine Aktualisierung diesen Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, von der ältesten Nachricht an: die Nachrichten vor der Nachricht, auf die sich die Aufgabe bezieht, und die darauf folgenden Antworten. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Nachrichten, auf die sich die Aufgabe bezieht, sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Scrollen nach oben lädst du ältere Nachrichten. Bei einer E-Mail ist der Rest des Threads darüber und darunter eingeklappt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Nachricht und kehrst zur Aufgabe zurück.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung Dateien über die Büroklammer hinzu, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail sind ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nicht als roher `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) findest du Informationen zu langen Unterhaltungstiteln, Absendernamen und breiten Tabellen.

Nachrichten lassen sich in der Suche, im Graph, in den Antworten von Ask und unter der letzten Prüfung auf dieselbe Weise öffnen. Sie sind mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

**In Gmail öffnen** im Menü **⋮** oben rechts öffnet die E-Mail in dem Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht schon in der Kopfzeile zu sehen sind, etwa vollständige CC-Adressen, BCC oder eine abweichende Antwortadresse. Wenn es nichts hinzuzufügen gibt, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads geschrieben wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich (tippe darauf, um sie zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Eine Aufgabe mit „Wartet auf“ verlinkt deine letzte Nachricht an die betreffende Person, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (auf dem Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe zu allem Möglichen hinzufügen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Die E-Mail, auf die sich die Aufgabe bezieht, wird ebenfalls gefunden, auch wenn sie älter ist.

Wenn du den Vorgang vor dem Hinzufügen schließt, bleiben dein Text und deine Auswahl beim nächsten Öffnen erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, zum Beispiel „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Das Kalendersymbol bietet Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in regelmäßigen Abständen zurück. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, auf die sich die Aufgabe bezieht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, auf die The Machine Zugriff hat. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Bis zu 5 Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, während sie daran arbeitet. Dateien allein genügen: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe anzusehen.
