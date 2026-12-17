---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Okay. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: ff58b83e24d08ef0
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Angelegenheit, egal über wie viele Nachrichten sie sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Pitch, um den niemand gebeten hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wird ein letzter Schritt angezeigt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, der erledigt wurde, während du weg warst. Er bleibt höchstens einen Tag dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, was auf dich wartet, zuerst das, was bis morgen fällig ist. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist bereit, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst ist deine Entscheidung oder Antwort nötig; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder, bei einer Besprechungszusammenfassung oder der täglichen Zusammenfassung, ein Hinweis, dass du sie nur lesen musst und nichts zu tun ist (**Erledigt** schließt sie).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (weiter unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, neueste zuerst, mit dem Zeitpunkt des Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe einen kurzen Hinweis zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine daraus gelernt hat. Bei normalen Schritten gibt es keinen Hinweis. Dafür werden Quellen aus dem jeweiligen Bereich der Aufgabe verwendet, private Quellen bleiben außen vor.

Nach dem Senden steht in einem kurzen Hinweis, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach Erledigt verschoben.“ oder „Gesendet. Bis Mo. nach Später verschoben.“ Wenn deine Antwort noch geprüft werden muss, steht bei der Aufgabe „Gesendet. Es wird geprüft, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, in der du die Arbeit nur versprichst, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. Im Sendehinweis steht warum. **Öffnen** bringt dich zur Aufgabe. Über die Suche findest du sie nach Titel oder Empfänger, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen zuerst überfällige oder bis morgen fällige Aufgaben, der Rest ist nach Neuigkeit sortiert. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die ihren Zweck verlieren, stehen ganz unten. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ob du ein Versprechen gegeben hast, ob diese Woche eine Frist ansteht, wie nah du den beteiligten Personen stehst und ob sich die Sache durch Warten verschlimmert oder an Relevanz verliert. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben ohne baldige Fälligkeit. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine ein Anzeichen dafür gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht zeigt, dass die Arbeit erledigt ist, wird die Aufgabe nach einem Tag automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Andernfalls wartet sie auf **Als erledigt markieren**.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, bei der nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei als angehängt erwähnt wird, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer Person aussieht, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe klar und deutlich: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der Person, die geschrieben hat.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der nächste Schritt. Sie bleibt eingeklappt unter **Wartet auf andere**, über „Kommt später zurück“, bis eine neue Nachricht sie wieder hervorholt.

Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, wenn diese später am selben Tag liegt, oder am nächsten Morgen, wenn die Frist bereits verstrichen ist. Sie nennt, auf wen sie noch wartet, und die Schaltfläche lautet **Erinnerung verfassen**: ein kurzer Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, um selbst eine Erinnerung zu schreiben. Sobald sie gesendet wurde, wandert die Aufgabe zurück zu **Wartet auf andere**, bis zur nächsten Prüfung. Wenn du mit der Antwort an der Reihe warst, kann die Aufgabe zu **Erledigt** wechseln, sobald deine Antwort die Sache klärt. Eine Antwort, in der du die Arbeit nur versprichst, lässt sie offen.

Wenn eine Aufgabe ein Ergebnis betrifft, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, steht es unter **Details** bei **Fertig, wenn**. Wenn du deinen Teil sendest, wird die Aufgabe nicht geschlossen. Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis bestätigt. Dann wird sie automatisch mit dem Ergebnis geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts kommt, erscheint sie mit **Erinnerung verfassen** wieder. Sag im Chat, wenn du ändern möchtest, was als erledigt gilt.

Bevor sie geschlossen wird, gleicht deine Machine das Ergebnis mit dem ab, was im Thread vereinbart wurde, etwa dem Preis, Text oder Link, den du geschickt hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und sagt, was sie geprüft hat. Wenn etwas abweicht, deine Zustimmung übergangen wurde oder dein eigener Teil eines Tauschs noch offen ist, erscheint die Aufgabe wieder und nennt den Grund.

Wenn die Antwort bereits zu einer anderen Aufgabe gehört, etwa zu einer Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere Aufgabe. So gehört eine Antwort immer nur zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine diese Seite, wenn es Zeit ist, nachzufragen. Wenn das Ergebnis dort steht und noch nicht dort stand, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise geprüft. Deine Machine liest die Seite nur wie jeder andere Besucher und sendet nichts.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch bevorsteht, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, zu der es seit einer Woche nichts Neues gibt, wechselt von „Für dich“ zu **Älter**, damit neue Aufgaben nach ein paar Tagen Abwesenheit zuerst kommen. Als „nichts Neues“ zählen keine neue Nachricht zur Aufgabe und keine Aktion von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Das bloße Öffnen zählt nicht.

Dringende und bald fällige Aufgaben sowie Aufgaben, bei denen etwas gesendet wird, bleiben unter „Für dich“. Dasselbe gilt für wichtige Aufgaben, Aufgaben, die sich durchs Warten verschlimmern, Aufgaben mit einem Versprechen von dir und Aufgaben, die einem Ziel helfen, sofern sie nicht ihren Zweck verlieren. Mit **Alle verwerfen** markierst du nach einer Bestätigung alle Aufgaben unter „Älter“ als nicht nötig. Das geht auch einzeln über **Nicht nötig**. Mit **Rückgängig** kannst du es rückgängig machen. Sobald es bei einer Aufgabe etwas Neues gibt, erscheint sie wieder unter „Für dich“.

Bei einer Aufgabe, die eine Woche lang niemand angefasst hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. **Behalten** behält sie bei und die Frage wird nicht erneut gestellt. Wenn eine weitere Woche keine Antwort kommt, wird die Aufgabe unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht eingeht, kommt sie wieder zurück.

Ein Projekt, bei dem es eine Woche lang ruhig war und keine offene Aufgabe mehr besteht, kann einmal pro Woche eine Aufgabe mit einem konkreten nächsten Schritt erhalten. Das passiert höchstens dreimal pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine Pause und deine Liste bleibt leer. Während einer Prüfung wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht das in der Zeile und darunter erscheint **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung, die deine Machine selbst betrifft, etwa ein Teil, das immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und erscheint nur unter „Alle“.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln: Unter **Nur privat** tippst du auf **Arbeit** oder **Alle anzeigen**.

Die Zeile oben in der Liste zeigt den Titel deiner letzten morgendlichen oder abendlichen Zusammenfassung und was darin gezählt wurde, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie überall einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf all deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn oben mehr als drei zusätzliche Dinge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie zu einer Zeile mit ihren Namen zusammengefasst. Was dich am meisten braucht, steht zuerst. Tippe auf einen Namen, um das Element zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu sehen, auch wenn ein Name nicht in die Zeile passt. Bei drei oder weniger bleiben sie unverändert sichtbar. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie eingeklappt.

Wenn es keine aktuelle Zusammenfassung gibt, steht dort **Heute bisher**: was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die ausgewählte Ansicht.

Bei einer Aufgabe zu einem Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Welche Nachrichten deine Machine lesen und senden darf, wird mitverschoben. Mit **Rückgängig** im Hinweis verschiebst du sie zurück.

Wenn eine Aufgabe deinen anderen Bereich benötigt und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von „Arbeit“ oder „Privat“ hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu „Arbeit“ noch zu „Privat“ und bleibt privat.

Eine Aufgabe kann immer die Nachrichten lesen, aus denen sie entstanden ist. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie über **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeitskonto, das du als privat markiert hast, zählt als privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Nachricht von einem Kunden über WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu einer Arbeitssache, ist von Anfang an Arbeit.

Eine Aufgabe, die du selbst verschoben oder zugeordnet hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ bestimmt, wo eine Aufgabe erscheint und mit wem sie geteilt wird, aber nie, wohin sie antwortet: Eine Antwort geht immer dorthin, wo sich die Unterhaltung befindet, auch nach einem Verschieben, es sei denn, du wählst einen anderen Weg.

Eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse aus, an die die E-Mail geschickt wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von „Für dich“ sie nacheinander durch, einzeln und in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

Mit „Erledigt“ und „Nicht nötig“ schließt du die Aufgabe und gehst weiter. Du kannst das mit „Rückgängig“ rückgängig machen. Auf einem Computer startet `O` den Durchlauf. Mit Enter sendest du, was auf dem Bildschirm steht, mit `C` fragst du Änderungen an, mit `D` markierst du die Aufgabe als erledigt, mit `S` stellst du sie zurück, mit `N` markierst du sie als nicht nötig, mit `→` überspringst du sie, mit `←` gehst du zu einer übersprungenen Aufgabe zurück, mit `Z` machst du etwas rückgängig und mit Esc stoppst du den Durchlauf. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt an, wie lange die Aufgaben bei deinem Tempo dauern, etwa „2 Min.“ Es wird nichts gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird ein Eingabefeld anstelle der Schaltflächen geöffnet. Mit Ctrl+Enter (⌘Enter auf dem Mac) sendest du deine Eingabe. Mit Esc kehrst du zur Aufgabe zurück. Danach wird bei der Aufgabe **Wird umgeschrieben…** mit deinen Worten angezeigt. Mit Enter geht es weiter, während deine Eingabe umgesetzt wird. Sobald der neue Entwurf bereit ist, erscheint er am Ende des Durchlaufs mit der Markierung **Neuer Entwurf**.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie direkt anzufordern.

Auch eine Aufgabe, die dir eine Frage stellt, ist Teil des Durchlaufs: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest alle paar Minuten jede Quelle, Tag und Nacht. Neue Nachrichten aus WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Die eingegangenen Nachrichten werden geprüft, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Quittungen werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter „Verbindungen“ steht bei den Prüfungen: „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, etwas eingibst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht mehr aktiv warst. **Jetzt prüfen** startet immer sofort eine Prüfung.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu sehen. Dadurch werden die Prüfungen unter „Verbindungen“ geöffnet. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**: Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben eine Zeile mit den Ergebnissen aus allen gelesenen Quellen, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben davon unberührt. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dabei, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol der jeweiligen Quelle zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter sowie die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in Cc, ein Teammitglied antwortet“ oder „Besprechung für Donnerstag steht bereits“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen unklaren Grund ergeben hat. Tippe auf einen Eintrag, um ihn mit dem zu lesen, was davor und danach gesagt wurde.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl hinter einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits aufgelistet ist, wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden als Kontext und auf Versprechen geprüft, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Rechnungen, deiner Testphase oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht geht. Bei einer Gruppe stehen zuerst der Gruppentyp, der Name und die Anzahl der Mitglieder, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe abschließt. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nie zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie etwas erledigt werden soll oder, sobald ein Entwurf bereit ist, was darin geändert werden soll. Wenn du die Eingabe noch nicht abgeschickt hast, bleibt sie erhalten, wenn du zurückkommst. Mit **Abbrechen** wird sie verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf bleibt sichtbar, ausgegraut und so geöffnet, wie du ihn verlassen hast. Das Eingabefeld schließt sich. Unter **Deine Änderung wird umgesetzt …** steht, was du angefragt hast. **Senden** erscheint mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Bei einem vorbereiteten Entwurf wird möglicherweise darunter **Anderer Ansatz** angeboten. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Sache erledigt ist. Auf einem Computer steht die Schaltfläche bei den anderen, wenn alle in eine Zeile passen. Auf einem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe, die dir eine Frage stellt, direkt sichtbar. Sonst findest du sie oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt. In der Meldung kannst du das mit **Rückgängig** rückgängig machen. Wische die Meldung weg oder ziehe sie mit der Maus zur Seite, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe woanders erledigt, etwa mit einer Antwort in Gmail oder Slack oder in einer Besprechung? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktionen mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die beteiligten Personen oder eine Besprechung mit ihnen, an der du teilgenommen hast, in den Konten für „Arbeit“ oder „Privat“. Das wird nicht bei der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn die Aufgabe auf andere Weise erledigt werden soll, sag es im **Chat**. In der Antwort wird nur genannt, was sich geändert hat, etwa dass die Aufgabe zurückgestellt wurde und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einem Teammitglied, [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in regelmäßigen Abständen wieder](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat der Aufgabe danach fragen, etwa mit „Benenne sie um in …“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** kommt eine geschlossene Aufgabe zurück. Sie kommt auch automatisch wieder, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückgekommen ist, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird aus jedem Land zu einer Aufgabe mit dem Betrag, dem Fälligkeitsdatum und den Zahlungsdetails auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder mit einer gespeicherten Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig ist, etwa eine Bestätigung vor einer Besprechung, wird danach automatisch geschlossen. Sie erscheint unter **Erledigt / verworfen** als „Nicht mehr nötig“. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Sache bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Wenn jemand nach Erstellung deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Eine Antwort, die du über **Lesen** sendest, zählt zur selben Aufgabe. Drücke erneut auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Bei deinen ersten Aufgaben wird ein kurzer Tipp mit den wichtigsten Aktionen angezeigt: **Änderungen anfragen** und **Nicht nötig**. Außerdem wird darauf hingewiesen, dass erst dann etwas gesendet wird, wenn du auf **Senden** tippst. Ein Tipp verschwindet dauerhaft, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben auf der Seite „Aufgaben“ eine Nachricht und nennt, wer am längsten auf deine Antwort wartet. Diese Antwort wird zuerst als Entwurf vorbereitet, damit sie bereit ist, wenn du ankommst.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht, um wen es geht, welche Organisation beteiligt ist, wenn es um eine geht, aber nicht allein deshalb, weil jemand dort arbeitet, das Projekt, „Arbeit“ oder „Privat“ und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Bei Personen- und Organisationsnamen wird das Foto oder Logo angezeigt, wenn im Graph eines vorhanden ist. Andernfalls werden die Initialen verwendet. Ein Logo, das in dieser Größe schwer zu erkennen wäre, etwa weiß auf transparentem Hintergrund oder ein breites Schriftlogo, wird ebenfalls durch die Initiale ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail; seitdem nichts“. Sie erscheint, wenn der letzte Austausch mit der Person schon länger zurückliegt oder unbeantwortet ist. Außerdem werden nicht verbundene Kanäle genannt, etwa WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die entsprechende Verbindung.

Der Titel beschreibt, was zu tun ist. Er ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, mit dem Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Bei einem Chat kannst du direkt im Chat antworten und die Eingabezeile verwenden. Eine E-Mail wird als Thread angezeigt, darunter mit **Antworten**. Der Entwurf zeigt das Logo des Ziels, damit du sofort siehst, ob du auf eine Slack-Nachricht oder eine E-Mail antwortest.

Wenn der Entwurf auf einer Eingabe von anderer Stelle beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basierend auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Der Hinweis verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten zum neuesten Beitrag: erst die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, dann die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Nachrichten zur Aufgabe sind mit „Diese Aufgabe“ markiert und geöffnet sichtbar, im Chat und im E-Mail-Thread. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail ist der Rest des Threads ober- und unterhalb eingeklappt. Mit **Zurück zur Aufgabe**, markiert durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Unterhaltung und kehrst zur Aufgabe zurück.

Verwende in einer E-Mail- oder WhatsApp-Unterhaltung die Büroklammer, füge einen Screenshot in die Antwort ein oder ziehe Dateien auf die Unterhaltung. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Verwende die Zurück-Schaltfläche deines Browsers, um zur Aufgabe zurückzukehren.

In einer Nur-Text-E-Mail werden ältere Nachrichten, die zitiert werden, wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links dargestellt, nie als reiner `<mailto:…>`-Text.

Lies und scrolle durch eine E-Mail, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auf dieselbe Weise aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung geöffnet. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, in dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, falls du sie installiert hast.

Unter **Details** einer E-Mail werden nur Informationen angezeigt, die nicht bereits in der Kopfzeile stehen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, bleibt der Bereich leer.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die entsprechende Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen Name, Projekt und Bereich der Aufgabe. Tippe auf einen Eintrag, um ihn zu ändern. Außerdem findest du dort deine letzte Notiz und das Ergebnis eines Coding-Agenten. Über den Titel wird der Chat geöffnet. Eine erledigte Aufgabe bleibt kurz. Die zugehörige Nachricht findest du unter **Details**.

Werte in eigenen Codefeldern haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren landet nur der Wert in der Zwischenablage, einschließlich seiner Zeilenumbrüche.

Bei einer Aufgabe mit „Wartet auf“ ist deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest: „E-Mail an Pat · Di.“

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (unter **Suchen** auf einem Computer, über **+** auf einem Handy oder mit `N`) erstellst du eine Aufgabe für alles Mögliche. Beim Erstellen wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird die Aufgabe dem passenden Bereich zugeordnet, je nachdem, um wen und was es geht. Außerdem wird die E-Mail gefunden, auf die sich die Aufgabe bezieht, auch wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzugefügt hast, bleiben deine Eingaben und Auswahlmöglichkeiten für das nächste Mal erhalten. Dateien bleiben nicht erhalten. Mit **Verwerfen** im Nachrichtenfeld werden sie gelöscht.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner Sprache. Über das Kalendersymbol kannst du Vorschläge auswählen oder auf **Datum wählen** tippen.
- **Wiederholt sich**: Die Aufgabe kommt in regelmäßigen Abständen wieder. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe bis zu 5 Personen oder Unternehmen, um die es geht.
- Nachrichtensymbol: Hänge die Nachricht an, um die es geht, etwa eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder andere Nachricht, auf die deine Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis wird angezeigt, woher es stammt, wer es gesendet hat und wann.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Du kannst bis zu 5 Dateien hinzufügen, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei.

Die Dateien bleiben bei der Aufgabe und deine Machine liest sie, wenn sie daran arbeitet. Dateien allein reichen aus: Deine Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
