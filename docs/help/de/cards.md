---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was deine Aufmerksamkeit braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 22988daf81ab94ec
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas deine Aufmerksamkeit braucht. Pro Anliegen eine Aufgabe, ganz gleich, wie viele Nachrichten dazugehören.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben steht ein letzter Schritt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, der während deiner Abwesenheit abgeschlossen wurde. Er bleibt höchstens einen Tag stehen, bis du auf **Verstanden** tippst. Auch dein Handy erhält eine Benachrichtigung.
- **Für dich**: Alles, was auf dich wartet, zuerst mit Fälligkeit bis morgen. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Aufgaben, zu denen es seit einer Woche nichts Neues gibt, sind eingeklappt (siehe unten).
- **Wartet auf andere**: Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt, sind eingeklappt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden erscheint eine kurze Nachricht dazu, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gingen, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach folgen die übrigen, neueste zuerst. Die Seitenleiste zeigt dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, etwa „PR #3451 zusammengeführt“, aber die Aufgabe noch nicht geschlossen wurde. Mit **Wieder öffnen** kommt sie zurück in deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht den Hinweis enthält, wird die Aufgabe nach einem Tag automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie bereits selbst erledigt hast, etwa mit einer Antwort in Gmail oder Slack. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur so aussieht, als gehöre sie jemandem, den du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe klar darauf hin: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nie bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht unter **Wartet auf:** der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, wenn diese noch heute ist, oder am Morgen nach Ablauf der Frist. Sie zeigt an, auf wen sie noch wartet.

Geht es bei einer Aufgabe um ein Ergebnis, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, steht es unter **Details** als **Fertig, wenn**. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eintrifft, kommt sie mit **Schreib eine kurze Erinnerung** in ihrem Chat zurück. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor sie geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im Thread vereinbart wurde, etwa dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und teilt dir mit, was sie geprüft hat. Wenn etwas abweicht, sie dein Okay übergangen haben oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn ihre Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an sie, wird stattdessen die wartende Aufgabe geschlossen. Sie verweist mit **Rückgängig** auf die andere Aufgabe, damit eine Antwort nur eine Aufgabe ergibt.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufassen. Wenn es dort steht und noch nicht auf der Seite war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Sie liest die Seite nur wie jeder andere Besucher und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht abgelaufen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück, mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wandert von „Für dich“ nach **Älter**, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst kommen. Nichts Neues bedeutet: keine neue Nachricht dazu und nichts, was du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Nachricht bleiben unter „Für dich“. Mit **Alle verwerfen** kannst du alle Aufgaben unter „Älter“ nach einmaliger Bestätigung als nicht nötig markieren. **Nicht nötig** erledigt das einzeln, jeweils mit **Rückgängig**. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu „Für dich“.

Wenn eine Woche lang niemand eine Aufgabe angefasst hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen, mit **Rückgängig**. Mit **Behalten** bleibt sie bestehen und fragt nie wieder nach. Wenn du eine weitere Woche lang nicht antwortest, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Einmal pro Woche kann es für ein Projekt, zu dem es ruhig geworden ist und bei dem nichts offen ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Das passiert höchstens dreimal pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und deine Liste bleibt leer. Während sie prüft, wird sie aktiv und zeigt dir das an. Wenn eine Prüfung fehlgeschlagen oder überfällig ist, steht es in der Statuszeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, bringt dich **Alle anzeigen** wieder zur Gesamtansicht. Eine Warnung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter „Alle“ angezeigt.

Die Zeile oben in der Liste führt auch direkt zur jeweils anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

Die oberste Zeile der Liste zeigt den Titel deiner letzten morgendlichen oder abendlichen Zusammenfassung und was sie gezählt hat, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf all deinen Geräten sichtbar, bis die nächste Zusammenfassung erscheint.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es über **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** kannst du eine Aufgabe über **Bereich** in deinen anderen Bereich verschieben. Der Bereich bestimmt, worauf sie zugreifen und von wo aus sie Nachrichten senden darf. Mit **Rückgängig** in der Nachricht verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzumachen, und alle Nachrichten, auf denen sie beruht, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Die Aufgabe wird erst verschoben, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als Privat gekennzeichnet hast, zählt als privat. E-Mails an eine andere deiner Firmen werden den Aufgaben dieser Firma zugeordnet. Eine Aufgabe über dein Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa ein Kunde über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitsangelegenheit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder erstellt hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat entscheidet, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer an den Ort, an dem die Unterhaltung stattfindet, auch nach dem Verschieben, sofern du nichts anderes auswählst.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail geschickt wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ Schritt für Schritt durch sie gehen, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, zusammen mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ wird die Aufgabe als erledigt markiert und du gehst zur nächsten, mit „Rückgängig“. Auf einem Computer sendet die Eingabetaste, was auf dem Bildschirm steht, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Ablauf. In der Kopfzeile steht, wie lange es in deinem Tempo ungefähr dauert, etwa „ca. 2 Min.“

Mit **Änderungen anfragen** erscheint ein Eingabefeld anstelle der Schaltflächen. Strg+Eingabetaste (⌘Enter auf dem Mac) sendet deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann mit deinen Worten **Wird umgeschrieben…** an. Mit der Eingabetaste gehst du weiter, während der Text überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Eine Aufgabe, bei der eine Frage an dich gestellt wird, ist ebenfalls dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 Uhr gemeinsam geprüft. So sind deine Aufgaben vor der morgendlichen Zusammenfassung bereit. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht da warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Statuszeile deiner Machine, um sie mit **Details** zu öffnen. Damit gelangst du zu den Prüfungen unter „Verbindungen“. Wenn Aufgaben offen sind, findest du die Option oben auf dem Computer. Eine kurze Statuszeile wird nur angezeigt, während eine Prüfung läuft oder wenn eine fehlgeschlagen oder überfällig ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare halten sich an ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was in allen gelesenen Quellen gefunden wurde, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem passenden Zeitpunkt warten soll, etwa bis zur morgendlichen Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol ihrer Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Worte sowie die neue Aufgabe oder den Grund, warum keine nötig war, etwa „Nur in cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Prüfung nur einen vagen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe darauf, um die Nachricht und den Gesprächsverlauf zu lesen.

Angezeigt werden die ersten 10 Einträge. Über einen Tipp darunter siehst du die übrigen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, erscheint nur einmal. Die Zeile bleibt nach der Prüfung 12 Stunden sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Korrektur, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnungen, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt wird oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe nicht abschickst, bleibt sie erhalten, wenn du zurückkommst. Mit **Abbrechen** wird sie verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage an dich sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Nachricht kannst du **Rückgängig** wählen. Wische die Nachricht weg oder zieh sie mit der Maus aus der Liste, um sie sofort zu schließen. Die Änderung bleibt bestehen.

Hast du es anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine, was du anderswo getan hast, mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die Beteiligten oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten des zugehörigen Arbeits- oder Privatbereichs. Das wird nicht bei der Aufgabe angezeigt. Es gehört zu deinem [Wissensexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn etwas anders erledigt werden soll, sag es im **Chat** der Aufgabe. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, sagt sie dir das.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied oder [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** kommt eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, nicht aber bei deiner eigenen Antwort. Die Aufgabe zeigt dann an, wann sie zurückgekommen ist, und wird wie eine neue sortiert. Der Chat wird an der Stelle fortgesetzt, an der er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsdetails aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einer bestimmten Zeit wichtig war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder eine Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den Beteiligten, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand anderes im selben Gespräch geschrieben hat, nachdem dein Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe erneut auf **Senden**, um den Entwurf unverändert abzuschicken.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit dem Hinweis „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Er weist auch darauf hin, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf vorbereitet, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, gegebenenfalls die Organisation, aber nur, wenn sie relevant ist, außerdem das Projekt, Arbeit oder Privat und der Zeitpunkt des Eingangs. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird ein Foto oder Logo angezeigt, wenn es im Graph vorhanden ist, andernfalls die Initialen. Bei einem Logo, das in dieser Größe schwer zu erkennen wäre, etwa weiß auf durchsichtigem Hintergrund oder ein breites Wortzeichen, wird stattdessen die Initiale angezeigt.

Manchmal weist eine unauffällige Zeile auf fehlende Informationen hin, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts“. Sie wird angezeigt, wenn der letzte Kontakt schon lange zurückliegt oder unbeantwortet ist. Außerdem nennt sie nicht verbundene Kanäle, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter geöffnet. Das Logo beim Entwurf zeigt, wohin er geht, damit du sofort siehst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe von jemand anderem an anderer Stelle beruht, etwa auf dem Vorschlag eines Teammitglieds in Slack, steht es in einer Zeile, zum Beispiel „Basiert auf einer Nachricht von Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird ausgeblendet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom usw.) wird als eine Unterhaltung angezeigt, älteste Nachricht zuerst: erst die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, dann die Antworten darauf. In WhatsApp, Telegram und Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten einer Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei einer E-Mail ist der übrige Thread oberhalb und unterhalb eingeklappt. **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt die Ansicht und zeigt wieder die Aufgabe.

Wenn die Unterhaltung in deinem Posteingang liegt, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden zitierte ältere Nachrichten hinter **•••** eingeklappt, wie in Gmail. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als reiner `<mailto:…>`-Text.

Eine Nachricht lässt sich auf dieselbe Weise über die Suche, den Graph, die Antworten von Ask oder die letzte Prüfung öffnen. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, falls du diese installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht bereits in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe (tippe darauf, um etwas zu ändern), deine letzte Notiz und das Ergebnis eines Programmierassistenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit dem Status „Wartet auf“ wird deine letzte Nachricht an die Person verknüpft, auf die du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Beim Erstellen wird nichts gesendet. Wenn weder **Arbeit** noch **Privat** ausgewählt ist, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Sie findet auch die E-Mail, auf die sie sich bezieht, selbst wenn sie schon älter ist.

Wenn du das Formular schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl beim nächsten Mal erhalten, aber keine Dateien. Mit **Verwerfen** in der Nachricht werden sie verworfen.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst auch deine eigene Sprache verwenden. Über das Kalendersymbol findest du Schnelloptionen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Firmen, um die es geht.
- Nachrichtensymbol: Hänge die zugehörige Nachricht an: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, die The Machine kennt. Suche nach Text oder Absender. Bei jedem Ergebnis steht, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe. Deine Machine liest sie, wenn sie daran arbeitet. Auch Dateien allein reichen aus: Aus einer PDF- oder Textdatei erstellt sie eine Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
