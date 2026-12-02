---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Ja. Das bedeuten die einzelnen Teile einer Aufgabe.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 45c17ccf8e8c68d6
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Sache, egal über wie viele Nachrichten sie sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du den letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Anliegen, das während deiner Abwesenheit abgeschlossen wurde. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, worauf du noch reagieren musst. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit. Mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (sie braucht erst deine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing und der täglichen Zusammenfassung ein Hinweis, dass du sie nur lesen musst und nichts weiter zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Aufgaben ohne Neuigkeiten seit einer Woche, eingeklappt (siehe unten).
- **Wartet auf andere**: Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt, eingeklappt (siehe unten).
- **Kommt später zurück**: zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden zeigt ein kurzer Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Über **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, dann Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine die Aufgabe für erledigt hält, zum Beispiel „PR #3451 zusammengeführt“, sie aber noch nicht geschlossen ist. **Wieder öffnen** setzt sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn die Markierung in einer Nachricht auftaucht, wird die Aufgabe nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Eine Aufgabe wird auch automatisch geschlossen, wenn du sie bereits selbst erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack. Eine Antwort, die behauptet, eine Datei anzuhängen, obwohl keine angehängt ist, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie angegeben hat. Deine Machine überprüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Eine Aufgabe, bei der noch jemand anderes am Zug ist, etwa mit einer Prüfung oder Antwort, zeigt **Wartet auf:** und den nächsten Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, über „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Das gilt auch, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor dem Abgabetermin zurück, am Abgabetermin, wenn er noch heute ist, oder am nächsten Morgen, wenn der Termin schon verstrichen ist. Sie zeigt dann, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Das Senden deines Teils schließt die Aufgabe nicht. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eintrifft, kommt die Aufgabe mit **Schreib eine kurze Erinnerung** in ihrem Chat zurück. Sag im Chat, was als erledigt gelten soll, wenn du das ändern möchtest.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit den Vereinbarungen im zugehörigen Thread, etwa mit dem Preis, Text oder Link, den du geschickt hast. Nur wenn alles übereinstimmt, wird sie geschlossen. Deine Machine sagt dir, was sie geprüft hat. Wenn etwas abweicht, deine Zustimmung übersprungen wurde oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, sobald es Zeit ist, nachzufassen. Wenn es dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und der Abgabetermin noch bevorsteht, liest deine Machine die Seite am Morgen nach dem Abgabetermin noch einmal. Andernfalls kommt die Aufgabe wie zuvor mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite in ihrem Chat zurück.

Eine Aufgabe ohne Neuigkeiten seit einer Woche wird von „Für dich“ nach **Älter** verschoben. So stehen neue Aufgaben nach ein paar Tagen Abwesenheit zuerst. Keine Neuigkeiten heißt: keine neue Nachricht zur Aufgabe und nichts, was du daran getan hast, etwa eine Chatnachricht, eine Änderung oder ein Zurückstellen. Es zählt nicht, wenn du sie dir nur ansiehst.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer anstehenden Nachricht bleiben unter „Für dich“. Über **Alle verwerfen** kannst du nach einmaliger Bestätigung alle Aufgaben unter „Älter“ als nicht nötig markieren. Das entspricht **Nicht nötig** für einzelne Aufgaben. Mit **Rückgängig** kannst du es rückgängig machen. Sobald es bei einer Aufgabe Neuigkeiten gibt, kommt sie zurück zu „Für dich“.

Bei einer Aufgabe, die seit einer Woche niemand angefasst hat, fragt deine Machine einmal: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt sie bestehen. Danach wird nicht noch einmal nachgefragt. Wenn du eine weitere Woche nicht antwortest, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du die Aufgabe öffnest, eine Chatnachricht schreibst, sie änderst oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Ein Projekt, bei dem seit einer Weile nichts passiert und keine Aufgaben offen sind, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen. Höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während sie etwas prüft, wird sie aktiv und zeigt das an. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht das in der Zeile. Darunter erscheint **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, bringt **Alle anzeigen** dich zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa zu einem Teil, das immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Wenn **Nur privat** ausgewählt ist, tippe auf **Arbeit** oder **Alle anzeigen**.

Die Zeile ganz oben in der Liste nennt deine letzte morgendliche oder abendliche Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf allen Geräten verfügbar, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für den Bereich, nach dem du filterst.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was deine Machine dort lesen und senden darf, wird ebenfalls verschoben. Mit **Rückgängig** im Hinweis verschiebst du die Aufgabe zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, aus denen sie entstanden ist, zu diesem Bereich gehören, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls zeigt sie **Nach Arbeit verschieben**. Verschoben wird sie erst, wenn du darauf tippst. Eine Aufgabe, die du selbst hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald deine Machine herausfindet, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, zählt als „Privat“. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach dem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin über die Arbeitsadresse, an die ihre E-Mail geschickt wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ sie nacheinander in der Listenreihenfolge durchgehen. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Zurückstellen** und **Überspringen**. Auf einem Computer sendet Enter den angezeigten Inhalt, `S` stellt ihn zurück, `→` überspringt ihn und Esc beendet den Vorgang. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, etwa „ca. 2 Min.“

Am Ende wird gezählt, was gesendet oder abgeschlossen wurde und was noch vorbereitet wird.

Aufgaben, die dir eine Frage stellen, werden dabei ausgelassen. Sie brauchen deine Antwort, keinen Tipp.

## Jetzt prüfen

Deine Machine liest jede Quelle tagsüber und nachts alle paar Minuten. Sie prüft neue Nachrichten, sobald 40 Nachrichten eingegangen sind oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert. Um 06:30 Uhr werden sie gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, holt um 06:30 Uhr auf“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder eine Aufgabe antippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang inaktiv warst. **Jetzt prüfen** startet immer sofort eine Prüfung.

**Jetzt prüfen** liest sofort alle Quellen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie zusammen mit **Details** zu sehen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, findest du die Zeile oben auf dem Computer. Ein kurzer Hinweis erscheint dort nur, während eine Prüfung läuft, fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was sie in allen gelesenen Quellen gefunden hat, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem günstigeren Zeitpunkt warten soll, etwa bis zur morgendlichen Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen zu sehen, jeweils mit dem Symbol der Quelle. Angezeigt werden, wer geschrieben hat, der Betreff oder die ersten Wörter sowie die neue Aufgabe oder der Grund, warum keine nötig war, etwa „Nur in Cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Prüfung nur einen vagen Grund ergeben hat, wird kein Grund für den Thread angezeigt. Tippe auf einen Eintrag, um die Nachricht mit dem Gespräch davor und danach zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat hat. Eine Android-Benachrichtigung zu einer bereits aufgelisteten Nachricht wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden im Zusammenhang mitgelesen und Versprechen werden erfasst, sie zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Rechnungen, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas ausgeführt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du die Eingabe nicht abschickst, ist sie noch da, wenn du zurückkommst. Mit **Abbrechen** wird sie verworfen.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage direkt zu sehen. Sonst findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. Im Hinweis kannst du mit **Rückgängig** die Aktion rückgängig machen. Wische die Nachricht weg oder zieh sie mit der Maus aus der Liste, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Bis zu einem Tag nach **Als erledigt markieren** verknüpft deine Machine deine andere Aktivität mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten für „Arbeit“ oder „Privat“. Das wird nicht in der Aufgabe angezeigt. Es gehört zu deinem [Wissensexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. Die Antwort nennt nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, etwa ein Fälligkeitsdatum, steht das ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird ausgeblendet. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa „Benenne sie in … um“. Dein Titel bleibt bestehen.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch von selbst zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person. Deine eigene Antwort zählt nicht. Die Aufgabe zeigt dann, wann sie zurückgekommen ist, und wird wie eine neue sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsangaben auf der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder gespeicherter Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie wird mit dem Hinweis „Nicht mehr nötig“ nach **Erledigt / verworfen** verschoben. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder Übergabe für eine Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil die Person gefragt wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem der Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin nötige Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie mit „Nicht nötig“ nach **Erledigt / verworfen** verschoben. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bei deinen ersten Aufgaben zeigt ein kurzer Tipp die wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird erklärt, dass nichts gesendet wird, bevor du auf **Senden** drückst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × drückst.

An deinem ersten Tag begrüßt dich deine Aufgabenliste oben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen und ist bereit, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. Darunter steht, um wen es geht, die Organisation, wenn die Aufgabe eine betrifft (nicht nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei einem Namen oder einer Organisation wird das Foto oder Logo angezeigt, falls es im Graph vorhanden ist. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn der letzte Kontakt schon länger her oder unbeantwortet ist, und nennt Kanäle, die nicht verbunden sind, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn dort ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel nennt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des Dienstes. Tippe darauf, um den Thread zu lesen. Am Logo neben dem Entwurf erkennst du, wohin er geht, etwa als Slack-Antwort oder E-Mail.

Wenn der Entwurf auf einer Eingabe an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung in chronologischer Reihenfolge angezeigt: zuerst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten darauf. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App. Die Nachricht zur Aufgabe ist mit „Diese Aufgabe“ markiert und wird geöffnet angezeigt. Mit **Frühere Nachrichten anzeigen** werden ältere Nachrichten hinzugefügt. Bei einer E-Mail wird der Rest des Threads darüber und darunter eingeklappt angezeigt.

Eine Nachricht lässt sich auch über die Suche, den Graph, Antworten von Ask oder die letzte Prüfung auf dieselbe Weise öffnen. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

**In Gmail öffnen** öffnet die E-Mail im Gmail-Konto, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht bereits im Kopf der E-Mail zu sehen sind, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. Über den Link einer Aufgabe zur eigenen Nachricht kannst du sie ebenfalls hier öffnen. Unten steht **In Slack öffnen**.

Unter **Details** stehen Name, Projekt und Bereich (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Bei einer Aufgabe mit dem Hinweis „Wartet auf“ führt der Link zu deiner letzten Nachricht an die Person, von der du etwas erwartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, über **+** auf einem Handy oder mit `N`) kannst du eine Aufgabe zu allem Möglichen erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen oder was es geht. Deine Machine findet auch die E-Mail, zu der die Aufgabe gehört, selbst wenn sie schon älter ist.

Wenn du das Formular schließt, bevor du die Aufgabe hinzufügst, sind dein Text und deine Auswahl beim nächsten Mal noch da. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Vorschläge und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu fünf Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, die The Machine vorliegt. Suche nach Text oder Absender. Bei jedem Treffer siehst du, woher er stammt, wer ihn gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto machen. Wie im Chat sind bis zu fünf Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe. Deine Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
