---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, bei der du gefragt bist. Bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 6c862ce72a8fddad
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas von dir gebraucht wird. Eine Aufgabe pro Thema, egal über wie viele Nachrichten es sich erstreckt.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du den letzten Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Anliegen, das erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Dein Handy bekommt ebenfalls eine Meldung.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, kommt zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist deine Entscheidung oder Antwort nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, worum es geht), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gab (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Jede abgeschlossene Aufgabe, zuerst die neueste, samt Abschlusszeit, zum Beispiel „Erledigt vor 5 Minuten“. Aufgaben, die schon abgeschlossen zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Nach dem Senden erscheint ein kurzer Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. auf Später verschoben.“ Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, bleibt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach Fragen aus deinem Fleet, dann Nachfassaufgaben eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe bleibt an ihrem Platz, während deine Machine sie vorbereitet und auch, wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, der Rest ist nach Aktualität sortiert. Die Seitenleiste zeigt dieselbe Reihenfolge.

**Sieht erledigt aus** bedeutet, dass deine Machine erkennt, dass etwas erledigt ist, etwa „PR #3451 zusammengeführt“, die Aufgabe aber noch nicht geschlossen ist. Mit **Wieder öffnen** kommt sie zurück auf deine Liste und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn die Markierung durch eine Nachricht ausgelöst wurde, wird die Aufgabe nach einem Tag automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** wählst.

Auch eine Aufgabe, die du selbst schon erledigt hast, etwa durch eine Antwort in Gmail oder Slack, wird automatisch geschlossen. Eine Antwort, die behauptet, eine Datei sei angehängt, obwohl keine dabei ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht es klar in der Aufgabe: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten mit der Person unter der Adresse, die du bereits hast, niemals mit der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der betreffende Schritt. Sie erscheint eingeklappt unter **Wartet auf andere**, oberhalb von Kommt später zurück, bis eine neue Nachricht sie wieder öffnet. Das gilt auch, nachdem du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor ihrem Fälligkeitsdatum wieder, am Fälligkeitsdatum selbst, falls dieses noch heute ist, oder am nächsten Morgen, wenn es schon vorbei ist. Außerdem steht dabei, auf wen sie noch wartet.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil abschickst, wird die Aufgabe nicht geschlossen: Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis geschlossen und du kannst **Rückgängig** wählen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts kommt, erscheint sie wieder. Im Chat findest du dann **Schreib eine kurze Erinnerung**. Sag im Chat Bescheid, wenn du ändern möchtest, was als erledigt gilt.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, etwa mit dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, jemand deine Zustimmung übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, erscheint die Aufgabe wieder und nennt den Grund.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere Aufgabe. So entsteht aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufragen. Wenn es dort zu sehen ist und zu Beginn der Wartezeit noch nicht zu sehen war, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jede andere Besucherin und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und die Frist noch nicht abgelaufen ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder. Im Chat steht dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wird von Für dich nach **Älter** verschoben. So stehen frische Aufgaben nach einigen Tagen Abwesenheit zuerst. Als neu gilt eine Nachricht zur Aufgabe oder etwas, das du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen etwas gesendet wird, bleiben unter Für dich. Mit **Alle verwerfen** markierst du alle Aufgaben unter Älter nach einer Bestätigung als nicht nötig. Das geht auch einzeln mit **Nicht nötig**. Mit **Rückgängig** kannst du es rückgängig machen. Gibt es etwas Neues zu einer Aufgabe, kommt sie wieder unter Für dich.

Bei einer Aufgabe, die eine Woche lang niemand angerührt hat, erscheint einmal die Frage **Noch nötig?** Mit **Nicht nötig** schließt du die Aufgabe. Du kannst das mit **Rückgängig** rückgängig machen. **Behalten** lässt sie offen, und die Frage wird nie wieder gestellt. Wenn eine weitere Woche lang keine Antwort kommt, wird die Aufgabe unter Kommt später zurück eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du die Aufgabe öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht dazu kommt, erscheint sie wieder.

Ein Projekt, zu dem eine Woche lang nichts passiert ist und das keine offenen Aufgaben hat, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen, höchstens drei Aufgaben pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, macht deine Machine ein Nickerchen und zeigt eine leere Liste. Während sie etwas prüft, wird sie aktiv und zeigt dir das. Wenn eine Prüfung fehlgeschlagen ist oder sich verzögert, steht es in der Zeile, darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste zeigst du alle Aufgaben oder nur eine Art davon an. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Hinweise zu deiner Machine selbst, etwa zu einem Teil, das immer wieder neu startet, gehören weder zu Arbeit noch zu Privat und erscheinen nur unter Alle.

Über die Zeile oben in der Liste wechselst du auch direkt zur anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

Die Zeile oben in der Liste nennt deine letzte morgendliche oder abendliche Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, ist sie auf allen deinen Geräten zu sehen, bis die nächste Zusammenfassung erscheint.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den Bereich, den du ausgewählt hast.

Bei einer Aufgabe für ein Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** kannst du mit **Bereich** eine Aufgabe in deinen anderen Bereich verschieben. Die Inhalte, die sie lesen und von denen sie senden darf, werden ebenfalls verschoben. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich benötigt, um weiterzugehen, und alle Nachrichten, auf denen sie basiert, dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt und nichts verschoben, bis du darauf tippst. Eine Aufgabe, die du erstellt hast, ohne Arbeit oder Privat auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin ist sie weder Arbeit noch Privat zugeordnet und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als Privat markiert hast, zählt als Privat. E-Mails zu einem anderen deiner Unternehmen werden den Aufgaben dieses Unternehmens zugeordnet. Eine Aufgabe zu deinem Privatleben, etwa wenn dir Familie an deine Arbeitsadresse schreibt, ist von Anfang an Privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zur Arbeit, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder angelegt hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nicht, wohin sie antwortet: Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach dem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die die E-Mail gesendet wurde. Sie erscheint niemals in einem Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von Für dich nacheinander alle Aufgaben in der Listenreihenfolge bearbeiten. Dabei wird jeder Entwurf vollständig angezeigt und du kannst **Senden** oder **Ausführen**, **Änderungen anfragen**, **Zurückstellen** oder **Überspringen** wählen. Auf einem Computer sendet die Eingabetaste, was gerade angezeigt wird, `S` stellt zurück, `→` überspringt und Esc beendet. In der Kopfzeile steht, wie lange es in deinem Tempo dauert, etwa „ungefähr 2 Min.“.

Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

Aufgaben mit einer Frage an dich werden dabei ausgelassen: Sie brauchen deine Antwort, keinen Tipp.

## Jetzt prüfen

Deine Machine liest jede Quelle tagsüber und nachts alle paar Minuten. Neue Nachrichten auf WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft eingegangene Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, schreibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt, bis du eine Stunde lang nicht aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** anzusehen. Damit öffnest du die Prüfungen unter Verbindungen. Bei offenen Aufgaben findest du die Zeile auf einem Computer ganz oben. Sie erscheint nur kurz, während eine Prüfung läuft, fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Zeitplan.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht oberhalb deiner Aufgaben, was in allen gelesenen Quellen gefunden wurde. Zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen günstigeren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung samt Symbol der Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in CC, eine Teamkollegin antwortet“ oder „Meeting bereits für Donnerstag geplant“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird kein Grund angezeigt. Tippe auf einen Eintrag, um die Nachricht und den dazugehörigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten der Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails, die an dich gesendet wurden. Deine eigenen Antworten werden als Kontext und wegen möglicher Versprechen gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zur Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnung, Testphase oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe wird der nächste Schritt angezeigt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben findest du **Zurückstellen**. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Mit **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas ausgeführt wird oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du deine Eingabe nicht abschickst, wartet sie dort, bis du zurückkommst. Mit **Abbrechen** verwirfst du sie.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf einem Computer steht die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf und bei Aufgaben mit einer Frage an dich direkt sichtbar. Sonst findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste und die Nachricht bietet **Rückgängig** an. Wische die Nachricht weg oder ziehe sie mit der Maus aus dem Fenster, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe an anderer Stelle erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivität mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die Beteiligten oder ein Meeting mit ihnen, an dem du teilgenommen hast. Das gilt für die Konten im Arbeits- oder Privatbereich der Aufgabe. Die Verknüpfung wird nicht in der Aufgabe angezeigt. Sie ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, zum Beispiel das Fälligkeitsdatum, steht das ebenfalls dort.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied oder [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Sie erscheint auch von selbst wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird an der Stelle fortgesetzt, an der du aufgehört hast, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird für jedes Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsinformationen aus der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder hinterlegter Karte, werden nicht als Aufgabe erfasst. Wenn eine spätere E-Mail bestätigt, dass die Zahlung eingegangen ist, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe an jemand anderen als bereit angezeigt wird, prüft deine Machine deine aktuellen Chats mit den betreffenden Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und Ja gesagt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes in derselben Unterhaltung geschrieben hat, nachdem dein Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Die Aufgabe zeigt die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** an. Tippe erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit dem Grund. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp zu den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird erklärt, dass nichts gesendet wird, bis du auf **Senden** tippst. Ein Tipp verschwindet endgültig, sobald du die zugehörige Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich deine Machine oben auf der Seite Aufgaben und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst entworfen, damit sie bereit ist, wenn du da bist.

Jede Aufgabe beginnt mit einem Titel. Die Zeile darunter nennt, um wen es geht, gegebenenfalls die Organisation (aber nicht einfach nur, weil dort jemand arbeitet), das Projekt, Arbeit oder Privat und den Eingangszeitpunkt. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Wenn im Graph ein Foto oder Logo vorhanden ist, werden Name und Organisation damit angezeigt, andernfalls mit den Initialen. Ein Logo, das in dieser Größe nicht lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts“. Sie wird angezeigt, wenn der letzte Kontakt schon länger her ist oder keine Antwort kam. Außerdem werden nicht verbundene Kanäle wie WhatsApp genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des Dienstes. Tippe darauf, um den Thread zu lesen. Das Logo des Ziels im Entwurf zeigt dir auf einen Blick, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf einer Eingabe von jemand anderem basiert, etwa einem Vorschlag einer Teamkollegin in Slack, steht es in einer Zeile, etwa „Basiert auf Sams Nachricht in #ops“. Tippe darauf, um die Nachricht zu lesen. Wenn der Entwurf durch eine Aktualisierung ersetzt wird, verschwindet auch der Hinweis.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als Unterhaltung angezeigt, zuerst die ältesten Nachrichten. Dazu gehören Nachrichten vor der Nachricht, auf die sich die Aufgabe bezieht, sowie Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts. Die Nachricht der Aufgabe ist mit „Diese Aufgabe“ markiert und wird geöffnet angezeigt. Mit **Frühere Nachrichten anzeigen** fügst du ältere Nachrichten hinzu. Bei einer E-Mail werden die übrigen Nachrichten des Threads darüber und darunter eingeklappt angezeigt.

Eine Nachricht wird auch in der Suche, im Graph, in den Antworten von Ask oder bei der letzten Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, wenn du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht schon in der Kopfzeile zu sehen sind, etwa vollständige CC-Adressen, BCC oder eine andere Antwortadresse. Wenn es nichts hinzuzufügen gibt, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread werden auch die Nachrichten angezeigt, die vor dem Thread geschrieben wurden. Über den Link einer Aufgabe zur zugehörigen Nachricht kannst du sie ebenfalls hier öffnen. Im Menü **⋮** findest du **In Slack öffnen**.

Unter **Details** findest du Name, Projekt und Bereich (tippe darauf, um etwas zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die zugehörige Nachricht findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ führt ein Link zu deiner letzten Nachricht an die Person, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, über **+** auf dem Handy oder mit `N`) erstellst du eine Aufgabe für alles Mögliche. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, landet die Aufgabe dort, wo sie hingehört, je nachdem, um wen und was es geht. Sie findet auch die E-Mail, auf die sie sich bezieht, selbst wenn diese älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben deine Eingaben und Auswahlen beim nächsten Öffnen erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Nachricht werden sie verworfen.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst auch deine eigene Sprache verwenden. Über das Kalendersymbol findest du Schnellzugriffe und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, zum Beispiel eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, die deine Machine hat. Suche nach Text oder Absender. Bei jedem Ergebnis steht, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der daneben angezeigten Kamera ein Foto aufnehmen. Es sind bis zu 5 Dateien möglich, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und deine Machine liest sie, wenn sie daran arbeitet. Auch Dateien allein reichen aus: Sie erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
