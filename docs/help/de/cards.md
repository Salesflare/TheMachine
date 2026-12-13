---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 2a58ce1b061025be
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Anliegen gibt es eine Aufgabe, ganz gleich, über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du einen letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Problem. Er wurde erledigt, während du weg warst. Er bleibt dort, bis du auf **Verstanden** tippst, höchstens einen Tag lang. Du bekommst auch eine Benachrichtigung auf deinem Handy.
- **Für dich**: Alles, worauf du wartest, zuerst das, was bis morgen fällig ist. Jede Aufgabe ist mit **Vorbereitet** gekennzeichnet, wenn ein Entwurf oder Ergebnis bereit ist und **Ausführen** oder **Senden** es umsetzt; mit **Braucht dich**, wenn zuerst deine Entscheidung oder Antwort nötig ist. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, worum es geht. **Wird vorbereitet…** bedeutet, dass deine Machine daran arbeitet. Bei einem Meeting-Briefing oder der Tageszusammenfassung steht dort, dass du sie nur lesen musst und nichts zu tun ist. **Erledigt** blendet sie aus.
- **Älter**: Zusammengeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Zusammengeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben, auf die niemand mit **Noch nötig?** geantwortet hat (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt ihres Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die offenbar schon erledigt sind, sind mit **Sieht erledigt aus** gekennzeichnet.

Nach dem Senden steht in einer kurzen Meldung, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Zu Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Eine Antwort, die nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ **Öffnen** führt dich zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen überfällige oder bis morgen fällige Aufgaben zuerst, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe bleibt an ihrem Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach der Rest, neueste zuerst. In der Seitenleiste gilt dieselbe Reihenfolge.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Dabei wird **Rückgängig** angezeigt. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, die du selbst schon erledigt hast, zum Beispiel mit einer Antwort in Gmail oder Slack, wird ebenfalls automatisch geschlossen. Eine Antwort, in der steht, dass eine Datei angehängt ist, obwohl keine angehängt wurde, schließt die Aufgabe nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht das klar in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, nie bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt zusammengeklappt unter **Wartet auf andere**, über „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt. Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, bei einer Frist noch am selben Tag zur Fälligkeit oder am nächsten Morgen, wenn die Frist schon verstrichen ist. Dabei steht, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, steht es unter **Details** als **Fertig, wenn**. Wenn du deinen Teil erledigst, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eintrifft, erscheint die Aufgabe mit **Schreib eine kurze Erinnerung** in ihrem Chat. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, etwa mit dem Preis, Text oder Link, den du geschickt hast. Nur wenn beides übereinstimmt, wird die Aufgabe geschlossen. Dabei steht, was geprüft wurde. Wenn etwas abweicht, jemand dein Okay übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits auf einer anderen Aufgabe zu finden ist, etwa in einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und mit **Rückgängig** auf die andere Aufgabe verwiesen. So gehört zu einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite zum Zeitpunkt, an dem du nachhaken solltest. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe anfing zu warten, wird es vor dem Schließen genauso geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet nie etwas.

Wenn das Ergebnis auf der Seite nicht zu sehen ist und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wandert von „Für dich“ zu **Älter**, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst angezeigt werden. „Nichts Neues“ heißt: keine neue Nachricht dazu und nichts, was du daran getan hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen der Versand läuft, bleiben unter „Für dich“. Mit **Alle verwerfen** werden alle Aufgaben unter „Älter“ nach einmaliger Bestätigung als nicht nötig markiert. Mit **Nicht nötig** geht das einzeln. Dabei wird **Rückgängig** angezeigt. Gibt es etwas Neues zu einer Aufgabe, kommt sie zurück zu „Für dich“.

Wenn eine Woche lang niemand eine Aufgabe bearbeitet hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Dabei wird **Rückgängig** angezeigt. **Behalten** lässt sie offen, und es wird nicht noch einmal gefragt. Kommt eine weitere Woche lang keine Antwort, wird die Aufgabe unter „Kommt später zurück“ zusammengeklappt. Sie wird dann nicht mehr bei der Zahl auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du die Aufgabe öffnest, eine Chatnachricht schreibst, etwas bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Ein Projekt, zu dem es still geworden ist und bei dem nichts offen ist, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen, höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, ruht deine Machine bei einer leeren Liste. Während sie etwas prüft, wacht sie auf und zeigt das an. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht es in der Zeile, mit **Jetzt prüfen** darunter.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa weil ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile ganz oben in der Liste nennt deine letzte morgendliche oder abendliche Zusammenfassung und was darin gezählt wurde, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf all deinen Geräten verfügbar, bis die nächste Zusammenfassung kommt.

Gibt es keine aktuelle Zusammenfassung, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für den ausgewählten Bereich.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Was sie dort lesen und versenden kann, wird mit verschoben. Mit **Rückgängig** in der Meldung verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle Nachrichten, auf denen sie beruht, dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Es wird erst etwas verschoben, wenn du darauf tippst. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein geschäftliches Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem eigenen Leben, etwa wenn deine Familie an deine geschäftliche Adresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, ist von Anfang an geschäftlich.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt wird und mit wem sie geteilt wird, aber nie, wohin die Antwort geht. Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach dem Verschieben, außer du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der geschäftlichen Adresse, an die ihre E-Mail gesendet wurde. Sie wird nie in einer Work Fleet oder im Team Graph angezeigt.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ eine Aufgabe nach der anderen bearbeiten, in der Reihenfolge der Liste und jeweils mit dem vollständigen Entwurf. Für jede Aufgabe gibt es **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ markierst du eine Aufgabe als erledigt und gehst zur nächsten. Dabei wird „Rückgängig“ angezeigt. Am Computer sendet Enter den angezeigten Inhalt, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `→` überspringt sie und mit Esc wird der Vorgang beendet. In der Kopfzeile steht, wie lange die Aufgaben in deinem Tempo dauern, zum Beispiel „ca. 2 Min.“.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Mit Strg+Enter (⌘Enter auf einem Mac) sendest du deine Eingabe. Mit Esc kehrst du zur Aufgabe zurück. Danach zeigt die Aufgabe **Wird umgeschrieben…** mit deinem Text. Mit Enter gehst du weiter, während der Text überarbeitet wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Eine Aufgabe, bei der dir eine Frage gestellt wird, gehört ebenfalls zum Durchgang. Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Deine Machine prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts pausieren die Prüfungen von 00:00 bis 06:30. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei „Prüfungen“: „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder eine Aufgabe antippst, laufen die Prüfungen wie gewohnt, bis du eine Stunde lang inaktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** aufzurufen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, findest du die Zeile oben am Computer. Dort steht eine kurze Meldung nur, während eine Prüfung läuft oder wenn eine fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was deine Machine in allen geprüften Quellen gefunden hat, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Meldung bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen passenden Zeitpunkt warten soll, etwa auf deine morgendliche Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um die einzelnen E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol ihrer Quelle zu sehen: Wer geschrieben hat, der Betreff oder die ersten Wörter sowie die neue Aufgabe oder der Grund, warum nichts nötig war, etwa „Nur in Cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht schon“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird für einen Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem dazugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden direkt angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), zeigt, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgelisteten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und für Versprechen gelesen, sind aber keine neuen E-Mails. Die eigenen E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu deiner Abrechnung, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Eine Aufgabe zeigt ihren nächsten Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Wenn eine Aufgabe mit einem [Posteingang](inbox.md)-Gespräch verknüpft ist, wird beim Zurückstellen auch das Gespräch zurückgestellt. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch das Gespräch als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder die Zurückstellung aufhebst, kommt auch das Gespräch zurück.

Mit **Änderungen anfragen** beschreibst du, was geändert werden soll: wie die Aufgabe ausgeführt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nicht abschickst, wartet er dort, bis du zurückkommst. Mit **Abbrechen** verwirfst du ihn.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer wird die Schaltfläche zusammen mit den anderen angezeigt, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer vorbereiteten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage direkt sichtbar, sonst oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste, und in der Meldung wird **Rückgängig** angezeigt. Wisch die Meldung weg oder zieh sie mit der Maus aus dem Fenster, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag nach **Als erledigt markieren** verknüpft deine Machine die andere Aktivität mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten für „Arbeit“ oder „Privat“. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Datenexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung aufgehoben.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort werden nur die Änderungen genannt, zum Beispiel eine Zurückstellung und bis wann. Wenn sich etwas nicht ändern ließ, etwa ein Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Überlass die Aufgabe einer Teamkollegin, [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in einem bestimmten Rhythmus zurück](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat danach fragen, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann die Aufgabe zurückkam, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, Fälligkeitsdatum und den Zahlungsdetails aus der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und Ja gesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang zurückholen.

Wenn jemand anderes nach dem Erstellen deines Entwurfs im selben Gespräch geschrieben hat, wird **Senden** zurückgehalten: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen**. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Eine Aufgabe, bei der nichts mehr zu tun ist, wandert zu **Erledigt / verworfen** mit dem Hinweis „Nicht nötig“. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du die Aufgabe einen Tag lang zurückholen.

Bei deinen ersten Aufgaben wird in einem kurzen Hinweis erklärt, wie **Änderungen anfragen** und **Nicht nötig** funktionieren und dass nichts gesendet wird, bevor du auf **Senden** tippst. Der Hinweis verschwindet endgültig, sobald du die entsprechende Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben auf der Seite „Aufgaben“ ein Hinweis und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen, worum es geht, die Organisation, falls relevant (nicht nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt, an dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die zugehörige Seite im Graph zu öffnen.

Für Namen und Organisationen werden Fotos oder Logos angezeigt, wenn im Graph welche vorhanden sind, ansonsten die Initialen. Ist ein Logo in dieser Größe nicht lesbar, etwa weil es weiß auf transparentem Hintergrund oder ein breites Wortzeichen ist, wird stattdessen ebenfalls die Initiale angezeigt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Das wird angezeigt, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben diese Verbindung.

Ein Titel nennt die nötige Aufgabe und ändert sich nur, wenn sich diese ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer dezenten Zeile, aus welcher Nachricht er stammt, mit dem Logo des Dienstes. Tippe darauf, um das Gespräch im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt im Chat beantworten, mit Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Das Logo neben dem Entwurf zeigt, wohin er gesendet wird. So siehst du sofort, ob du auf Slack oder per E-Mail antwortest.

Wenn der Entwurf auf einer Eingabe an anderer Stelle beruht, etwa einem Vorschlag einer Teamkollegin in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sobald eine Aktualisierung den Entwurf ersetzt, verschwindet sie.

Ein Chat in Slack, WhatsApp, Telegram, Intercom und anderen Diensten wird als ein Gespräch angezeigt, vom ältesten zum neuesten Beitrag: zuerst die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, danach die Antworten. In WhatsApp, Telegram und Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten, auf die sich die Aufgabe bezieht, sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei einer E-Mail ist der restliche Thread darüber und darunter zusammengeklappt. Mit **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Nachricht und kehrst zur Aufgabe zurück.

Verwende in einer E-Mail oder WhatsApp-Unterhaltung die Büroklammer, füge einen Screenshot in die Antwort ein oder zieh Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort an derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten hinter **•••** zusammengeklappt, wie in Gmail. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nicht als reiner Text wie `<mailto:…>`.

Lies eine E-Mail und scrolle durch sie, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) findest du Informationen zu langen Unterhaltungstiteln, Absendernamen und breiten Tabellen.

Eine Nachricht lässt sich auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung öffnen. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, wenn du diese installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht bereits in der Kopfzeile zu sehen sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, wird dort nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor dem Start des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt, der Bereich (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agents. Tippe auf den Titel, um den Chat zu öffnen. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstanden ist, findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ wird deine letzte Nachricht an die Person verknüpft, auf die du wartest: „E-Mail an Pat · Di“.

## Eigene Aufgabe erstellen

Mit **Neue Aufgabe** kannst du alles in eine Aufgabe verwandeln. Am Computer findest du die Option unter **Suchen**, auf dem Handy über **+** oder mit `N`. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der Personen und des Themas dem passenden Bereich zugeordnet. Außerdem findet deine Machine die E-Mail, auf die sie sich bezieht, auch wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Meldung entfernst du sie.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Über das Kalendersymbol findest du Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in einem bestimmten Rhythmus zurück. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, zum Beispiel eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die deine Machine Zugriff hat. Suche nach Text oder Absender. Bei jedem Ergebnis siehst du, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder zieh Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Es sind bis zu 5 Dateien möglich, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt die Aufgabe anhand einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
