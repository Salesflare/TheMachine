---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ea848f450ed53e2d
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Sache, egal über wie viele Nachrichten sie sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben findest du einen letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem. Er wurde erledigt, während du nicht da warst. Er bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy wird darüber informiert.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit. Mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Tatsache oder eine Auswahl, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist. Mit **Erledigt** blendest du sie aus.
- **Älter**: Hier liegen eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Hier liegen eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Erledigt vor 5 Minuten“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden steht in einer kurzen Mitteilung, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach ‚Erledigt‘ verschoben.“ oder „Gesendet. Bis Mo. nach ‚Später‘ verschoben.“ Eine Antwort, die nur die Arbeit verspricht, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gingen, auch unter „Später“ und „Erledigt“.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deinem Fleet, anschließend Nachfassaufgaben eines Boards und danach der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die übrigen, neueste zuerst. Die Seitenleiste behält dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, etwa „PR #3451 zusammengeführt“, die Aufgabe aber noch nicht geschlossen wurde. Mit **Wieder öffnen** kommt sie zurück in deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht sie anzeigt, wird sie nach einem Tag automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Andernfalls wartet sie auf **Als erledigt markieren**.

Eine Aufgabe, die du bereits selbst erledigt hast, etwa mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, die behauptet, eine Datei anzuhängen, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, weist die Aufgabe klar darauf hin: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nie bei der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** gefolgt von diesem Schritt. Sie liegt eingeklappt unter **Wartet auf andere**, oberhalb von „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor dem Abgabetermin zurück, am Abgabetermin, wenn dieser noch heute ist, oder am nächsten Morgen, wenn der Termin bereits verstrichen ist. Dabei steht, auf wen sie noch wartet.

Wenn eine Aufgabe ein Ergebnis betrifft, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie zusammen mit dem Ergebnis automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts kommt, erscheint die Aufgabe wieder. In ihrem Chat steht dann **Schreib eine kurze Erinnerung**. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, gleicht deine Machine das Ergebnis mit den Absprachen im zugehörigen Nachrichtenverlauf ab, etwa mit dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufragen. Wenn das Ergebnis dort steht und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen genauso geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und der Abgabetermin noch nicht verstrichen ist, liest deine Machine die Seite am Morgen nach dem Termin noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. In ihrem Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wandert von „Für dich“ nach **Älter**, damit nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst erscheinen. Nichts Neues bedeutet: keine neue Nachricht dazu und nichts, was du damit getan hast, etwa eine Chatnachricht, eine Bearbeitung oder Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen gerade etwas gesendet wird, bleiben unter „Für dich“. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Dasselbe passiert einzeln mit **Nicht nötig**. Mit **Rückgängig** kannst du das rückgängig machen. Wenn es bei einer Aufgabe etwas Neues gibt, kommt sie zurück zu „Für dich“.

Eine Aufgabe, die eine Woche lang niemand angerührt hat, fragt einmal nach: **Noch nötig?** Mit **Nicht nötig** schließt du sie. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt sie bestehen. Danach fragt sie nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird sie unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, etwas bearbeitest, sie zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Ein Projekt, bei dem es eine Woche lang ruhig war und keine offenen Aufgaben mehr gibt, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während sie etwas prüft, wird sie aktiv und zeigt das an. Wenn eine Prüfung fehlschlägt oder verspätet ist, steht es dort. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur Aufgaben einer Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, bringt dich **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung über deine Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Die Zeile oben in der Liste wechselt auch direkt zur anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

In der Zeile oben in der Liste stehen Name und Umfang deiner letzten Morgen- oder Abendzusammenfassung, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf „×“ tippst, ist sie auf all deinen Geräten verfügbar, bis die nächste Zusammenfassung kommt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und noch offen ist, für „Arbeit“ und „Privat“ oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie lesen und senden darf, wird ebenfalls verschoben. Mit **Rückgängig** in der Mitteilung verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht und alle Nachrichten, aus denen sie stammt, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann die Nachrichten, aus denen sie stammt, immer lesen. Wenn sie andere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** nach. Ein Arbeits-Postfach, das du als „Privat“ gekennzeichnet hast, gilt als privat. E-Mails für eines deiner anderen Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeit, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, nie aber, wohin sie antwortet. Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach einer Verschiebung, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail geschickt wurde. Sie erscheint nie in einem Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, führt dich **Durchgehen** in der Kopfzeile von „Für dich“ der Reihe nach durch sie. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Zurückstellen** und **Überspringen**. Auf einem Computer sendet Enter den angezeigten Inhalt, `S` stellt zurück, `→` überspringt und Esc beendet den Ablauf. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, etwa „ungefähr 2 Min.“

Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

Eine Aufgabe, die dir eine Frage stellt, ist bei beidem ausgenommen: Sie braucht deine Antwort, keinen Tipp.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Sie prüft neue Nachrichten, sobald 40 davon eingegangen sind oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30 Uhr, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert. Um 06:30 Uhr werden sie gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang weg warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

**Jetzt prüfen** liest sofort alle Quellen. Wenn keine Aufgabe offen ist, tippe auf die Zeile deiner Machine, um sie samt **Details** zu sehen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, findest du die Zeile oben auf dem Computer. Dort erscheint ein kurzer Hinweis nur während einer Prüfung oder wenn eine Prüfung fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was deine Machine in allen geprüften Quellen gefunden hat, etwa „13 Nachrichten um 16:11 Uhr geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis gilt nur für diese Prüfung. Aufgaben, die bereits in deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem passenden Zeitpunkt warten soll, etwa bis zur morgendlichen Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 Uhr zurückgehalten“.

Tippe auf die Zeile, um die E-Mail-Verläufe, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht schon“. Wenn bei einer Prüfung nur ein vager Grund herauskam, wird bei einem Verlauf kein Grund angezeigt. Tippe darauf, um die Nachricht samt ihrem Kontext zu lesen.

Die ersten 10 werden angezeigt. Wenn du darunter tippst, erscheinen die übrigen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder eine Mitteilung zu einer Korrektur, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testphase oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe unvollendet lässt, ist sie bei deiner Rückkehr noch da. Mit **Abbrechen** verwirfst du sie.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche bei den anderen, wenn sie in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dir eine Frage stellt, direkt zu sehen. Sonst findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Mitteilung gibt es **Rückgängig**. Wische die Mitteilung weg oder ziehe sie mit der Maus aus der Liste, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Wenn die Aufgabe anders erledigt werden soll, sag es in ihrem **Chat**. In der Antwort steht nur, was sich geändert hat, etwa dass sie zurückgestellt wurde und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird ausgeblendet. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um ihn zu ändern. Du kannst auch im Chat der Aufgabe darum bitten, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** kommt eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht nach deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsangaben auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten wurde und zugesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand nach dem Erstellen deines Entwurfs im selben Gespräch geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Verlauf“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Drücke noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa wenn eine Party an einen anderen Ort verlegt oder eine Buchung storniert wird, aktualisiert The Machine die Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, erscheint sie unter **Erledigt / verworfen** mit dem Hinweis „Nicht nötig“. Im Chat steht „Aktualisiert:“ samt Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem steht darin, dass nichts gesendet wird, bevor du auf **Senden** drückst. Ein Tipp verschwindet dauerhaft, sobald du seine Schaltfläche oder „×“ verwendest.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen und ist bereit, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, bei Bedarf die Organisation, das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Die Organisation wird nicht einfach deshalb angezeigt, weil jemand dort arbeitet. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei einem Namen oder einer Organisation wird das Foto oder Logo angezeigt, wenn es im Graph vorhanden ist, andernfalls die Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breiter Schriftzug, wird ebenfalls durch Initialen ergänzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie erscheint, wenn der letzte Kontakt schon länger her oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet „Verbinden“ daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des Dienstes. Tippe darauf, um den Verlauf zu lesen. Am Logo über dem Entwurf erkennst du, wohin er geht. So siehst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf einer Eingabe an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat, etwa in Slack, WhatsApp, Telegram oder Intercom, wird als zusammenhängendes Gespräch angezeigt, beginnend mit der ältesten Nachricht: zuerst die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, dann die Antworten darauf. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts. Die Nachricht der Aufgabe ist mit „Diese Aufgabe“ markiert und wird geöffnet angezeigt. Mit **Frühere Nachrichten anzeigen** fügst du ältere Nachrichten hinzu. Bei einer E-Mail ist der restliche Verlauf oberhalb und unterhalb davon eingeklappt.

Eine Nachricht wird in der Suche, im Graph, in den Antworten von Ask und bei der letzten Prüfung genauso geöffnet. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** öffnest du die E-Mail im Gmail-Konto, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, wenn du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht schon in ihrer Kopfzeile zu sehen sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Wenn es nichts hinzuzufügen gibt, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor dem Start des Threads gesagt wurde. Über den Link einer Aufgabe zur zugehörigen Nachricht kannst du sie ebenfalls hier öffnen. Unten findest du **In Slack öffnen**.

Unter **Details** stehen Name, Projekt und Bereich, die du durch Tippen ändern kannst, deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie stammt, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ führt ein Link zu deiner letzten Nachricht an die Person und zu der Nachricht, auf die du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, über **+** auf einem Handy oder mit `N`) kannst du eine Aufgabe für alles Mögliche erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder „Arbeit“ noch „Privat“ auswählst, kommt sie in den passenden Bereich, je nachdem, um wen und was es geht. Deine Machine findet auch die E-Mail, auf die sie sich bezieht, selbst wenn sie älter ist.

Wenn du den Vorgang schließt, bevor du die Aufgabe hinzufügst, sind deine Eingaben und Einstellungen beim nächsten Mal noch da. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Mitteilung entfernst du sie.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr.“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol kannst du Schnellauswahlen und **Datum wählen** öffnen.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis siehst du, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder lege Dateien im Formular ab. Auf einem Handy kannst du über die Kamera daneben ein Foto aufnehmen. Du kannst bis zu 5 Dateien hinzufügen, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit „×“ entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein reichen aus: Aus einer PDF- oder Textdatei erstellt sie die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
