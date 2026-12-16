---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 89216e783d12a640
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Thema, egal über wie viele Nachrichten es sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben ist ein letzter Schritt, den du bestätigt hast, zum Beispiel ein Formular oder ein Problem, während deiner Abwesenheit erledigt worden. Er bleibt dort, bis du auf **Verstanden** tippst, höchstens einen Tag lang. Dein Handy bekommt ebenfalls Bescheid.
- **Für dich**: Alles, was auf dich wartet, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Auswahl, steht direkt unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einem Meeting-Briefing oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (siehe unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Weitere Infos findest du unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt des Abschlusses, zum Beispiel „Erledigt vor 5 Minuten“. Aufgaben, die offenbar schon erledigt sind, sind mit **Sieht erledigt aus** markiert.

Manchmal steht bei einer vorbereiteten Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, zum Beispiel, warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine gelernt hat. Bei normalen Schritten gibt es keine Notiz. Die Aufgabe verwendet Quellen aus ihrem eigenen Bereich und lässt Quellen aus, die privat bleiben.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, zum Beispiel „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Eine Antwort, die nur die Arbeit verspricht, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen: „Gesendet. Offen gelassen.“ Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du Aufgaben anhand ihres Titels oder der Person, an die sie gingen, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassaktionen eines Boards und schließlich alles Weitere. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. Die Seitenleiste behält dieselbe Reihenfolge bei.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine entscheidet anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie nah du den Personen stehst und ob Warten die Lage verschlimmert oder etwas weniger relevant macht. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Sind [Ziele](dashboard.md) aktiviert, stehen Aufgaben, die eines deiner Ziele voranbringen, vor den anderen nicht bald fälligen Aufgaben. Darunter stehen **Hilft:** und das jeweilige Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste. Deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, die nur eine Antwort erfordert, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei erwähnt wird, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur jemandem ähnelt, den du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, sagt die Aufgabe das ganz deutlich: „Das ist nicht Sam Lee.“ Die Person wird anhand ihrer eigenen Adresse angezeigt, nie anhand des verwendeten Namens. Deine Machine überprüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der betreffende Schritt. Sie wird eingeklappt unter **Wartet auf andere** über „Kommt später zurück“ angezeigt, bis eine neue Nachricht sie wieder hervorholt.

Das gilt auch, nachdem du eine Rückfrage gestellt hast: Die Aufgabe erscheint am Morgen vor der Frist wieder, bei einer Frist später am selben Tag erst zur Frist oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie nennt, auf wen sie noch wartet, und zeigt die Schaltfläche **Erinnerung verfassen**: einen kurzen Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne die Unterhaltung über die Quellenzeile der Aufgabe, um selbst eine Erinnerung zu schreiben. Sobald sie gesendet wurde, wird die Aufgabe wieder unter **Wartet auf andere** abgelegt, bis zur nächsten Prüfung. Wenn du die Antwort schuldest, kann die Aufgabe nach Eingang der Antwort nach **Erledigt** verschoben werden. Eine Antwort, die nur die Arbeit verspricht, lässt sie offen.

Wenn eine Aufgabe ein Ergebnis betrifft, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis geschlossen und **Rückgängig** angezeigt. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts eingeht, erscheint sie wieder mit **Erinnerung verfassen**. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, prüft deine Machine das Ergebnis anhand der Absprachen im zugehörigen Thread, etwa Preis, Text oder gesendeten Link. Sie schließt die Aufgabe nur, wenn alles übereinstimmt, und sagt dir, was sie geprüft hat. Wenn etwas abweicht, die andere Person dein Okay übersprungen hat oder dein eigener Teil eines Tauschs noch offen ist, erscheint die Aufgabe wieder und nennt den Grund.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an die andere Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So wird aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa ein Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufassen. Wenn das Ergebnis dort zu sehen ist und noch nicht zu sehen war, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Die Machine liest die Seite nur, wie alle Besucherinnen und Besucher, und sendet nie etwas.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls erscheint die Aufgabe wie zuvor wieder, mit „Geprüft“ oder „Konnte nicht geöffnet werden“ und der Seite im Chat.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wird von „Für dich“ nach **Älter** verschoben. So stehen nach ein paar Tagen Abwesenheit die neuen Aufgaben zuerst. „Nichts Neues“ heißt: keine neue Nachricht und nichts, was du damit gemacht hast, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur das Öffnen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben mit einer ausstehenden Sendung bleiben unter „Für dich“. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, die du versprochen hast, und Aufgaben, die ein Ziel unterstützen, außer wenn sie an Bedeutung verlieren. Mit **Alle verwerfen** markierst du nach einmaliger Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Mit **Nicht nötig** geht das einzeln. **Rückgängig** macht die Aktion rückgängig. Wenn es bei einer Aufgabe etwas Neues gibt, erscheint sie wieder unter „Für dich“.

Eine Aufgabe, die eine Woche lang niemand angerührt hat, fragt einmal **Noch nötig?**. Mit **Nicht nötig** wird sie geschlossen. **Rückgängig** macht das rückgängig. Mit **Behalten** bleibt sie bestehen und fragt nie wieder nach. Wenn eine weitere Woche lang keine Antwort kommt, wird sie unter „Kommt später zurück“ abgelegt. Sie wird dann nicht mehr auf dem App-Symbol und in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht sendest, sie bearbeitest oder zurückstellst oder eine neue Nachricht eingeht, erscheint sie wieder.

Ein Projekt, zu dem es eine Woche lang nichts gab und bei dem keine Aufgaben offen sind, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt bekommen, höchstens drei pro Woche. Weitere Infos findest du unter [Projekte](projects.md).

Wenn dich nichts braucht, ruht deine Machine und die Liste bleibt leer. Während sie prüft, wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlschlägt oder verspätet ist, steht das in der Zeile und darunter wird **Jetzt prüfen** angezeigt.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ aktiviert ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung zu deiner Machine selbst, etwa über einen Teil, der ständig neu startet, gehört weder zu Arbeit noch zu Privat und erscheint nur unter „Alle“.

Über die Zeile ganz oben kannst du auch direkt zur jeweils anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben auf der Liste stehen deine letzte morgendliche oder abendliche Zusammenfassung und die Anzahl der darin erfassten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen, und mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung erscheint.

Wenn mehr als drei zusätzliche Einträge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie zu einer Zeile mit ihren Namen zusammengefasst. Was dich am meisten braucht, steht zuerst. Tippe auf einen Namen, um den Eintrag zu öffnen, oder auf **Alle** mit der Anzahl, um alle anzuzeigen, auch wenn nicht alle Namen hineinpassen. Bei drei oder weniger Einträgen werden sie wie gewohnt angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: Was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Weitere Infos findest du unter [Aufgaben zu einem Projekt](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Welche Inhalte sie lesen und von wo sie senden kann, ändert sich entsprechend. Mit **Rückgängig** in der Notiz verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort liegen, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch dem passenden Bereich zugeordnet, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann die Nachrichten, aus denen sie entstanden ist, immer lesen. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeitskonto, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für ein anderes Unternehmen von dir gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe über dein Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Nachricht von einem Kunden auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zur Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nicht, wohin sie antwortet. Eine Antwort geht immer dorthin, wo sich die Unterhaltung befindet, auch nach dem Verschieben, sofern du keinen anderen Weg auswählst.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die ihre E-Mail gesendet wurde, und erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von „Für dich“ sie nacheinander in der Reihenfolge der Liste durch, jeweils mit dem vollständigen Entwurf und den Optionen **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

Mit „Erledigt“ und „Nicht nötig“ wird die Aufgabe geschlossen und die nächste angezeigt. Mit „Rückgängig“ kannst du das rückgängig machen. Auf dem Computer startet `O` die Aufgabe. Mit der Eingabetaste sendest du, was auf dem Bildschirm steht. `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` kehrt zu einer übersprungenen Aufgabe zurück, `Z` macht die letzte Aktion rückgängig und Esc beendet den Vorgang. Jede Schaltfläche zeigt ihre Taste an. Die Schaltfläche gibt an, wie lange die Aufgaben in deinem Tempo dauern, etwa „2 Min.“. Nichts wird gesendet, bevor du es freigibst.

**Änderungen anfragen** öffnet ein Eingabefeld anstelle der Schaltflächen. Mit Strg+Eingabe (⌘Eingabe auf dem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deinen Text. Mit der Eingabetaste fährst du fort, während der Entwurf neu geschrieben wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchgangs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Eine Aufgabe, die dir eine Frage stellt, ist ebenfalls Teil des Durchgangs: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle paar Minuten jede Quelle, Tag und Nacht. Neue Nachrichten aus WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, werden Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen „Über Nacht pausiert, Aufholen um 06:30“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht da warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn keine Aufgaben offen sind, tippe auf die Zeile deiner Machine, um sie mit **Details** anzuzeigen. Dadurch werden die Prüfungen unter Verbindungen geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile mit den Ergebnissen aus allen gelesenen Quellen, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Die Zeile bezieht sich nur auf diese Prüfung. Aufgaben, die schon auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe bis zu einem geeigneteren Zeitpunkt warten muss, etwa bis zur morgendlichen Zusammenfassung, steht dort, wie lange: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Meeting für Donnerstag steht bereits“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn mit dem Kontext zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgeführt ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen hin gelesen, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Korrektur, werden nie gelesen oder aufgeführt. E-Mails zu Abrechnung, Testzeitraum oder Einladungen werden wie gewohnt gelesen.

## Die Schaltflächen

Eine Aufgabe zeigt den nächsten Schritt, zum Beispiel **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben steht **Zurückstellen**. Weitere Infos findest du unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht geht. Bei einer Gruppe stehen zuerst ein Hinweis, ihr Name und die Anzahl der Mitglieder, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, sobald die letzte offene Aufgabe als erledigt markiert wird. Wenn du die Aufgabe wieder öffnest, erscheint auch die Unterhaltung wieder. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nie zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was daran geändert werden soll. Wenn du den Text nicht abschickst, bleibt er erhalten, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf bleibt sichtbar, verblasst und offen, so wie du ihn verlassen hast. Deine Änderungswünsche stehen unter **Deine Änderung wird umgesetzt …** an der Stelle, an der du sie eingegeben hast. Mit dem neuen Entwurf erscheint **Senden** wieder und ersetzt den alten Entwurf. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung bestehen.

Bei einem vorbereiteten Entwurf wird darunter eventuell **Anderer Ansatz** angeboten. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Auf dem Computer steht die Schaltfläche zusammen mit den anderen, wenn sie in eine Zeile passen. Auf dem Handy ist sie bei einer fertigen Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt und die Nachricht mit **Rückgängig** angezeigt. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Liste, um sie früher zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktionen mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die beteiligten Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, über die Konten des Arbeits- oder Privatbereichs der Aufgabe. Das wird nicht bei der Aufgabe angezeigt. Es gehört zu deinem [Wissensexport](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, zum Beispiel eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls angegeben.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, an [Claude Code oder Codex](hand-to-agent.md) oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Du kannst optional einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel: „Benenne sie in … um.“ Der Titel bleibt erhalten.

Mit **Wieder öffnen** erscheint eine geschlossene Aufgabe wieder. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit Betrag, Fälligkeitsdatum und den Zahlungsdetails auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder hinterlegter Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail die Zahlung bestätigt, zum Beispiel vom Absender, der den Zahlungseingang bestätigt, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt relevant ist, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** als „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und Ja gesagt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand anderes nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Tippe noch einmal auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa wenn eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wird, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die noch relevant ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ abgelegt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp erklärt, wie die wichtigsten Schritte funktionieren: **Änderungen anfragen** und **Nicht nötig** sowie der Hinweis, dass nichts gesendet wird, bevor du auf **Senden** tippst. Der Tipp wird dauerhaft ausgeblendet, sobald du die Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben in „Aufgaben“ eine Nachricht und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie bereit ist, wenn du kommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, die Organisation, wenn die Aufgabe eine betrifft, aber nicht nur deshalb, weil jemand dort arbeitet, das Projekt, Arbeit oder Privat und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Namen und Organisationen wird das Foto oder Logo angezeigt, falls der Graph eines hat. Andernfalls erscheinen die Initialen. Wenn ein Logo in dieser Größe schwer zu erkennen wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breites Wortlogo, wird stattdessen ebenfalls die Initiale angezeigt.

Manchmal steht in einer unaufdringlichen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Das wird angezeigt, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist. Außerdem werden nicht verbundene Kanäle wie WhatsApp genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer helleren Zeile, von welcher Nachricht er stammt, neben dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Beim Entwurf ist das Logo des Zielorts zu sehen, damit du sofort erkennst, ob es sich um eine Slack-Antwort oder eine E-Mail handelt.

Wenn der Entwurf auf dem Beitrag einer anderen Person an anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, zum Beispiel „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Sie wird entfernt, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, mit den ältesten Nachrichten zuerst: die Nachrichten vor der Nachricht, um die es in der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten wie in der App rechts.

Nachrichten zur Aufgabe sind im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert und geöffnet. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. In einer E-Mail wird der Rest des Threads darüber und darunter eingeklappt angezeigt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du die Büroklammer verwenden, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Weitere Infos findest du unter [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung im Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nicht als reiner `<mailto:…>`-Text.

Du kannst eine E-Mail lesen und durch sie scrollen, während die Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ (oder „Neue Nachrichten“) markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail in dem Gmail-Konto, in dem sie eingegangen ist. Auf Android wird die Gmail-App geöffnet, wenn sie installiert ist.

Unter **Details** einer E-Mail werden nur Informationen angezeigt, die nicht bereits in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine andere Antwortadresse. Gibt es nichts hinzuzufügen, wird nichts angezeigt.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Außerdem findest du dort deine letzte Notiz und das Ergebnis eines Coding-Agents. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die Nachricht, aus der sie entstand, steht unter **Details**.

Eine Aufgabe mit dem Hinweis „Wartet auf“ verlinkt deine letzte Nachricht an die andere Person, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf dem Computer, **+** auf dem Handy oder `N`) kannst du eine Aufgabe zu allem erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Sie findet auch die zugehörige E-Mail, selbst wenn sie schon älter ist.

Wenn du die Aufgabe schließt, bevor du sie hinzufügst, sind dein Text und deine Auswahl beim nächsten Mal noch da. Dateien bleiben nicht erhalten. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Das Kalendersymbol bietet Schnelloptionen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt regelmäßig wieder. Weitere Infos findest du unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht: eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, auf die The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf dem Handy kannst du mit der Kamera daneben ein Foto machen. Wie im Chat sind bis zu 5 Dateien möglich (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und The Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt anhand einer PDF- oder Textdatei die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
