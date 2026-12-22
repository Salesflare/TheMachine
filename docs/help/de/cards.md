---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich betrifft, bereit für dein Okay. Das bedeuten die einzelnen Teile einer Aufgabe.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: f3b5cfc4d924279c
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich betrifft. Pro Sache gibt es eine Aufgabe, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, landet normalerweise nicht auf deiner Liste.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben siehst du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem, das während deiner Abwesenheit erledigt wurde. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Auch dein Handy zeigt ihn an.
- **Für dich**: Alles, worauf du wartest. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit. Mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (du musst erst entscheiden oder antworten. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Briefing für ein Meeting oder der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts weiter zu tun ist. Mit **Erledigt** wird sie ausgeblendet.
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben, auf die du nicht auf **Noch nötig?** geantwortet hast (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neueste zuerst, mit dem Zeitpunkt, zu dem sie abgeschlossen wurden, etwa „Vor 5 Minuten erledigt“. Aufgaben, die wahrscheinlich schon erledigt sind, sind mit **Sieht erledigt aus** gekennzeichnet.

Manchmal enthält eine vorbereitete Aufgabe einen kurzen Hinweis zu einer Entscheidung deiner Machine, zum Beispiel warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die vorherige Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Deine Machine verwendet Quellen aus dem jeweiligen Bereich der Aufgabe und lässt private Quellen außen vor.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn deine Antwort noch überprüft werden muss, steht in der Aufgabe „Gesendet. Prüfe, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. Im Hinweis nach dem Senden steht warum. **Öffnen** bringt dich zur Aufgabe. Über die Suche findest du sie nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und dann der Rest. In jeder Gruppe stehen die neuesten Aufgaben zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest nach Neuigkeit sortiert. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die bald nicht mehr relevant sind, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ein Versprechen, das du gegeben hast, eine Frist in dieser Woche, wie nah du den Personen stehst und ob sich die Lage durch Warten verschlechtert oder etwas an Relevanz verliert. Du musst nichts einstellen, und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, bringt **Wieder öffnen** sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei erwähnt wird, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht das klar in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nicht bei der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der jeweilige Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der nächste Prüfzeitpunkt sie zurückbringt. Wenn du nur auf die Antwort warten möchtest, bitte im Chat der Aufgabe um keine Erinnerung.

Eine Aufgabe, die auf ein bestimmtes Datum wartet, steht unter **Kommt später zurück** und zeigt an, wann sie wieder erscheint. Hat deine Machine eine Prüfung versprochen, führt sie diese dann durch und zeigt dir das Ergebnis. Mehr dazu unter [Zurückstellen](snooze.md).

Das Gleiche gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, bei einer späteren Frist noch am Fälligkeitstag oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt an, auf wen sie noch wartet, und ihre Schaltfläche lautet **Erinnerung verfassen**. Damit kannst du einen kurzen Entwurf prüfen und senden. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, um selbst eine Erinnerung zu schreiben. Sobald sie gesendet wurde, kehrt die Aufgabe zu **Wartet auf andere** zurück und bleibt dort bis zur nächsten Prüfung. Wenn du mit deiner Antwort am Zug warst, kann die Aufgabe zu **Erledigt** wechseln, sobald die Antwort sie klärt. Eine Antwort, die nur verspricht, die Arbeit zu erledigen, lässt sie offen.

Wenn eine Aufgabe ein Ergebnis betrifft, das jemand anders liefern soll, zum Beispiel einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingegangen ist, kommt sie mit **Erinnerung verfassen** zurück. Was als erledigt gilt, kannst du im Chat ändern.

Vor dem Schließen vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, etwa dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa einer Antwort an die betreffende Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere Aufgabe. So führt eine Antwort nur zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, sobald es Zeit ist, nachzufassen. Wenn das Ergebnis dort erscheint und noch nicht angezeigt wurde, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nie etwas.

Wenn das Ergebnis noch nicht auf der Seite steht und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Link zur Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wird von Für dich nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit neue Aufgaben zuerst. Als nichts Neues gilt, wenn weder eine neue Nachricht eingegangen ist noch du etwas an der Aufgabe gemacht hast, etwa eine Chatnachricht geschrieben, sie bearbeitet oder zurückgestellt hast. Nur die Aufgabe anzusehen zählt nicht.

Dringende oder bald fällige Aufgaben und Aufgaben, bei denen etwas gesendet wurde, bleiben unter Für dich. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlechtern, Aufgaben, für die du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, außer wenn sie bald nicht mehr relevant sind. Mit **Alle verwerfen** kannst du nach einmaligem Bestätigen alle Aufgaben unter Älter als nicht nötig markieren. Das geht auch einzeln mit **Nicht nötig**. Mit **Rückgängig** kannst du die Aktion rückgängig machen. Wenn es bei einer Aufgabe etwas Neues gibt, kommt sie zurück zu Für dich.

Wenn sich seit einer Woche niemand um eine Aufgabe gekümmert hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. **Behalten** lässt sie offen und die Frage erscheint nie wieder. Wenn du innerhalb einer weiteren Woche nicht antwortest, wird die Aufgabe unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Einmal pro Woche kann für ein ruhiges Projekt ohne offene Aufgaben eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden, höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn dich nichts betrifft, macht deine Machine bei einer leeren Liste ein Nickerchen. Während einer Prüfung wacht sie auf und teilt dir das mit. Wenn eine Prüfung fehlgeschlagen oder überfällig ist, steht das in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur einen Bereich anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur vollständigen Liste. Eine Meldung zu deiner Machine selbst, zum Beispiel wenn ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und erscheint nur unter Alle.

Mit der Zeile oben in der Liste wechselst du auch direkt zum anderen Bereich: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin gezählten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung erscheint.

Wenn dort mehr als drei zusätzliche Einträge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder Gerade erledigt, werden sie zu einer Zeile mit ihren Namen eingeklappt. Was dich am meisten betrifft, steht zuerst. Tippe auf einen Namen, um den Eintrag zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu sehen, auch die, deren Name nicht in die Zeile passt. Bei drei oder weniger Einträgen werden sie einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du bei **Projekt** das Projekt ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** kannst du mit **Bereich** eine Aufgabe in deinen anderen Bereich verschieben. Welche Inhalte sie lesen und wohin sie senden darf, wird ebenfalls geändert. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich benötigt, um fortzufahren, und alle zugehörigen Nachrichten dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Die Aufgabe wird erst verschoben, wenn du darauf tippst. Eine Aufgabe, die du selbst hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, zählt als privat. E-Mails zu einem anderen deiner Unternehmen werden den Aufgaben dieses Unternehmens zugeordnet. Bei einer Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist sie von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, wird von Anfang an als Arbeit eingeordnet.

Eine Aufgabe, die du verschoben oder selbst erstellt hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat legt fest, wo die Aufgabe angezeigt und mit wem sie geteilt wird, nicht wohin sie antwortet. Eine Antwort wird immer dort gesendet, wo sich die Unterhaltung befindet, auch nach dem Verschieben, sofern du nichts anderes auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail geschickt wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, kannst du mit **Durchgehen** in der Kopfzeile von Für dich nacheinander alle Aufgaben durchgehen, jeweils in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, zusammen mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du Zurückstellen und Nicht nötig unter **⋯**.

Mit Erledigt und Nicht nötig wird die Aufgabe geschlossen und die nächste angezeigt. Du kannst das mit Rückgängig rückgängig machen. Am Computer startet `O` die Aufgabe. Mit Enter sendest du den angezeigten Inhalt, mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `N` markierst du sie als nicht nötig, mit `→` überspringst du sie, mit `←` gehst du zu einer übersprungenen Aufgabe zurück, mit `Z` machst du etwas rückgängig und mit Esc hältst du an. Bei jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt an, wie lange die Aufgaben in deinem Tempo dauern, etwa „2 Min.“ Nichts wird gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Feld geöffnet. Mit Strg+Enter (⌘Enter auf dem Mac) sendest du deine Eingabe. Esc bringt dich zurück zur Aufgabe. Sie zeigt dann **Wird umgeschrieben…** mit deinen Worten. Enter zeigt die nächste Aufgabe an, während der Entwurf überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Feld eine Änderung vorgeschlagen wird, tippe darauf, um sie direkt anzufragen.

Auch eine Aufgabe, die dir eine Frage stellt, wird in den Durchgang aufgenommen: Mit **Antworten** kannst du antworten. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle paar Minuten jede Quelle, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sobald 40 Nachrichten warten oder die älteste Nachricht einer Person 15 Minuten gewartet hat, prüft deine Machine die eingegangenen Nachrichten. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung gelesen, innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 Uhr gemeinsam geprüft. So sind deine Aufgaben vor der morgendlichen Zusammenfassung bereit. Unter Verbindungen steht bei Prüfungen „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, schreibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie zusammen mit **Details** zu sehen. Darüber werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam. Außerdem gibt es **Jetzt prüfen**.

Dort steht auch, wann eine Prüfung läuft, fehlgeschlagen oder überfällig ist. Tippe erneut darauf, um die Details zu schließen, auch während eine Prüfung läuft. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile mit den Ergebnissen aus allen gelesenen Quellen, etwa „13 Nachrichten um 16:11 Uhr geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 Uhr zurückgestellt“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung samt Symbol der Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Worte und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht schon fest“. Wenn eine Prüfung nur einen unklaren Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn samt Kontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, zum Beispiel (3), gibt an, wie viele neue Nachrichten der Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgeführten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Rechnungen, deiner Testphase oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe stehen zuerst der Gruppentyp, ihr Name und ihre Größe, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe erledigst. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nicht zurückgestellt.

Unter **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe nicht abschickst, bleibt sie für später erhalten. Mit **Abbrechen** wird sie verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz. Der aktuelle Entwurf bleibt abgeblendet und so sichtbar, wie du ihn verlassen hast. Das Feld wird geschlossen und deine Anfrage erscheint unter **Deine Änderung wird umgesetzt …** (bei einer Nachricht aus dem Chat der Aufgabe unter **Bin dran…**, auch wenn es eine Frage ist). Sobald der neue Entwurf bereit ist, erscheint wieder **Senden**. Der neue Entwurf ersetzt den alten. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Bei einem vorbereiteten Entwurf kann darunter **Anderer Ansatz** stehen. Öffne den Eintrag, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort von der Liste entfernt. In der Benachrichtigung kannst du die Aktion mit **Rückgängig** rückgängig machen. Wische die Benachrichtigung weg oder zieh sie mit der Maus aus dem Fenster, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du etwas an anderer Stelle erledigt, etwa auf eine E-Mail in Gmail oder Slack geantwortet oder an einem Meeting teilgenommen? Bis zu einem Tag nach **Als erledigt markieren** verknüpft deine Machine deine Aktivität an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des Arbeits- oder Privatbereichs der Aufgabe. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat** der Aufgabe. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Kümmere dich darum**: Übergib das gesamte Ergebnis, nicht nur diesen Schritt. Das Fenster wird über der Aufgabe geöffnet. Beschreibe, woran der Erfolg erkennbar ist, wie lange es dauern soll und welche Grenzen gelten. Deine Machine plant, bereitet Aufgaben vor und fasst nach, bis das Ziel erreicht ist oder du den Vorgang beendest. Du bestätigst weiterhin jedes Senden. Mehr dazu unter [Ziele](dashboard.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst im Chat auch danach fragen, etwa „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie erscheint auch automatisch wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsangaben aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder hinterlegter Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail die Zahlung bestätigt, etwa eine Bestätigung des Absenders über den Zahlungseingang, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant ist, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Bevor eine Nachricht oder Übergabe für eine Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den betreffenden Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten hat und die andere Person zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Versand an: „Nicht gesendet: Neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Eine Antwort, die du über **Lesen** sendest, zählt für dieselbe Aufgabe. Tippe erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wird, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird erklärt, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp verschwindet dauerhaft, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben auf der Seite „Aufgaben“ eine Nachricht. Sie nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen ihr Status, das Fälligkeitsdatum, der Wiederholungsrhythmus, die betreffende Person, gegebenenfalls die Organisation (aber nicht nur, weil jemand dort arbeitet), das Projekt, der Bereich Privat, wenn alle Aufgaben angezeigt werden, und der Eingangszeitpunkt. Tippe auf einen Namen, um die zugehörige Seite im Graph zu öffnen.

Unter **Details** stehen, dass du die Aufgabe selbst hinzugefügt hast, ihr Bereich und der vollständige Wiederholungsrhythmus. Während The Machine noch daran arbeitet, etwa mit „Wird vorbereitet…“ oder „3 Nachfassnachrichten werden geschrieben…“, pulsiert neben dem Text ein kleiner Punkt. Wenn dein Gerät weniger Bewegung verwendet, bleibt er still.

Bei längeren Zusammenfassungen oder Entwürfen werden die ersten Zeilen angezeigt und mit „…“ abgeschlossen. Mit **Mehr anzeigen** öffnest du den Rest.

Wenn im Graph ein Foto oder Logo für eine Person oder Organisation hinterlegt ist, wird es angezeigt. Andernfalls erscheinen die Initialen. Bei einem Logo, das in der kleinen Darstellung schwer lesbar wäre, etwa weiß auf transparentem Hintergrund oder ein breites Wortlogo, werden ebenfalls die Initialen angezeigt.

Manchmal steht in einer dezenten Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Kontakt mit der Person schon länger zurückliegt oder unbeantwortet ist. Außerdem werden nicht verbundene Kanäle genannt, zum Beispiel WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel nennt die anstehende Aufgabe und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen. Bei einem Chat kannst du direkt im Chat antworten. Das Eingabefeld wird angezeigt. Bei einer E-Mail wird der Thread mit **Antworten** darunter geöffnet. Beim Entwurf zeigt das Logo, wohin er gesendet wird. So siehst du sofort, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf einer Eingabe an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung dargestellt, vom ältesten zum neuesten Beitrag: zuerst die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Die Nachrichten zur Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten geladen. Bei einer E-Mail ist der übrige Thread darüber und darunter eingeklappt. **Zurück zur Aufgabe** im Menü **⋮**, gekennzeichnet durch einen Zurück-Pfeil, schließt die Unterhaltung und zeigt wieder die Aufgabe.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du über die Büroklammer Dateien anhängen, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung im Posteingang liegt, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als solche angezeigt, nicht als unformatierter Text wie `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während die Bilder noch geladen werden.

Mehr zu langen Unterhaltungstiteln, Absendernamen und breiten Tabellen findest du unter [Posteingang](inbox.md#open-and-reply).

Eine Nachricht wird auf dieselbe Weise geöffnet, wenn du sie über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung aufrufst. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Auf Android öffnet sie sich in der Gmail-App, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht bereits in ihrer Kopfzeile zu sehen sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, wird dort nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die entsprechende Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe (tippe auf einen Eintrag, um ihn zu ändern), Wiederholungsrhythmus, Eingangszeitpunkt, wer die Aufgabe hinzugefügt hat, deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Werte in eigenen Codefeldern haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren wird nur der Wert in die Zwischenablage eingefügt, einschließlich Zeilenumbrüchen.

Eine Aufgabe mit „Wartet auf“ verknüpft deine letzte Nachricht an die betreffende Person, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Aufgabe selbst erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe zu allem Möglichen erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der betreffenden Person und des Themas dem passenden Bereich zugeordnet. Deine Machine findet auch die E-Mail, auf die sie sich bezieht, selbst wenn diese schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** im Nachrichtenfenster werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst auch deine eigene Sprache verwenden. Über das Kalendersymbol findest du schnelle Auswahlmöglichkeiten und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe erscheint regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die deine Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du über die Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu fünf Dateien möglich. Mehr dazu unter [Dateien hinzufügen](card-chat.md#add-files). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Du kannst auch nur Dateien hinzufügen. The Machine erstellt daraus eine Aufgabe, zum Beispiel aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
