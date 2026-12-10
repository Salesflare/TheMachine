---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, bei der du gefragt bist. Sie ist bereit, sobald du zustimmst. Hier erfährst du, was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 759b7f8b1a211129
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn du gefragt bist. Pro Thema gibt es eine Aufgabe, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du den letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Anliegen, das während deiner Abwesenheit erledigt wurde. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Auch auf deinem Handy bekommst du eine Benachrichtigung.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit. Mit **Ausführen** oder **Senden** führst du den Schritt aus), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts tun brauchst (**Erledigt** blendet sie aus).
- **Älter**: Aufgaben ohne Neuigkeiten seit einer Woche sind eingeklappt und stehen weiter unten.
- **Wartet auf andere**: Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt, sind eingeklappt und stehen weiter unten.
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden zeigt eine kurze Meldung, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, dann Fragen aus deiner Fleet, anschließend Nachfassnachrichten eines Boards und danach alle übrigen. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den übrigen offenen Gruppen stehen überfällige Aufgaben und Aufgaben, die bis morgen fällig sind, zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge bei.

**Sieht erledigt aus** bedeutet, dass deine Machine die Aufgabe für erledigt hält, etwa weil „PR #3451 zusammengeführt“ wurde, sie aber noch nicht geschlossen ist. Mit **Wieder öffnen** kommt sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht den Hinweis enthält, wird die Aufgabe nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie bereits selbst erledigt hast, zum Beispiel durch eine Antwort in Gmail oder Slack. Eine Antwort, die behauptet, eine Datei anzuhängen, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe klar darauf hin: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft die Nachricht mit der Person an der Adresse, die du bereits gespeichert hast, und nie mit der absendenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** mit dem nächsten Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder nach oben bringt. Dasselbe gilt, wenn du selbst eine Frage zurückgestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, wenn sie später am Tag liegt, oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie zeigt dann, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, zeigt **Details** den Eintrag unter **Fertig, wenn** an. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis belegt. Dann wird sie samt Ergebnis automatisch geschlossen und **Rückgängig** wird angezeigt. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eingegangen ist, kommt sie mit **Schreib eine kurze Erinnerung** im Chat zurück. Schreib im Chat, wenn sich ändern soll, was als erledigt gilt.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit den Absprachen im zugehörigen Thread, etwa mit dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und sagt dir, warum.

Wenn die Antwort der anderen Person bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an sie, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** auf die andere Aufgabe verwiesen. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen genauso geprüft. Deine Machine liest die Seite nur, wie jede Besucherin oder jeder Besucher, und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ samt der Seite.

Eine Aufgabe ohne Neuigkeiten seit einer Woche wandert von „Für dich“ nach **Älter**, damit nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst kommen. Keine Neuigkeiten bedeutet: keine neue Nachricht dazu und keine Aktion von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Es zählt nicht, wenn du die Aufgabe nur ansiehst.

Dringende Aufgaben, Aufgaben, die bald fällig sind, und Aufgaben mit einem ausstehenden Versand bleiben unter „Für dich“. Mit **Alle verwerfen** markierst du alle Aufgaben unter „Älter“ nach einmaliger Bestätigung als nicht nötig. Dasselbe macht **Nicht nötig** einzeln. Mit **Rückgängig** kannst du es rückgängig machen. Neue Aktivität bringt eine Aufgabe zurück zu „Für dich“.

Wenn eine Aufgabe eine Woche lang niemand bearbeitet hat, fragt sie einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Mit **Behalten** bleibt sie bestehen und wird nie wieder nachgefragt. Wenn eine weitere Woche lang keine Antwort kommt, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann weder auf dem App-Symbol noch in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie wieder zurück.

Einmal pro Woche kann für ein Projekt, bei dem nichts mehr passiert und keine Aufgaben offen sind, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine eine Pause und zeigt eine leere Liste. Während sie prüft, wird sie aktiv und zeigt dir das an. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht das in der Zeile, mit **Jetzt prüfen** darunter.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste zeigst du alle Aufgaben oder nur eine Art an. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Mit der Zeile oben in der Liste wechselst du direkt zur anderen Ansicht: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Namen deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf allen deinen Geräten verfügbar, bis die nächste Zusammenfassung erscheint.

Ohne aktuelle Zusammenfassung wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für den Bereich, nach dem du filterst.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie lesen und senden darf, wird mitverschoben. Mit **Rückgängig** in der Meldung verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um weiterzumachen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ erstellt hast, wird automatisch dem passenden Bereich zugeordnet, sobald sie sich zuordnen lässt. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie dich mit **Diese E-Mail für diese Aufgabe verwenden**. Ein Arbeitskonto, das du als „Privat“ gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe über dein Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin oder ein Kunde auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zur Arbeit, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ entscheidet, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nicht, wohin sie antwortet. Eine Antwort geht immer an den Ort der Unterhaltung, auch nach dem Verschieben, sofern du keinen anderen Weg auswählst.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail geschickt wurde. Sie wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben auf dich warten, führt **Durchgehen** in der Kopfzeile von „Für dich“ sie einzeln in Listenreihenfolge durch. Du siehst jeden Entwurf vollständig und kannst **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** oder **Überspringen** auswählen.

Mit „Erledigt“ markierst du die Aufgabe als erledigt und gehst weiter. Du kannst das mit „Rückgängig“ rückgängig machen. Am Computer sendet Enter den angezeigten Inhalt, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und Esc beendet den Durchgang. In der Kopfzeile steht, wie lange die Aufgaben in deinem Tempo dauern, etwa „ca. 2 Min.“.

Mit **Änderungen anfragen** öffnest du anstelle der Schaltflächen ein Eingabefeld. Strg+Enter (⌘Enter auf dem Mac) sendet deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit Enter gehst du weiter, während sie umgeschrieben wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Auch eine Aufgabe, die dir eine Frage stellt, ist im Durchgang dabei. Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle Quellen alle paar Minuten, Tag und Nacht. Neue Nachrichten auf WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 Nachrichten vorliegen oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert. Um 06:30 Uhr werden sie gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt, bis du eine Stunde lang nicht aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, steht die Zeile am Computer oben. Sie wird nur angezeigt, während eine Prüfung läuft, fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare folgen ihrem eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile mit den Ergebnissen aus allen gelesenen Quellen, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt wartet, etwa bis zur morgendlichen Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen zu sehen, jeweils mit dem Symbol der Quelle. Angezeigt werden die absendende Person, der Betreff oder die ersten Wörter sowie die neue Aufgabe oder der Grund, warum nichts nötig war, etwa „Nur in CC, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Prüfung nur einen vagen Grund ergeben hat, wird kein Grund angezeigt. Tippe auf einen Eintrag, um die Nachricht und den Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um die übrigen zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten der Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile ist nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und für Versprechen gelesen, zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testzeitraum oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** gibst du an, was geändert werden soll: wie die Aufgabe ausgeführt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nur teilweise eingegeben hast, bleibt er erhalten, bis du zurückkommst. Mit **Abbrechen** wird er verworfen.

Mit **Als erledigt markieren** gibst du an, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dir eine Frage stellt, direkt zu sehen. Sonst steht sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt und die Meldung zeigt **Rückgängig** an. Wische die Meldung weg oder ziehe sie mit der Maus zur Seite, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du etwas an anderer Stelle erledigt, etwa mit einer Antwort in Gmail oder Slack oder durch ein Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitige Aktivität mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting, an dem du teilgenommen hast. Das gilt für die Konten im Bereich „Arbeit“ oder „Privat“ der Aufgabe. Die Aktivität wird nicht in der Aufgabe angezeigt. Sie ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn du die Aufgabe auf andere Weise erledigen möchtest, sag es im **Chat** der Aufgabe. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md), oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa „Benenne sie in … um“. Der Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, zum Beispiel eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat läuft an derselben Stelle weiter, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land als Aufgabe mit Betrag, Fälligkeitsdatum und Zahlungsangaben aus der Rechnung erfasst. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder hinterlegter Karte, werden nicht erfasst. Sobald eine spätere E-Mail zeigt, dass sie bezahlt wurde, etwa eine Bestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Bevor eine Nachricht oder Übergabe für jemand anderen als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Wenn jemand nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Versand zurück: „Nicht gesendet: Neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie innerhalb eines Tages zurückholen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp zu den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird erklärt, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben in „Aufgaben“ eine Meldung. Sie nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. Die Zeile darunter nennt die beteiligte Person, die Organisation, wenn es um eine geht (nicht einfach nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und den Zeitpunkt ihres Eingangs. Tippe auf einen Namen, um die zugehörige Seite im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, sofern es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Wenn ein Logo in kleiner Größe nicht lesbar wäre, etwa weil es weiß auf transparentem Hintergrund oder ein breites Wortzeichen ist, wird ebenfalls die Initiale angezeigt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn die letzte Nachricht der Person schon länger zurückliegt oder unbeantwortet ist. Außerdem werden nicht verbundene Kanäle wie WhatsApp genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie erledigt wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Eine blasse Zeile über dem Entwurf nennt die Nachricht, aus der er entstanden ist, samt Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat erscheint als Unterhaltung, auf die du direkt antworten kannst, mit dem Eingabefeld darunter. Eine E-Mail erscheint als Thread mit **Antworten** darunter. Das Logo über dem Entwurf zeigt, wohin er gesendet wird. So siehst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf den Beitrag einer anderen Person an anderer Stelle zurückgeht, etwa auf einen Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, sobald eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, von der ältesten Nachricht an: zuerst die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, danach die Antworten. In WhatsApp, Telegram und Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten der Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. In einer E-Mail ist der übrige Thread darüber und darunter eingeklappt. Mit **Zurück zur Aufgabe** im Menü **⋮** schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden zitierte ältere Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als roher `<mailto:…>`-Text.

Eine Nachricht wird auch über die Suche, den Graph, die Antworten von Ask oder die letzte Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, sofern du diese installiert hast.

Unter **Details** einer E-Mail werden nur Angaben angezeigt, die nicht schon in der Kopfzeile stehen, etwa vollständige CC-Adressen, BCC oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads geschrieben wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich (tippe darauf, um etwas zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel wird der Chat geöffnet. Eine erledigte Aufgabe bleibt kompakt. Die ursprüngliche Nachricht findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ wird deine letzte Nachricht an die andere Person verlinkt, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) erstellst du eine Aufgabe für alles Mögliche. Dadurch wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Außerdem findet sie die E-Mail, zu der die Aufgabe gehört, auch wenn sie schon älter ist.

Wenn du die Aufgabe vor dem Erstellen schließt, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Meldung werden sie entfernt.

- **Fällig**: Gib einen Tag oder Zeitpunkt ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Das geht auch in deiner Sprache. Das Kalendersymbol bietet Schnellauswahl und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Unternehmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, die absendende Person und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben an der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt die Aufgabe anhand einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe anzusehen.
