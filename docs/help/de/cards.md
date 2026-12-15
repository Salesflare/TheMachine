---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich betrifft, bereit für dein Okay. Hier erfährst du, was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 3e651ce2a1df592a
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Sache, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben siehst du den letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem, das erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag lang stehen, bis du auf **Verstanden** tippst. Auch dein Handy wird darüber informiert.
- **Für dich**: Alles, was auf dich wartet. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist deine Entscheidung oder Antwort nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder genutzt werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einer Besprechungszusammenfassung oder dem täglichen Überblick, ein Hinweis, dass du nur etwas lesen musst und nichts zu tun ist. Mit **Erledigt** wird die Aufgabe geschlossen.
- **Älter**: Hier sind Aufgaben eingeklappt, zu denen es seit einer Woche nichts Neues gab (siehe unten).
- **Wartet auf andere**: Hier sind Aufgaben eingeklappt, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben, auf die du nicht geantwortet hast, obwohl gefragt wurde, ob sie **Noch nötig?** sind (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Weitere Infos unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neueste zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die offenbar schon erledigt sind, sind mit **Sieht erledigt aus** markiert.

Manchmal steht bei einer vorbereiteten Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit ausgewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Verwendet werden Quellen aus dem jeweiligen Bereich der Aufgabe. Private Quellen bleiben außen vor.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, in der nur versprochen wird, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige Aufgaben und solche, die bis morgen fällig sind, danach Fragen aus deiner Fleet, dann die Nachfassnachrichten eines Board und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und auch, wenn sie erledigt ist. Nur die Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige und bis morgen fällige Aufgaben zuerst, der Rest nach Aktualität. In der Seitenleiste bleibt die Reihenfolge gleich.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die zunehmend unwichtig werden, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie eng du mit den Personen verbunden bist und ob Warten die Lage verschlechtert oder die Sache unwichtiger macht. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, stehen Aufgaben, die eines deiner Ziele voranbringen, vor anderen Aufgaben, die nicht bald fällig sind. Darunter steht **Hilft:** mit dem jeweiligen Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie wieder auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Zeigt eine Nachricht, dass die Arbeit schon vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, bei der nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine deine gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, die auf eine Datei verweist, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die einer bekannten Person aussieht, etwa sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ein deutlicher Hinweis: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, niemals mit dem Namen, den sie verwendet hat. Deine Machine fragt bei einer solchen Nachricht die Person unter der Adresse nach, die du bereits hast, niemals die Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, zum Beispiel auf eine Prüfung oder Antwort, steht **Wartet auf:** mit dem jeweiligen Schritt. Sie bleibt unter **Wartet auf andere** eingeklappt über „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt.

Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, am Tag der Frist, wenn sie später am selben Tag liegt, oder am Morgen nach Ablauf der Frist. Es steht dabei, auf wen sie noch wartet, und die Schaltfläche lautet **Erinnerung verfassen**. Damit erstellst du einen kurzen Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, wird es unter **Details** als **Fertig, wenn** angezeigt. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Danach wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zum Zeitpunkt, an dem du nachfassen solltest, nichts eintrifft, erscheint sie mit **Erinnerung verfassen** wieder. Um zu ändern, was als erledigt gilt, schreib es in den Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit dem, was im zugehörigen Thread vereinbart wurde, etwa dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und nennt, was sie überprüft hat. Weicht etwas ab, wurde deine Zustimmung übersprungen oder ist dein eigener Teil eines Austauschs noch offen, erscheint die Aufgabe mit einer Erklärung wieder.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa einer Antwort an die betreffende Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So gehört eine Antwort immer nur zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, sobald es Zeit ist, nachzufassen. Wenn das Ergebnis dort steht und noch nicht dort stand, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise überprüft. Die Seite wird nur gelesen, wie es jede Besucherin tun würde. Es wird nichts gesendet.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht erreicht ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder. Im Chat stehen dann „Überprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gab, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit zuerst die neuen Aufgaben. Als neu gilt eine Nachricht zur Aufgabe oder etwas, das du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen gerade etwas gesendet wird, bleiben unter „Für dich“. Das gilt auch für wichtige Aufgaben, Aufgaben, bei denen Warten die Lage verschlechtert, Aufgaben, die du versprochen hast, und Aufgaben, die ein Ziel unterstützen, sofern sie nicht an Bedeutung verlieren. **Alle verwerfen** markiert nach einer Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Das geht auch einzeln mit **Nicht nötig**. Mit **Rückgängig** kannst du es rückgängig machen. Gibt es bei einer Aufgabe etwas Neues, erscheint sie wieder unter „Für dich“.

Bei einer Aufgabe, die seit einer Woche niemand angerührt hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt sie offen. Danach wird nicht noch einmal gefragt. Gibt es eine weitere Woche lang keine Antwort, wird die Aufgabe unter „Kommt später zurück“ eingeklappt, und sie wird nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, erscheint sie wieder.

Einmal pro Woche kann es für ein Projekt, bei dem es ruhig geworden ist und nichts offen ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn nichts dich braucht, legt deine Machine eine Pause ein und zeigt eine leere Liste. Während einer Überprüfung wird sie aktiv und zeigt das an. Wenn eine Überprüfung fehlgeschlagen ist oder sich verzögert, steht das in der Zeile. Darunter wird **Jetzt prüfen** angezeigt.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Benachrichtigung zu deiner Machine selbst, etwa dass ein Teil immer wieder neu gestartet wird, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Die Zeile oben in der Liste wechselt auch direkt zur anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die Anzahl der darin erfassten Aufgaben, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung erscheint.

Wenn dort mehr als drei zusätzliche Elemente zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie in einer Zeile mit ihren Namen zusammengefasst. Was dich am dringendsten braucht, steht zuerst. Tippe auf einen Namen, um das jeweilige Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle Elemente zu sehen, auch wenn ihr Name nicht vollständig angezeigt wird. Drei oder weniger Elemente werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Der Zugriff darauf, was sie lesen und senden darf, ändert sich entsprechend. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe den Zugriff auf deinen anderen Bereich braucht, um fortzufahren, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie hervorgegangen ist. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als privat markiert hast, gilt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, gehört von Anfang an zu „Arbeit“.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ entscheidet, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin die Antwort gesendet wird. Eine Antwort geht immer dorthin, wo das Gespräch stattfindet, auch nach einer Verschiebung, sofern du nichts anderes auswählst.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die ihre E-Mail gesendet wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile unter „Für dich“ nacheinander durchgehen, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen** und **Überspringen**.

Mit „Erledigt“ wird die Aufgabe abgeschlossen und die nächste angezeigt. Mit „Rückgängig“ kannst du den Abschluss rückgängig machen. Am Computer sendet die Eingabetaste, was auf dem Bildschirm steht. Mit `C` kannst du Änderungen anfragen, mit `D` die Aufgabe als erledigt markieren, mit `S` sie zurückstellen, mit `→` sie überspringen und mit Esc den Vorgang beenden. Auf der Schaltfläche steht, wie lange die Aufgaben bei deinem Tempo dauern, etwa „2 Min.“ Nichts wird gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Feld geöffnet. Mit Strg+Eingabetaste (⌘Eingabetaste auf einem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Danach werden die Aufgabe, deine Worte und **Wird umgeschrieben…** angezeigt. Mit der Eingabetaste gehst du weiter, während der Text überarbeitet wird. Wenn der neue Entwurf fertig ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wird unter dem Feld eine Änderung vorgeschlagen, tippe darauf, um sie direkt anzufordern.

Auch Aufgaben mit einer Frage an dich gehören zum Durchgang: Mit **Antworten** gibst du deine Antwort. Aufgaben, die noch vorbereitet werden, kommen hinzu, sobald sie fertig sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten aus WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Überprüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30 Uhr, werden Überprüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 Uhr gemeinsam überprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei den Überprüfungen: „Nachts pausiert, wird um 06:30 Uhr nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Überprüfungen wie gewohnt weiter, bis du eine Stunde lang nicht aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Überprüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Überprüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Überprüfung läuft, fehlgeschlagen ist oder sich verzögert. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Überprüfung

Nach einer Überprüfung, bei der neue Nachrichten gelesen wurden, steht oberhalb deiner Aufgaben, was aus allen gelesenen Quellen gefunden wurde, etwa „13 Nachrichten um 16:11 Uhr geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Überprüfung. Aufgaben, die schon auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann sie wartet: „1 Aufgabe bis morgen 08:30 Uhr zurückgestellt“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen zu sehen, jeweils mit dem Symbol des zugehörigen Dienstes: wer geschrieben hat, der Betreff oder die ersten Wörter sowie die neue Aufgabe oder der Grund, warum nichts nötig war, etwa „Nur in Cc, eine Teamkollegin antwortet“ oder „Besprechung für Donnerstag steht bereits“. Für einen Thread wird kein Grund angezeigt, wenn die Überprüfung nur einen unklaren Grund ergeben hat. Tippe auf einen Eintrag, um ihn zusammen mit dem bisherigen Gespräch zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten es in diesem Chat gibt. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Überprüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden im Zusammenhang mitgelesen und auf Versprechen geprüft, gelten aber nicht als neue E-Mails. Die eigenen E-Mails von The Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis auf eine Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Rechnungen, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe steht das zuerst mit Name und Größe, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einem Gespräch im [Posteingang](inbox.md) verknüpft ist, wird das Gespräch ebenfalls zurückgestellt, wenn du die Aufgabe zurückstellst. Wenn du die letzte offene Aufgabe als erledigt markierst, wird auch das Gespräch als erledigt markiert. Wenn du die Aufgabe wieder öffnest oder das Zurückstellen aufhebst, erscheint auch das Gespräch wieder.

Unter **Änderungen anfragen** kannst du angeben, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf fertig ist, was daran geändert werden soll. Wenn du den Text nicht fertig schreibst, bleibt er für später erhalten. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf bleibt sichtbar, verblasst und so geöffnet, wie du ihn verlassen hast. Unter **Deine Änderung wird umgesetzt …** steht, was du angefragt hast, an der Stelle, an der du es eingegeben hast. Mit dem neuen Entwurf erscheint wieder **Senden**. Der neue Entwurf ersetzt den alten. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Erklärung erhalten.

Bei einem vorbereiteten Entwurf wird darunter möglicherweise **Anderer Ansatz** angeboten. Öffne den Eintrag, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

Mit **Als erledigt markieren** wird die Aufgabe abgeschlossen. Am Computer wird die Schaltfläche neben den anderen angezeigt, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer fertigen Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage an dich direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt. In der Nachricht wird **Rückgängig** angezeigt. Wische die Nachricht weg oder ziehe sie mit der Maus aus dem Fenster, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder in einer Besprechung? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine sonstigen Aktivitäten mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die beteiligten Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast. Das gilt für die Konten auf der zugehörigen Arbeits- oder Privatseite. Die Aktivität wird nicht in der Aufgabe angezeigt. Sie gehört zu deinem [Wissensexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird sie entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, etwa das Zurückstellen und bis wann. Wenn sich etwas nicht ändern ließ, etwa ein Fälligkeitsdatum, wird das ebenfalls angegeben.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, [Claude Code oder Codex](hand-to-agent.md), oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa mit „Benenne sie in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** erscheint eine geschlossene Aufgabe wieder. Sie erscheint auch automatisch wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der betreffenden Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie wieder erschienen ist, und sie wird wie eine neue Aufgabe einsortiert. Der Chat wird an der Stelle fortgesetzt, an der du aufgehört hast, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land als Aufgabe mit dem Betrag, Fälligkeitsdatum und den Zahlungsdetails aus der Rechnung erstellt. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht als Aufgabe erstellt. Wenn eine spätere E-Mail die Zahlung bestätigt, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, etwa eine Bestätigung vor einer Besprechung, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wird unter **Erledigt / verworfen** mit dem Hinweis „Nicht mehr nötig“ abgelegt. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für eine Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe schon erledigt ist, etwa weil die Person gefragt wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand nach dem Erstellen des Entwurfs im selben Gespräch geschrieben hat, wird das Senden mit **Senden** angehalten: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe erneut auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** mit „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Erklärung. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben erscheint ein kurzer Tipp mit den wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem erfährst du, dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich The Machine oben unter „Aufgaben“ und nennt die Person, die am längsten auf deine Antwort wartet. Dieser Antwortentwurf wird zuerst erstellt und ist bereit, wenn du eintriffst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen die Personen, um die es geht, die Organisation, wenn es eine gibt (nicht nur, weil jemand dort arbeitet), das Projekt, „Arbeit“ oder „Privat“ und der Zeitpunkt, an dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei einem Namen oder einer Organisation wird das Foto oder Logo angezeigt, sofern der Graph eines hat. Andernfalls werden die Initialen angezeigt. Ein Logo, das in dieser Größe schwer zu erkennen wäre, etwa weiß auf transparentem Hintergrund oder ein breites Wortlogo, wird ebenfalls durch die Initiale ersetzt.

Manchmal weist eine unauffällige Zeile darauf hin, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seither nichts.“ Sie wird angezeigt, wenn der letzte Kontakt schon länger her ist oder unbeantwortet blieb, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, zusammen mit dem Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat wird als Chat angezeigt, den du direkt über das Eingabefeld beantworten kannst. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Beim Entwurf zeigt das Logo, wohin er gesendet wird. So siehst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf Informationen aus einem anderen Gespräch beruht, etwa auf dem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten zum neuesten Beitrag: die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten zur Aufgabe sind in der Unterhaltung, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert und aufgeklappt. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten eingeblendet. Bei einer E-Mail ist der übrige Thread darüber und darunter eingeklappt. **Zurück zur Aufgabe**, mit einem Zurück-Pfeil im Menü **⋮**, schließt die Unterhaltung und zeigt wieder die Aufgabe.

Verwende in einer E-Mail oder WhatsApp-Unterhaltung die Büroklammer, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn das Gespräch in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** es dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie anzuzeigen. Links und Adressen werden als Links dargestellt, nie als reiner `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und darin scrollen, während die Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auch aus der Suche, dem Graph, den Antworten von Ask oder der letzten Überprüfung auf dieselbe Weise geöffnet. Sie ist mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, an das sie gesendet wurde. Unter Android wird sie in der Gmail-App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Angaben, die nicht in der Kopfzeile enthalten sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, werden keine Details angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich (tippe auf einen Eintrag, um ihn zu ändern), deine letzte Notiz und das Ergebnis eines Coding-Agenten. Tippe auf den Titel, um den Chat zu öffnen. Eine erledigte Aufgabe bleibt kompakt. Die ursprüngliche Nachricht findest du unter **Details**.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die betreffende Person mit der Nachricht verknüpft, auf die du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe zu allem Möglichen erstellen. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe anhand der beteiligten Personen und des Themas dem passenden Bereich zugeordnet. Auch ältere E-Mails, auf die sie sich bezieht, werden gefunden.

Wenn du den Vorgang schließt, bevor du die Aufgabe hinzugefügt hast, bleiben dein Text und deine Auswahl für das nächste Mal erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht entfernst du sie.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Über das Kalendersymbol findest du Kurzauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Unternehmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, etwa eine E-Mail, Slack-, Teams-, WhatsApp- oder Telegram-Nachricht oder eine andere Nachricht, auf die The Machine Zugriff hat. Suche nach Text oder Absender. Bei jedem Treffer siehst du, woher die Nachricht stammt, wer sie gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto machen. Bis zu 5 Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe. Deine Machine liest sie, wenn sie an der Aufgabe arbeitet. Auch Dateien allein reichen aus: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
