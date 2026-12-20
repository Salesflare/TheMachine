---
title: Aufgaben
area: cards
summary: Eine Aufgabe pro Sache, die dich braucht, bereit für dein Ja. Hier erfährst du, was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: d2499e3d78ce8494
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Pro Anliegen eine Aufgabe, egal über wie viele Nachrichten es sich erstreckt.

Ein Chat, auf den du schon geantwortet hast, ein Supportgespräch, um das sich dein Team kümmert, oder ein Angebot, nach dem niemand gefragt hat, bleibt normalerweise von deiner Liste fern.

## Wo Aufgaben zu finden sind

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Oben findest du den letzten Schritt, den du bestätigt hast, etwa ein Formular oder ein Problem, das erledigt wurde, während du nicht da warst. Er bleibt höchstens einen Tag lang stehen, bis du auf **Verstanden** tippst. Auch auf deinem Handy bekommst du Bescheid.
- **Für dich**: Alles, worauf du reagieren musst. Was bis morgen fällig ist, steht zuerst. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig. Mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst brauchst du eine Entscheidung oder Antwort. Wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, zum Beispiel einen Preis, eine Information oder eine Auswahl, steht unter dem Titel, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass du die Aufgabe nur lesen musst. Es gibt nichts zu tun (**Erledigt** blendet sie aus).
- **Älter**: Eingeklappte Aufgaben, zu denen es seit einer Woche nichts Neues gibt (weiter unten).
- **Wartet auf andere**: Eingeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (weiter unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (weiter unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Mehr dazu unter [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt ihres Abschlusses, zum Beispiel „Vor 5 Minuten erledigt“. Aufgaben, die bereits erledigt zu sein scheinen, sind mit **Sieht erledigt aus** gekennzeichnet.

Manchmal steht bei einer vorbereiteten Aufgabe eine kurze Notiz zu einer Entscheidung deiner Machine, etwa warum sie eine andere Uhrzeit gewählt hat. Tippe auf die Notiz, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine daraus gelernt hat. Bei gewöhnlichen Schritten gibt es keine Notiz. Es werden Quellen aus dem Bereich der Aufgabe verwendet, private Quellen bleiben außen vor.

Nach dem Senden steht in einer kurzen Notiz, wohin die Aufgabe verschoben wurde, etwa „Gesendet. Nach ‚Erledigt‘ verschoben.“ oder „Gesendet. Bis Montag auf später verschoben.“ Wenn deine Antwort überprüft werden muss, steht bei der Aufgabe „Gesendet. Prüfe, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, in der du nur versprichst, die Arbeit zu erledigen, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. In der Sendebestätigung steht warum. Mit **Öffnen** gelangst du zur Aufgabe. Über die Suche findest du sie anhand des Titels oder der Person, an die sie ging, auch unter „Später“ und „Erledigt“.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, danach Nachfassnachrichten eines Boards und schließlich der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen überfällige oder bis morgen fällige Aufgaben zuerst, danach die neuesten. Die Seitenleiste zeigt dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben kommen die wichtigsten. Aufgaben, die an Bedeutung verlieren, stehen ganz unten. Deine Machine entscheidet anhand dessen, was sie bereits weiß: wie wichtig die Aufgabe ist, ob du etwas versprochen hast, ob diese Woche eine Frist ansteht, wie nah du den Personen stehst und ob Abwarten die Lage verschlimmert oder die Aufgabe weniger relevant macht. Du musst nichts einstellen und es entstehen keine zusätzlichen KI-Kosten.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben, die nicht bald fällig sind. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine einen Hinweis darauf gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, kannst du sie mit **Wieder öffnen** zurück auf deine Liste setzen. Deine Machine lernt daraus. Diese Aufgaben werden nie als überfällig angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** auswählst.

Wenn eine Nachricht zeigt, dass die Arbeit bereits vor der geplanten ersten Benachrichtigung erledigt wurde, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, für die nur eine Antwort nötig ist, wird automatisch geschlossen, wenn deine Machine die von dir gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei als angehängt bezeichnet wird, obwohl keine angehängt ist, reicht nicht zum Schließen.

Wenn eine Nachricht von einer Adresse kommt, die nur so aussieht, als gehöre sie einer Person, die du kennst, etwa sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe deutlich: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer tatsächlichen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine überprüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, und nie bei der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** mit dem nächsten Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der nächste Prüfzeitpunkt sie zurückbringt. Wenn du nur auf eine Antwort warten möchtest, bitte im Chat der Aufgabe darum, keine Erinnerung zu senden.

Eine Aufgabe, die auf ein bestimmtes Datum wartet, wird unter **Kommt später zurück** angezeigt. Dort steht auch, wann sie wiederkommt. Wenn deine Machine eine Prüfung versprochen hat, führt sie sie dann durch und bringt das Ergebnis zurück. Mehr dazu unter [Zurückstellen](snooze.md).

Dasselbe gilt, nachdem du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor dem Abgabetermin zurück, am Abgabetermin selbst, wenn dieser noch heute ist, oder am nächsten Morgen, wenn der Termin schon vorbei ist. Sie nennt die Person, auf die sie noch wartet, und zeigt die Schaltfläche **Erinnerung verfassen**. Damit erstellst du einen kurzen Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung findest du unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, um selbst eine Erinnerung zu verfassen. Sobald sie gesendet wurde, kehrt die Aufgabe bis zur nächsten Prüfung zu **Wartet auf andere** zurück. Wenn du mit deiner Antwort an der Reihe warst, kann die Aufgabe zu **Erledigt** wechseln, sobald die Antwort das Anliegen klärt. Eine Antwort, in der die Arbeit nur versprochen wird, lässt die Aufgabe offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern muss, etwa einen unterschriebenen Vertrag, steht unter **Details**, wann sie **Fertig, wenn** ist. Wenn du deinen Teil erledigt hast, wird die Aufgabe nicht geschlossen. Sie bleibt unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie mit dem Ergebnis und **Rückgängig** automatisch geschlossen. Wenn bis zum Zeitpunkt, an dem du nachhaken solltest, nichts kommt, kehrt sie mit **Erinnerung verfassen** zurück. Sag im Chat, wenn etwas anderes als erledigt gelten soll.

Bevor sie geschlossen wird, vergleicht deine Machine das Ergebnis mit der Vereinbarung im zugehörigen Thread, etwa mit dem Preis, dem Text oder dem Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und nennt, was sie geprüft hat. Wenn etwas abweicht, deine Zustimmung übersprungen wurde oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, etwa als Antwort an die Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So entsteht aus einer Antwort nur eine Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa in einem Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufragen. Wenn das Ergebnis dort zu sehen ist und noch nicht angezeigt wurde, als die Aufgabe zu warten begann, wird es vor dem Schließen auf dieselbe Weise überprüft. Deine Machine liest die Seite nur, wie jede andere Besucherin auch, und sendet nie etwas.

Wenn das Ergebnis nicht auf der Seite zu sehen ist und der Abgabetermin noch bevorsteht, liest deine Machine die Seite am Morgen nach dem Termin noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Überprüft“ oder „Konnte nicht geöffnet werden“ sowie die Seite.

Eine Aufgabe, zu der es eine Woche lang nichts Neues gibt, wechselt von „Für dich“ zu **Älter**. So stehen Aufgaben, die nach ein paar Tagen Abwesenheit neu sind, zuerst. „Nichts Neues“ bedeutet: Es gab keine neue Nachricht und du hast nichts an der Aufgabe getan, etwa eine Chatnachricht gesendet, etwas bearbeitet oder die Aufgabe zurückgestellt. Sie nur anzusehen zählt nicht.

Dringende Aufgaben, bald fällige Aufgaben und Aufgaben, bei denen etwas gesendet wird, bleiben unter „Für dich“. Das gilt auch für wichtige Aufgaben, Aufgaben, die sich durch Warten verschlimmern, Aufgaben, für die du etwas versprochen hast, und Aufgaben, die einem Ziel helfen, es sei denn, sie verlieren an Bedeutung. Mit **Alle verwerfen** kannst du nach einer Bestätigung alle Aufgaben unter „Älter“ als **Nicht nötig** markieren, wie auch einzeln mit **Nicht nötig**. Mit **Rückgängig** machst du das rückgängig. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu „Für dich“.

Wenn sich eine Woche lang niemand um eine Aufgabe gekümmert hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. **Behalten** lässt sie offen, und die Frage wird nicht erneut gestellt. Gibt es eine weitere Woche lang keine Antwort, wird die Aufgabe unter „Kommt später zurück“ eingeklappt. Sie wird dann nicht mehr auf dem App-Symbol oder in der morgendlichen Zusammenfassung mitgezählt. Wenn du die Aufgabe öffnest, eine Chatnachricht sendest, sie bearbeitest, zurückstellst oder eine neue Nachricht eintrifft, kommt sie zurück.

Einmal pro Woche kann für ein Projekt, bei dem nichts mehr offen ist und das zum Stillstand gekommen ist, eine Aufgabe mit einem konkreten nächsten Schritt erstellt werden. Höchstens drei pro Woche. Mehr dazu unter [Projekte](projects.md).

Wenn nichts deine Aufmerksamkeit braucht, wartet deine Machine mit einer leeren Liste. Während sie etwas überprüft, wird sie aktiv und teilt dir das mit. Wenn eine Prüfung fehlgeschlagen oder verspätet ist, steht es in der Zeile. Darunter findest du **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste kannst du alle Aufgaben oder nur eine Art davon anzeigen. Auf deinem Handy und Computer gilt dieselbe Auswahl. Wenn „Arbeit“ oder „Privat“ ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung über deine Machine selbst, etwa dass ein Teil immer wieder neu startet, gehört weder zu „Arbeit“ noch zu „Privat“ und wird nur unter „Alle“ angezeigt.

Über die Zeile oben in der Liste kannst du auch direkt zur anderen Ansicht wechseln. Wenn **Nur privat** angezeigt wird, tippe auf **Arbeit** oder **Alle anzeigen**.

In der Zeile oben in der Liste stehen der Name deiner letzten morgendlichen oder abendlichen Zusammenfassung und die darin gezählten Aufgaben, zum Beispiel **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung erneut zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf ihr **×** tippst, bleibt sie auf all deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn dort mehr als drei zusätzliche Einträge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder „Gerade erledigt“, werden sie zu einer Zeile mit ihren Namen zusammengefasst. Was dich am dringendsten braucht, steht zuerst. Tippe auf einen Namen, um den Eintrag zu öffnen, oder auf **Alle** mit der Anzahl, um alle anzuzeigen, auch die Einträge, deren Namen nicht hineinpassen. Drei oder weniger Einträge werden einzeln angezeigt. Ein Nutzungslimit, **Braucht dich** und andere Hinweise werden nie zusammengefasst.

Wenn es keine aktuelle Zusammenfassung gibt, wird **Heute bisher** angezeigt: Was heute erledigt wurde und was noch offen ist, für „Arbeit“ und „Privat“ oder nur für die Ansicht, die du ausgewählt hast.

Bei einer Aufgabe für ein Projekt steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du es mit **Projekt** ändern oder entfernen. Mehr dazu unter [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Unter **Details** kannst du mit **Bereich** eine Aufgabe in deinen anderen Bereich verschieben. Was sie lesen und senden kann, wird ebenfalls verschoben. Mit **Rückgängig** in der Notiz verschiebst du sie wieder zurück.

Wenn eine Aufgabe deinen anderen Bereich braucht, um fortzufahren, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du hinzugefügt hast, ohne „Arbeit“ oder „Privat“ auszuwählen, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin ist sie weder „Arbeit“ noch „Privat“ zugeordnet und bleibt privat.

Eine Aufgabe kann die Nachrichten, aus denen sie entstanden ist, immer lesen. Wenn sie weitere Nachrichten aus deinem anderen Bereich braucht, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein Arbeits-Postfach, das du als privat gekennzeichnet hast, zählt als privat. E-Mails für eine andere deiner Firmen gehören zu den Aufgaben dieser Firma. Eine Aufgabe aus deinem Privatleben, etwa wenn deine Familie an deine Arbeitsadresse schreibt, ist von Anfang an privat.

Arbeit, die dich über ein privates Konto erreicht, etwa ein Kunde auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) im Zusammenhang mit der Arbeit, wird von Anfang an als Arbeit behandelt.

Eine Aufgabe, die du selbst verschoben oder erstellt hast, bleibt immer dort, wo du sie abgelegt hast. „Arbeit“ oder „Privat“ entscheidet, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber nie, wohin sie antwortet. Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, es sei denn, du wählst etwas anderes.

Auch eine solche private Aufgabe antwortet weiterhin von der Arbeitsadresse, an die die E-Mail gesendet wurde. Sie erscheint nie in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben auf dich warten, kannst du mit **Durchgehen** in der Kopfzeile von „Für dich“ die Aufgaben der Reihe nach durchgehen. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy findest du „Zurückstellen“ und „Nicht nötig“ unter **⋯**.

Mit „Erledigt“ und „Nicht nötig“ wird die Aufgabe geschlossen und die nächste angezeigt. Mit „Rückgängig“ kannst du das rückgängig machen. Am Computer startet `O` den Ablauf. Mit der Eingabetaste wird gesendet, was auf dem Bildschirm zu sehen ist, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` kehrt zu einer übersprungenen Aufgabe zurück, `Z` macht die letzte Aktion rückgängig und Esc beendet den Ablauf. Auf jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt, wie lange es bei deinem Tempo dauert, etwa „2 Min.“. Nichts wird gesendet, bis du es freigibst.

Mit **Änderungen anfragen** wird anstelle der Schaltflächen ein Eingabefeld geöffnet. Mit Strg+Eingabetaste (⌘Eingabetaste auf dem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Bei der Aufgabe stehen dann **Wird umgeschrieben…** und deine Worte. Mit der Eingabetaste gehst du weiter, während der Text umgeschrieben wird. Sobald der neue Entwurf fertig ist, erscheint er am Ende des Ablaufs, gekennzeichnet mit **Neuer Entwurf**.

Wenn unter dem Feld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Auch eine Aufgabe mit einer Frage an dich ist Teil des Ablaufs. Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie bereit sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle tagsüber und nachts alle paar Minuten. Neue Nachrichten auf WhatsApp, Telegram und Signal treffen innerhalb von etwa 15 Sekunden ein. Sie prüft die eingegangenen Nachrichten, sobald 40 Nachrichten warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung berücksichtigt, spätestens innerhalb einer Stunde.

Nachts, von 00:00 bis 06:30 Uhr, sind Prüfungen pausiert. Neue Nachrichten werden weiterhin gelesen und gespeichert, aber erst um 06:30 Uhr gemeinsam geprüft. So sind deine Aufgaben vor der morgendlichen Zusammenfassung bereit. Unter „Verbindungen“ steht bei den Prüfungen „Nachts pausiert, Fortsetzung um 06:30 Uhr“. Wenn du nachts in der App klickst, etwas eingibst, scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang nicht aktiv warst. Mit **Jetzt prüfen** wird immer sofort geprüft.

Mit **Jetzt prüfen** werden alle Quellen sofort gelesen. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um sie mit **Details** zu öffnen. Damit gelangst du zu „Prüfungen“ unter „Verbindungen“. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**. Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, sowie **Jetzt prüfen**. An dieser Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen oder verspätet ist. Du kannst auch im Chat danach fragen.

LinkedIn, X und Salesflare prüfen Nachrichten in ihrem eigenen Tempo.

## Letzte Prüfung

Wenn bei einer Prüfung neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was aus allen gelesenen Quellen gefunden wurde, zum Beispiel „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen passenderen Zeitpunkt warten soll, etwa auf deine morgendliche Zusammenfassung, steht dort bis wann: „1 Aufgabe bis morgen 08:30 zurückgestellt“.

Tippe auf die Zeile, um alle E-Mail-Threads, Chats und Benachrichtigungen mit dem Symbol der jeweiligen Quelle zu sehen. Angezeigt werden Absender, Betreff oder die ersten Worte sowie die neue Aufgabe oder der Grund, warum nichts zu tun war, etwa „Nur in Cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht bereits fest“. Wenn die Prüfung nur einen ungenauen Grund ergeben hat, wird bei einem Thread kein Grund angezeigt. Tippe auf einen Eintrag, um ihn samt Nachrichtenverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um die übrigen zu sehen. Eine Zahl hinter einem Namen, etwa (3), zeigt, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer Nachricht, die bereits in der Liste steht, wird nur einmal angezeigt. Die Zeile bleibt nach der Prüfung 12 Stunden lang sichtbar.

Gezählt werden nur E-Mails, die an dich gerichtet sind. Deine eigenen Antworten werden als Kontext und auf Versprechen geprüft, zählen aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa deine morgendliche Zusammenfassung oder ein Hinweis zu einer Korrektur, werden nie gelesen oder aufgelistet. E-Mails zu Abrechnungen, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, mit **Zurückstellen** daneben. Mehr dazu unter [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht gesendet wird. Bei einer Gruppe wird sie zuerst mit Name und Größe genannt, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Kanal steht der Kanal unter **Wo**. Bei einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung als erledigt markiert, wenn du die letzte offene Aufgabe abschließt. Wenn du die Aufgabe wieder öffnest, wird auch die Unterhaltung wieder geöffnet. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nicht zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie die Aufgabe erledigt werden soll oder, sobald ein Entwurf bereitsteht, was daran geändert werden soll. Wenn du den Text nur teilweise eingibst, bleibt er erhalten, wenn du zurückkommst. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an derselben Stelle. Ihr aktueller Entwurf bleibt sichtbar, ausgegraut und geöffnet, so wie du ihn verlassen hast. Das Eingabefeld schließt sich. Deine Anfrage steht unter **Deine Änderung wird umgesetzt …** (bei einer Nachricht aus dem Chat der Aufgabe **Bin dran…**, was auch eine Frage sein kann). **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Bei einem vorbereiteten Entwurf kann darunter **Anderer Ansatz** angeboten werden. Öffne den Eintrag, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

Mit **Als erledigt markieren** wird die Aufgabe als erledigt gekennzeichnet. Am Computer wird diese Schaltfläche zusammen mit den anderen angezeigt, wenn alles in eine Zeile passt. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder einer Aufgabe mit einer Frage an dich direkt sichtbar. Andernfalls findest du sie oben unter **…**. Die Aufgabe verschwindet sofort aus der Liste. In der Nachricht steht **Rückgängig**. Wische die Nachricht weg oder ziehe sie mit der Maus aus der Liste, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe an anderer Stelle erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Bis zu einem Tag nach **Als erledigt markieren** verknüpft deine Machine deine anderweitigen Aktivitäten mit der Aufgabe: deine E-Mail oder Chatnachricht an die betreffenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, in den Konten des zugehörigen Arbeits- oder Privatbereichs. Auf der Aufgabe wird es nicht angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird die Verknüpfung entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, etwa eine Zurückstellung und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, wird das ebenfalls mitgeteilt.

Unter **…**:

- **Übergeben…**: Übergib die Aufgabe an ein Teammitglied, [Claude Code oder Codex](hand-to-agent.md), oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt regelmäßig wieder](recurring.md).
- **Kümmere dich darum**: Übergib das gesamte Ergebnis, nicht nur diesen Schritt. Sag, woran der Erfolg erkennbar ist und welche Grenzen gelten. Deine Machine plant, bereitet Aufgaben vor und hakt nach, bis das Ziel erreicht ist oder du sie stoppst. Du gibst weiterhin jede Nachricht einzeln frei. Mehr dazu unter [Ziele](dashboard.md).
- **Nicht nötig**: Die Aufgabe verschwindet. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, zum Beispiel: „Benenne sie in … um.“ Dein Titel bleibt erhalten.

Mit **Wieder öffnen** holst du eine geschlossene Aufgabe zurück. Wenn etwas Neues passiert, etwa eine neue Nachricht von der Person, kommt sie ebenfalls automatisch zurück. Deine eigene Antwort löst das nicht aus. Bei der Aufgabe steht dann, wann sie zurückkam, und sie wird wie eine neue sortiert. Der Chat wird an der Stelle fortgesetzt, an der er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du selbst noch bezahlen musst, wird unabhängig vom Ausstellungsland zu einer Aufgabe. Sie enthält den Betrag, das Fälligkeitsdatum und die Zahlungsangaben aus der Rechnung. Rechnungen, die automatisch bezahlt werden, etwa per Lastschrift oder mit einer hinterlegten Karte, werden nicht zu Aufgaben. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Zahlungsbestätigung des Absenders, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Unter **Erledigt / verworfen** wird sie als „Nicht mehr nötig“ angezeigt. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bevor eine Nachricht oder Übergabe für jemanden als bereit angezeigt wird, prüft deine Machine die letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet darauf, dass Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand gefragt wurde und zugestimmt hat, wird sie automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Wenn jemand im selben Gespräch geschrieben hat, nachdem dein Entwurf erstellt wurde, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird die Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Eine Antwort, die du über **Lesen** sendest, zählt für dieselbe Aufgabe. Tippe noch einmal auf **Senden**, um deinen Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, etwa weil eine Party an einem anderen Ort stattfindet oder eine Buchung storniert wurde, aktualisiert The Machine die Aufgaben selbst. Eine weiterhin relevante Aufgabe folgt dem neuen Plan. Gibt es nichts mehr zu tun, wird sie unter **Erledigt / verworfen** als „Nicht nötig“ angezeigt. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kannst du sie einen Tag lang wieder öffnen.

Bei deinen ersten Aufgaben wird in einem kurzen Tipp erklärt, wie du **Änderungen anfragen** und **Nicht nötig** verwendest und dass nichts gesendet wird, bevor du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du die zugehörige Schaltfläche verwendest oder auf × tippst.

Am ersten Tag begrüßt dich oben auf der Seite „Aufgaben“ eine Nachricht. Sie nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie fertig ist, wenn du die App öffnest.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter stehen ihr Status, das Fälligkeitsdatum, der Wiederholungsrhythmus, die betreffende Person, bei Bedarf die Organisation (nicht allein deshalb, weil jemand dort arbeitet), das Projekt, „Privat“, wenn du alle Aufgaben ansiehst, und der Zeitpunkt, an dem die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Unter **Details** steht, dass du die Aufgabe selbst hinzugefügt hast, zu welchem Bereich sie gehört und wie oft sie wiederholt wird. Während The Machine noch daran arbeitet, etwa mit „Wird vorbereitet…“ oder „3 Nachfassnachrichten werden geschrieben…“, pulsiert ein kleiner Punkt neben dem Text. Wenn dein Gerät weniger Bewegung anzeigen soll, bleibt der Punkt ruhig.

Bei längeren Zusammenfassungen und Entwürfen werden die ersten Zeilen angezeigt. Am Ende steht „…“. Mit **Mehr anzeigen** öffnest du den Rest.

Wenn der Graph ein Foto oder Logo zu einer Person oder Organisation hat, wird es angezeigt. Andernfalls erscheinen die Initialen. Ein Logo, das in dieser Größe schwer lesbar wäre, etwa weiße Schrift auf transparentem Hintergrund oder ein breiter Schriftzug, wird ebenfalls durch Initialen ersetzt.

Manchmal steht in einer unauffälligen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Das wird angezeigt, wenn der letzte Kontakt länger zurückliegt oder unbeantwortet ist. Auch nicht verbundene Kanäle wie WhatsApp werden genannt. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung zu diesem Dienst.

Der Titel beschreibt, was zu tun ist, und ändert sich nur, wenn sich die Aufgabe ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile, aus welcher Nachricht er stammt, samt Logo des jeweiligen Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich direkt beantworten und enthält ein Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Das Logo des Ziels ist auch beim Entwurf zu sehen, sodass du sofort erkennst, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn der Entwurf auf den Beiträgen einer anderen Person beruht, etwa einem Vorschlag eines Teammitglieds in Slack, steht das in einer Zeile, etwa „Basiert auf einer Nachricht von Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als einzelne Unterhaltung angezeigt, vom ältesten zum neuesten Eintrag. Dazu gehören die Nachrichten vor der Nachricht, auf die sich die Aufgabe bezieht, und die Antworten danach. In WhatsApp, Telegram und Signal stehen deine Nachrichten rechts, wie in der App.

Nachrichten, die zu einer Aufgabe gehören, sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. Mit **Frühere Nachrichten anzeigen** oder durch Hochscrollen werden ältere Nachrichten hinzugefügt. Bei einer E-Mail ist der übrige Thread darüber und darunter eingeklappt. Mit **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt du die Ansicht. Dabei bleibt die Aufgabe sichtbar.

Füge in einer E-Mail- oder WhatsApp-Unterhaltung Dateien über die Büroklammer, einen Screenshot in der Antwort oder durch Ablegen der Dateien in der Unterhaltung hinzu. Mehr dazu unter [Posteingang](inbox.md#open-and-reply).

Wenn sich die Unterhaltung in deinem Posteingang befindet, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers gelangst du wieder zur Aufgabe.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten hinter **•••** eingeklappt, wie in Gmail. Tippe darauf, um sie anzuzeigen. Links und Adressen werden als Links angezeigt, nicht als roher Text wie `<mailto:…>`.

Lies eine E-Mail und scrolle durch sie, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) erfährst du mehr über lange Unterhaltungstitel, Absendernamen und breite Tabellen.

Eine Nachricht wird auch aus der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet. Sie ist mit „Diese Nachricht“ oder „Neue Nachrichten“ markiert.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts öffnest du die E-Mail im Gmail-Konto, an das sie gesendet wurde. Auf Android wird sie in der Gmail-App geöffnet, sofern du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die nicht bereits in der Kopfzeile zu sehen sind, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, bleibt dieser Bereich leer.

Bei einer Antwort in einem Slack-Thread werden auch die Nachrichten vor dem Start des Threads angezeigt. **In Slack öffnen** oder die jeweilige Nachrichten-App findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe (tippe auf einen Eintrag, um ihn zu ändern), der Wiederholungsrhythmus, der Eingangszeitpunkt, wer sie hinzugefügt hat, deine letzte Notiz und das Ergebnis eines Programmieragenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kompakt. Die Nachricht, aus der sie entstanden ist, steht unter **Details**.

Werte, die in eigenen Codefeldern stehen, haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren landet nur der Wert in der Zwischenablage, einschließlich Zeilenumbrüchen.

Bei einer Aufgabe mit dem Status „Wartet auf“ ist deine letzte Nachricht an die Person verknüpft, auf deren Antwort du wartest, etwa „E-Mail an Pat · Di“.

## Selbst eine Aufgabe erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe zu beliebigen Themen erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, wird sie je nach Person und Thema dem passenden Bereich zugeordnet. Die passende E-Mail, auf die sich die Aufgabe bezieht, wird ebenfalls gefunden, auch wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzugefügt hast, bleiben dein Text und deine Auswahl beim nächsten Öffnen erhalten. Dateien werden nicht gespeichert. Mit **Verwerfen** in der Nachricht werden sie entfernt.

- **Fällig**: Gib einen Tag oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“. Du kannst dafür auch deine eigene Sprache verwenden. Über das Kalendersymbol findest du Kurzauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in einem bestimmten Rhythmus zurück. Mehr dazu unter [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Firmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die betreffende Nachricht an. Das kann eine E-Mail, eine Nachricht aus Slack, Teams, WhatsApp, Telegram oder einem anderen Dienst sein, auf den The Machine zugreifen kann. Suche nach Text oder Absender. Bei jedem Ergebnis stehen die Quelle, der Absender und der Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder lege Dateien im Formular ab. Auf dem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Es sind bis zu 5 Dateien möglich, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe und werden von The Machine gelesen, wenn sie daran arbeitet. Dateien allein reichen aus: The Machine erstellt die Aufgabe aus einer PDF- oder Textdatei. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe anzusehen.
