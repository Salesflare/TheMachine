---
title: Aufgaben
area: cards
summary: Eine Aufgabe für alles, was dich braucht, bereit für dein Ja. Was die einzelnen Teile einer Aufgabe bedeuten.
covers: tab:inbox
code: dashboard.html, assistant.py
order: 1
translated: 76efb83261182c11
---
Deine Machine liest alles Neue und erstellt nur dann eine Aufgabe, wenn etwas dich braucht. Eine Aufgabe pro Sache, unabhängig davon, wie viele Nachrichten dazugehören.

Ein Chat, auf den du schon geantwortet hast, eine Support-Unterhaltung, um die sich dein Team kümmert, oder ein Angebot, um das niemand gebeten hat, bleibt normalerweise von deiner Liste weg.

## Wo Aufgaben stehen

Auf der Seite **Aufgaben** sind sie gruppiert:

- **Gerade erledigt**: Ganz oben wird angezeigt, ob ein letzter Schritt, den du bestätigt hast, etwa ein Formular oder ein Vorgang, abgeschlossen wurde, während du weg warst. Der Eintrag bleibt höchstens einen Tag lang dort, bis du auf **Verstanden** tippst. Auch dein Handy bekommt Bescheid.
- **Für dich**: Alles, was auf dich wartet, zuerst mit Fälligkeit bis morgen. Bei jeder Aufgabe steht **Vorbereitet** (ein Entwurf oder Ergebnis ist fertig, und mit **Ausführen** oder **Senden** wird es umgesetzt), **Braucht dich** (zuerst braucht es deine Entscheidung oder Antwort; wenn die Arbeit ohne etwas, das nur du hast, nicht weitergehen oder verwendet werden kann, etwa einen Preis, eine Information oder eine Entscheidung, steht darunter, was fehlt), **Wird vorbereitet…** (deine Machine arbeitet daran) oder bei einem Meeting-Briefing oder der täglichen Zusammenfassung ein Hinweis, dass es nur zum Lesen ist und nichts zu tun ist. **Erledigt** schließt es.
- **Älter**: Aufgeklappte Aufgaben ohne Neuigkeiten seit einer Woche (siehe unten).
- **Wartet auf andere**: Aufgeklappte Aufgaben, bei denen der nächste Schritt bei jemand anderem liegt (siehe unten).
- **Kommt später zurück**: Zurückgestellte Aufgaben, Nachrichten, die [später gesendet werden](send-later.md), und Aufgaben ohne Antwort auf **Noch nötig?** (siehe unten).
- **Versprechen**: Was du versprochen hast und was andere dir versprochen haben. Siehe [Versprechen](promises.md).
- **Erledigt / verworfen**: Alle abgeschlossenen Aufgaben, die neuesten zuerst, mit dem Zeitpunkt ihres Abschlusses, etwa „Vor 5 Minuten erledigt“. Aufgaben, die schon erledigt zu sein scheinen, sind mit **Sieht erledigt aus** markiert.

Manchmal enthält eine vorbereitete Aufgabe einen kurzen Hinweis zu einer Entscheidung deiner Machine, zum Beispiel, warum sie eine andere Uhrzeit gewählt hat. Tippe auf den Hinweis, um die frühere Nachricht zu lesen oder zu sehen, was deine Machine daraus gelernt hat. Bei gewöhnlichen Schritten gibt es keinen Hinweis. Sie verwendet Quellen aus dem Bereich der Aufgabe und lässt Quellen aus, die privat bleiben.

Nach dem Senden steht in einem kurzen Hinweis, wo die Aufgabe gelandet ist, etwa „Gesendet. Zu Erledigt verschoben.“ oder „Gesendet. Bis Mo. zu Später verschoben.“ Wenn deine Antwort geprüft werden muss, steht bei der Aufgabe „Gesendet. Wird geprüft, ob das erledigt ist …“, während deine Machine sie liest.

Eine Antwort, die nur die Arbeit verspricht, etwa „Ich schicke es bis Dienstag“, lässt die Aufgabe offen. Im Sendehinweis steht warum. **Öffnen** führt dich zur Aufgabe. Über die Suche findest du sie nach Titel oder danach, an wen sie ging, auch unter Später und Erledigt.

Unter **Für dich** stehen zuerst überfällige oder bis morgen fällige Aufgaben, dann Fragen aus deiner Fleet, dann Nachfassnachrichten eines Boards und anschließend der Rest. Innerhalb jeder Gruppe stehen die neuesten zuerst. Eine Aufgabe behält ihren Platz, während deine Machine sie vorbereitet und wenn sie erledigt ist. Nur ihre Markierung ändert sich. In den anderen offenen Gruppen stehen zuerst überfällige oder bis morgen fällige Aufgaben, danach der Rest, neueste zuerst. Die Seitenleiste behält dieselbe Reihenfolge.

Direkt nach den bald fälligen Aufgaben stehen die wichtigsten. Aufgaben, die an Bedeutung verlieren, kommen zuletzt. Deine Machine beurteilt das anhand dessen, was sie bereits weiß: wie wichtig etwas ist, ein Versprechen von dir, eine Frist in dieser Woche, wie nah du den Personen stehst und ob Warten die Lage verschlimmert oder die Relevanz verringert. Du musst nichts einstellen und es kostet keine zusätzliche KI-Nutzung.

Wenn [Ziele](dashboard.md) aktiviert sind, steht eine Aufgabe, die eines deiner Ziele voranbringt, vor anderen Aufgaben ohne baldige Fälligkeit. Darunter stehen **Hilft:** und das Ziel.

**Sieht erledigt aus** bedeutet, dass deine Machine ein Zeichen dafür gefunden hat, dass die Arbeit abgeschlossen ist. Solange die Aufgabe noch offen ist, setzt **Wieder öffnen** sie zurück auf deine Liste, und deine Machine lernt daraus. Diese Aufgaben werden nie als verspätet angezeigt. Wenn eine Nachricht zeigt, dass die Aufgabe erledigt ist, wird sie nach einem Tag automatisch geschlossen. Dabei steht **Rückgängig** zur Verfügung. Andernfalls wartet sie darauf, dass du **Als erledigt markieren** wählst.

Wenn eine Nachricht zeigt, dass die Arbeit schon vor der ersten geplanten Benachrichtigung erledigt war, wird die Aufgabe mit **Rückgängig** geschlossen und die Benachrichtigung abgebrochen.

Eine Aufgabe, die nur eine Antwort braucht, wird automatisch geschlossen, wenn deine Machine die gesendete Antwort liest, zum Beispiel in Gmail oder Slack. Ein Emoji allein oder eine Antwort, in der eine Datei als Anhang erwähnt wird, obwohl keine angehängt ist, schließt sie nicht.

Wenn eine Nachricht von einer Adresse kommt, die nur wie die Adresse einer bekannten Person aussieht, zum Beispiel sam@acme-corp.example statt sam@acmecorp.example, steht bei der Aufgabe ganz klar: „Das ist nicht Sam Lee.“ Die Person wird mit ihrer eigenen Adresse angezeigt, nie mit dem Namen, den sie verwendet hat. Deine Machine prüft solche Nachrichten bei der Person unter der Adresse, die du bereits hast, niemals bei der schreibenden Person.

Bei einer Aufgabe, die noch auf jemand anderen wartet, etwa auf eine Prüfung oder Antwort, steht **Wartet auf:** und der betreffende Schritt. Sie bleibt unter **Wartet auf andere**, bis eine neue Nachricht oder der nächste Prüfzeitpunkt sie zurückbringt. Wenn du nur auf eine Antwort warten willst, bitte im Chat der Aufgabe darum, keine Erinnerung zu senden.

Eine Aufgabe, die auf ein Datum wartet, steht unter **Kommt später zurück** und zeigt an, wann sie wiederkommt. Wenn deine Machine eine Prüfung versprochen hat, führt sie sie dann durch und bringt das Ergebnis zurück. Siehe [Zurückstellen](snooze.md).

Dasselbe gilt, wenn du eine Rückfrage gestellt hast: Die Aufgabe kommt am Morgen vor der Frist zurück, am Tag der Frist, wenn diese später am selben Tag liegt, oder am nächsten Morgen, wenn die Frist schon vorbei ist. Sie zeigt, auf wen sie noch wartet. Die Schaltfläche heißt **Erinnerung verfassen**: ein kurzer Entwurf, den du prüfen und senden kannst. Die vorherige Zusammenfassung steht unter **Details**.

Öffne über die Quellenzeile der Aufgabe die Unterhaltung, um selbst eine Erinnerung zu schreiben. Sobald sie gesendet ist, kommt die Aufgabe zurück zu **Wartet auf andere**, bis zur nächsten Prüfung. Wenn du die Antwort schuldest, kann die Aufgabe zu **Erledigt** wechseln, sobald die Antwort die Sache klärt. Eine Antwort, die nur die Arbeit verspricht, lässt sie offen.

Wenn es bei einer Aufgabe um ein Ergebnis geht, das jemand anderes liefern soll, etwa einen unterschriebenen Vertrag, zeigt **Details** es unter **Fertig, wenn** an. Deine Antwort zu senden schließt die Aufgabe nicht: Sie wartet unter **Wartet auf andere**, bis eine Nachricht das Ergebnis zeigt. Dann wird sie automatisch mit dem Ergebnis und **Rückgängig** geschlossen. Wenn bis zu dem Zeitpunkt, an dem du nachhaken solltest, nichts kommt, wird sie mit **Erinnerung verfassen** zurückgebracht. Um zu ändern, was als erledigt gilt, sag es im Chat.

Bevor die Aufgabe geschlossen wird, vergleicht deine Machine das Ergebnis mit der Vereinbarung im zugehörigen Thread, etwa mit dem Preis, Text oder Link, den du gesendet hast. Sie schließt die Aufgabe nur, wenn beides übereinstimmt, und sagt, was sie geprüft hat. Wenn etwas abweicht, die andere Person deine Freigabe übersprungen hat oder dein eigener Teil eines Austauschs noch offen ist, kommt die Aufgabe zurück und erklärt warum.

Wenn die Antwort bereits bei einer anderen Aufgabe steht, zum Beispiel als Antwort an die andere Person, wird stattdessen die wartende Aufgabe geschlossen und verweist mit **Rückgängig** auf die andere. So gehört eine Antwort zu einer Aufgabe.

Wenn das Ergebnis auf einer öffentlichen Webseite erscheinen soll, die in den Nachrichten genannt wird, etwa als Artikel, in dem du aufgeführt wirst, liest deine Machine die Seite, wenn es Zeit ist, nachzufragen. Wenn das Ergebnis dort steht und noch nicht zu Beginn der Wartezeit zu sehen war, wird es vor dem Schließen genauso geprüft. Deine Machine liest die Seite nur, wie jede Besucherin oder jeder Besucher, und sendet niemals etwas.

Wenn das Ergebnis nicht auf der Seite steht und die Frist noch nicht erreicht ist, liest deine Machine die Seite am Morgen nach der Frist noch einmal. Andernfalls kommt die Aufgabe wie zuvor zurück. Im Chat stehen dann „Geprüft“ oder „Konnte nicht geöffnet werden“ und die Seite.

Eine Aufgabe, bei der es eine Woche lang nichts Neues gibt, wechselt von Für dich zu **Älter**, damit nach ein paar Tagen Abwesenheit neue Aufgaben zuerst kommen. Nichts Neues bedeutet: keine neue Nachricht und keine Aktivität von dir, etwa eine Chatnachricht, eine Bearbeitung oder ein Zurückstellen. Nur die Aufgabe anzusehen zählt nicht.

Dringende, bald fällige und gerade zu sendende Aufgaben bleiben unter Für dich. Dasselbe gilt für wichtige Aufgaben, solche, die sich durchs Warten verschlimmern, deine Versprechen und Aufgaben, die einem Ziel helfen, es sei denn, sie verlieren an Bedeutung. **Alle verwerfen** markiert nach einmaliger Bestätigung alle nicht nötigen Aufgaben unter Älter als **Nicht nötig**, wie es **Nicht nötig** einzeln tut, mit **Rückgängig**. Gibt es bei einer Aufgabe etwas Neues, kommt sie zurück zu Für dich.

Wenn eine Woche lang niemand eine Aufgabe bearbeitet hat, wird einmal gefragt: **Noch nötig?** Mit **Nicht nötig** wird sie geschlossen, mit **Rückgängig**. **Behalten** lässt sie bestehen, und die Frage wird nie wieder gestellt. Gibt es eine weitere Woche lang keine Antwort, wird die Aufgabe unter Kommt später zurück eingeklappt. Die Zahl auf dem App-Symbol und in der morgendlichen Zusammenfassung zählt sie dann nicht mehr mit. Wenn du sie öffnest, eine Chatnachricht schreibst, sie bearbeitest, zurückstellst oder eine neue Nachricht eingeht, kommt sie zurück.

Einmal pro Woche kann es für ein Projekt, bei dem nichts mehr offen ist und das zum Stillstand gekommen ist, eine Aufgabe mit einem konkreten nächsten Schritt geben. Höchstens drei pro Woche. Siehe [Projekte](projects.md).

Wenn dich nichts braucht, macht deine Machine ein Nickerchen und lässt die Liste leer. Während sie etwas prüft, wacht sie auf und sagt Bescheid. Wenn eine Prüfung fehlgeschlagen ist oder sich verspätet, steht das in der Zeile, darunter **Jetzt prüfen**.

Mit **Alle**, **Arbeit** und **Privat** oben in der Seitenleiste werden alle Aufgaben oder nur eine Art angezeigt. Auf Handy und Computer gilt dieselbe Auswahl. Wenn Arbeit oder Privat ausgewählt ist, führt **Alle anzeigen** zurück zur Gesamtansicht. Eine Meldung über deine Machine selbst, etwa ein Teil, das ständig neu startet, gehört weder zu Arbeit noch zu Privat und wird nur unter Alle angezeigt.

Über die Zeile oben in der Liste wechselst du auch direkt zur anderen Ansicht: Unter **Nur privat** kannst du auf **Arbeit** oder **Alle anzeigen** tippen.

In der obersten Zeile der Liste stehen deine letzte morgendliche oder abendliche Zusammenfassung und die dazugehörigen Zahlen, etwa **Zusammenfassung von gestern Abend** · 12 erledigt, 3 offen. Tippe darauf, um die Zusammenfassung noch einmal zu lesen. Mit **Kopieren** kannst du sie an beliebiger Stelle einfügen. Sobald du sie öffnest oder auf **×** tippst, bleibt sie auf allen deinen Geräten sichtbar, bis die nächste Zusammenfassung kommt.

Wenn dort mehr als drei zusätzliche Einträge zusammenkommen, etwa die Zusammenfassung, Einrichtungsschritte, ein Meilenstein, ein Angebot oder Gerade erledigt, werden sie zu einer Zeile mit ihren Namen zusammengefasst. Was dich am meisten braucht, steht zuerst. Tippe auf einen Namen, um den Eintrag zu öffnen, oder auf **Alle** mit der Anzahl, um alle zu öffnen, auch solche, deren Name nicht hineinpasst. Drei oder weniger Einträge werden einzeln angezeigt. Nutzungsgrenzen, **Braucht dich** und andere Hinweise werden nie zusammengefasst.

Ohne aktuelle Zusammenfassung wird **Heute bisher** angezeigt: was heute erledigt wurde und was noch offen ist, für Arbeit und Privat oder nur für den gerade ausgewählten Bereich.

Bei einer Projektaufgabe steht der Projektname unter dem Titel. Tippe darauf, um das Projekt zu öffnen. Unter **Details** kannst du mit **Projekt** das Projekt ändern oder entfernen. Siehe [Aufgaben eines Projekts](projects.md#a-project-s-to-dos).

Mit **Bereich** unter **Details** verschiebst du eine Aufgabe in deinen anderen Bereich. Welche Inhalte sie lesen und senden darf, ändert sich damit ebenfalls. Über **Rückgängig** in der Meldung verschiebst du sie zurück.

Wenn eine Aufgabe den anderen Bereich braucht, um weiterzugehen, und alle zugehörigen Nachrichten dort sind, wird sie automatisch dorthin verschoben und fortgesetzt. Andernfalls wird **Nach Arbeit verschieben** angezeigt. Erst wenn du darauf tippst, wird etwas verschoben. Eine Aufgabe, die du ohne Auswahl von Arbeit oder Privat hinzugefügt hast, wird automatisch verschoben, sobald klar ist, wohin sie gehört. Bis dahin gehört sie weder zu Arbeit noch zu Privat und bleibt privat.

Eine Aufgabe kann die Nachrichten, aus denen sie entstanden ist, immer lesen. Wenn sie andere Nachrichten aus deinem anderen Bereich benötigt, fragt sie mit **Diese E-Mail für diese Aufgabe verwenden** danach. Ein geschäftliches Postfach, das du als Privat gekennzeichnet hast, zählt als Privat. E-Mails für ein anderes deiner Unternehmen gehören zu den Aufgaben dieses Unternehmens. Eine Aufgabe zu deinem Privatleben, etwa wenn deine Familie an deine geschäftliche Adresse schreibt, ist von Anfang an Privat.

Arbeit, die dich über ein privates Konto erreicht, etwa eine Kundin oder ein Kunde auf WhatsApp, eine Bestellung in deinem privaten Postfach oder ein [Versprechen](promises.md) zu deiner Arbeit, gehört von Anfang an zu Arbeit.

Eine Aufgabe, die du selbst verschoben oder erstellt hast, bleibt immer dort, wo du sie abgelegt hast. Arbeit oder Privat bestimmt, wo eine Aufgabe angezeigt und mit wem sie geteilt wird, aber niemals, wohin sie antwortet: Eine Antwort geht immer dorthin, wo die Unterhaltung stattfindet, auch nach dem Verschieben, es sei denn, du wählst eine andere Möglichkeit.

Eine solche private Aufgabe antwortet trotzdem über die geschäftliche Adresse, an die die E-Mail gesendet wurde. Sie erscheint niemals in einer Work Fleet oder im Team Graph.

Wenn mindestens zwei Aufgaben warten, führt **Durchgehen** in der Kopfzeile von Für dich nacheinander durch sie, in der Reihenfolge der Liste. Jeder Entwurf wird vollständig angezeigt, mit **Senden** oder **Ausführen**, **Änderungen anfragen**, **Erledigt**, **Zurückstellen**, **Nicht nötig** und **Überspringen**. Auf dem Handy stehen Zurückstellen und Nicht nötig unter **⋯**.

Mit Erledigt und Nicht nötig wird die Aufgabe geschlossen und es geht weiter, mit Rückgängig. Am Computer startet `O` den Ablauf. Eingabe sendet, was auf dem Bildschirm steht, `C` fragt Änderungen an, `D` markiert die Aufgabe als erledigt, `S` stellt sie zurück, `N` markiert sie als nicht nötig, `→` überspringt sie, `←` bringt dich zu einer übersprungenen Aufgabe zurück, `Z` macht die letzte Aktion rückgängig und Esc beendet den Ablauf. Bei jeder Schaltfläche steht die zugehörige Taste. Die Schaltfläche zeigt, wie lange die Aufgaben in deinem Tempo dauern, etwa „2 Min.“ Nichts wird gesendet, bevor du es bestätigst.

Mit **Änderungen anfragen** wird ein Eingabefeld anstelle der Schaltflächen geöffnet. Mit Ctrl+Enter (⌘Enter auf einem Mac) sendest du deinen Text. Mit Esc kehrst du zur Aufgabe zurück. Die Aufgabe zeigt dann **Wird umgeschrieben…** und deine Worte. Mit Eingabe geht es weiter, während der Text umgeschrieben wird. Wenn der neue Entwurf fertig ist, kommt er am Ende des Durchlaufs zurück und ist mit **Neuer Entwurf** markiert.

Wenn unter dem Eingabefeld eine Änderung vorgeschlagen wird, tippe darauf, um sie sofort anzufragen.

Auch eine Aufgabe, die dir eine Frage stellt, ist im Durchlauf dabei: Mit **Antworten** gibst du deine Antwort ein. Aufgaben, die noch vorbereitet werden, kommen dazu, sobald sie fertig sind. Am Ende wird gezählt, was gesendet oder geschlossen wurde und was noch vorbereitet wird.

## Jetzt prüfen

Deine Machine liest jede Quelle alle paar Minuten, Tag und Nacht. Neue Nachrichten in WhatsApp, Telegram und Signal kommen innerhalb von etwa 15 Sekunden an. Sie prüft die eingegangenen Nachrichten, sobald 40 davon warten oder die älteste Nachricht einer Person seit 15 Minuten wartet. Newsletter, Benachrichtigungen und Belege werden bei der nächsten Prüfung innerhalb einer Stunde berücksichtigt.

Nachts, von 00:00 bis 06:30, pausieren die Prüfungen. Neue Nachrichten werden weiterhin gelesen und gespeichert und um 06:30 gemeinsam geprüft, damit deine Aufgaben vor der morgendlichen Zusammenfassung bereit sind. Unter Verbindungen steht bei den Prüfungen „Nachts pausiert, wird um 06:30 nachgeholt“. Wenn du nachts in der App klickst, tippst oder scrollst, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wie gewohnt weiter, bis du eine Stunde lang abwesend bist. **Jetzt prüfen** startet immer sofort eine Prüfung.

**Jetzt prüfen** liest alle Quellen sofort. Wenn nichts offen ist, tippe auf die Zeile deiner Machine, um die Prüfung mit **Details** zu sehen. Damit öffnest du Prüfungen unter Verbindungen. Wenn Aufgaben offen sind, tippe oben auf **Geprüft 10:03**: Dort siehst du, was bei der letzten Prüfung gelesen wurde und was dabei herauskam, mit **Jetzt prüfen**. An derselben Stelle steht auch, wann eine Prüfung läuft, fehlgeschlagen ist oder sich verspätet. Du kannst auch im Chat fragen.

LinkedIn, X und Salesflare haben ihren eigenen Rhythmus.

## Letzte Prüfung

Nach einer Prüfung, bei der neue Nachrichten gelesen wurden, steht über deinen Aufgaben, was gefunden wurde und aus welchen Quellen, etwa „13 Nachrichten um 16:11 geprüft · keine neue Aufgabe“ oder „· 2 neue Aufgaben“. Der Hinweis bezieht sich nur auf diese Prüfung. Aufgaben, die bereits auf deiner Liste stehen, bleiben unverändert. Wenn eine neue Aufgabe auf einen besseren Zeitpunkt wartet, etwa auf deine morgendliche Zusammenfassung, steht dort, bis wann: „1 Aufgabe bis morgen 08:30 zurückgehalten“.

Tippe auf die Zeile, um jeden E-Mail-Thread, Chat und jede Benachrichtigung mit dem Symbol des jeweiligen Dienstes zu sehen: wer geschrieben hat, den Betreff oder die ersten Wörter und die neue Aufgabe oder den Grund, warum nichts nötig war, etwa „Nur in cc, eine Teamkollegin antwortet“ oder „Meeting für Donnerstag steht bereits“. Bei einem Thread wird kein Grund angezeigt, wenn die Prüfung nur einen vagen Grund ergeben hat. Tippe auf einen Eintrag, um ihn mit dem bisherigen Gesprächsverlauf zu lesen.

Die ersten 10 Einträge werden angezeigt. Tippe darunter, um den Rest zu sehen. Eine Zahl nach einem Namen, etwa (3), gibt an, wie viele neue Nachrichten dieser Chat enthält. Eine Android-Benachrichtigung zu einer bereits aufgelisteten Nachricht wird nur einmal angezeigt. Die Zeile bleibt 12 Stunden nach der Prüfung sichtbar.

Gezählt werden nur E-Mails an dich. Deine eigenen Antworten werden für den Kontext und Versprechen gelesen, gelten aber nicht als neue E-Mails. E-Mails deiner Machine an dich, etwa die morgendliche Zusammenfassung oder ein Hinweis zu einer Fehlerbehebung, werden nie gelesen oder aufgelistet. E-Mails zu Rechnungen, deinem Testzeitraum oder einer Einladung werden wie gewohnt gelesen.

## Die Schaltflächen

Bei einer Aufgabe steht der nächste Schritt, etwa **Ausführen**, **Antwort schreiben** oder **Prüfen und senden**, daneben **Zurückstellen**. Siehe [Ausführen](do-it.md) und [Zurückstellen](snooze.md).

Unter **Prüfen und senden** zeigt die Zeile **An**, wohin eine Chatnachricht geht. Bei einer Gruppe stehen zuerst Gruppenname und Größe, etwa „WhatsApp-Gruppe · Team · 5 Personen“. Bei einem Slack-Thread in einem Channel steht der Channel unter **Wo**. In einem privaten Chat wird die Person angezeigt.

Wenn eine Aufgabe mit einer E-Mail-Unterhaltung im [Posteingang](inbox.md) verknüpft ist, wird die Unterhaltung beim Erledigen der letzten offenen Aufgabe ebenfalls als erledigt markiert. Wenn du die Aufgabe wieder öffnest, kommt auch die Unterhaltung zurück. Ein Chat bleibt im Posteingang, bis du den Chat selbst als erledigt markierst. Wenn du eine Aufgabe zurückstellst, wird die zugehörige Unterhaltung nie zurückgestellt.

Unter **Änderungen anfragen** steht, was geändert werden soll: wie die Aufgabe auszuführen ist oder, sobald ein Entwurf fertig ist, was daran geändert werden soll. Wenn du den Text nicht abschickst, bleibt er bis zu deiner Rückkehr erhalten. Mit **Abbrechen** wird er verworfen.

Nach **Änderungen speichern** bleibt die Aufgabe an ihrem Platz und der aktuelle Entwurf bleibt sichtbar, ausgegraut und geöffnet, so wie du ihn verlassen hast. Das Eingabefeld wird geschlossen und deine Anfrage steht unter **Deine Änderung wird umgesetzt …**. **Senden** erscheint wieder mit dem neuen Entwurf, der den alten ersetzt. Wenn die Änderung fehlschlägt, bleibt der alte Entwurf mit einer kurzen Begründung erhalten.

Unter einem vorbereiteten Entwurf kann **Anderer Ansatz** angeboten werden. Öffne ihn, um den zweiten Entwurf zu lesen, oder behalte den ersten. Unter [Ausführen](do-it.md) erfährst du, wie du den zweiten Entwurf verwendest oder eine Änderung anfragst.

**Als erledigt markieren** bedeutet, dass die Aufgabe erledigt ist. Am Computer steht die Schaltfläche zusammen mit den anderen, wenn alle in eine Zeile passen. Auf dem Handy ist sie bei einer bereiten Aufgabe ohne Entwurf oder bei einer Aufgabe mit einer Frage direkt sichtbar, sonst oben unter **…**. Die Aufgabe wird sofort aus der Liste entfernt, und in der Meldung steht **Rückgängig**. Wische die Meldung weg oder ziehe sie mit der Maus aus dem Fenster, um sie schneller zu schließen. Die Änderung bleibt bestehen.

Hast du die Aufgabe anderswo erledigt, etwa mit einer Antwort in Gmail oder Slack oder bei einem Meeting? Einen Tag lang nach **Als erledigt markieren** verknüpft deine Machine deine Aktivitäten an anderer Stelle mit der Aufgabe: deine eigene E-Mail oder Chatnachricht an die entsprechenden Personen oder ein Meeting mit ihnen, an dem du teilgenommen hast, auf den Konten des Arbeits- oder Privatbereichs der Aufgabe. Das wird nicht in der Aufgabe angezeigt. Es ist Teil deines [Wissensexports](knowledge-export.md). Mit **Rückgängig** oder **Wieder öffnen** wird es entfernt.

Wenn die Aufgabe anders erledigt werden soll, sag es im **Chat**. In der Antwort steht nur, was geändert wurde, etwa dass etwas zurückgestellt wurde und bis wann. Wenn etwas nicht geändert werden konnte, etwa ein Fälligkeitsdatum, steht das ebenfalls dabei.

Unter **…**:

- **Übergeben…**: Weise die Aufgabe einer Teamkollegin oder einem Teamkollegen, [Claude Code oder Codex](hand-to-agent.md) zu oder [bitte jemanden um eine Prüfung](ask-to-review.md).
- **Wiederholen…**: Die Aufgabe [kommt in einem bestimmten Rhythmus zurück](recurring.md).
- **Nicht nötig**: Die Aufgabe wird entfernt. Optional kannst du einen Grund auswählen: **Nicht relevant**, **Falsche Fakten** oder **Schon erledigt**. Deine Machine lernt daraus.

Tippe auf den Titel oder unter **Details** auf **Name**, um die Aufgabe umzubenennen. Du kannst auch im Chat darum bitten, etwa mit „Benenne die Aufgabe in … um“. Dein Titel bleibt erhalten.

Mit **Wieder öffnen** kommt eine geschlossene Aufgabe zurück. Sie kommt auch automatisch zurück, wenn etwas Neues passiert, etwa eine neue Nachricht von der anderen Person, aber nicht bei deiner eigenen Antwort. Dann wird angezeigt, wann sie zurückkam, und sie wird wie eine neue Aufgabe sortiert. Der Chat wird dort fortgesetzt, wo er aufgehört hat, auch nach mehreren Wochen.

Eine Rechnung, die du noch selbst bezahlen musst, wird unabhängig vom Land zu einer Aufgabe mit dem Betrag, Fälligkeitsdatum und den Zahlungsdetails auf der Rechnung. Automatisch bezahlte Rechnungen, etwa per Lastschrift oder gespeicherter Karte, werden nicht aufgenommen. Wenn eine spätere E-Mail zeigt, dass die Rechnung bezahlt wurde, etwa eine Bestätigung des Zahlungseingangs vom Absender, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kommt sie einen Tag lang zurück.

Eine Aufgabe, die nur bis zu einem bestimmten Zeitpunkt wichtig war, etwa eine Bestätigung vor einem Meeting, wird nach diesem Zeitpunkt automatisch geschlossen. Sie wechselt zu **Erledigt / verworfen** und erhält den Status „Nicht mehr nötig“. Mit **Rückgängig** kommt sie einen Tag lang zurück.

Bevor eine Nachricht oder Übergabe für eine Person als bereit angezeigt wird, prüft deine Machine deine letzten Chats mit den beteiligten Personen, auch Gruppenchats, und wartet, bis Slack sie gelesen hat. Wenn eine spätere Nachricht zeigt, dass die Aufgabe bereits erledigt ist, etwa weil jemand darum gebeten und die andere Person zugestimmt hat, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kommt sie einen Tag lang zurück.

Wenn jemand nach dem Erstellen deines Entwurfs in derselben Unterhaltung geschrieben hat, hält **Senden** den Entwurf zurück: „Nicht gesendet: neue Nachricht im Thread“. Bei der Aufgabe wird diese Nachricht mit **Lesen** und **Für diese Nachricht neu machen** angezeigt. Eine Antwort, die du über **Lesen** sendest, zählt zur selben Aufgabe. Tippe noch einmal auf **Senden**, um den Entwurf unverändert zu senden.

Wenn eine neuere Nachricht den Plan ändert, zum Beispiel weil eine Feier an einen anderen Ort verlegt oder eine Buchung storniert wurde, aktualisiert The Machine ihre Aufgaben selbst. Eine Aufgabe, die weiterhin wichtig ist, folgt dem neuen Plan. Wenn nichts mehr zu tun ist, wechselt sie zu **Erledigt / verworfen** mit dem Status „Nicht nötig“. Im Chat steht „Aktualisiert:“ mit einer Begründung. Mit **Rückgängig** kommt die Aufgabe einen Tag lang zurück.

Bei deinen ersten Aufgaben zeigt ein kurzer Tipp die wichtigsten Aktionen: **Änderungen anfragen** und **Nicht nötig**. Außerdem weist er darauf hin, dass erst etwas gesendet wird, wenn du auf **Senden** tippst. Ein Tipp wird dauerhaft ausgeblendet, sobald du seine Schaltfläche verwendest oder auf × tippst.

An deinem ersten Tag begrüßt dich oben auf der Seite Aufgaben deine Machine und nennt die Person, die am längsten auf deine Antwort wartet. Diese Antwort wird zuerst vorbereitet, damit sie bei deiner Ankunft bereit ist.

Jede Aufgabe beginnt mit ihrem Titel. In der Zeile darunter steht ihr Status, wann sie fällig ist, wie oft sie wiederkehrt, um wen es geht, die Organisation, wenn eine beteiligt ist, aber nicht nur, weil jemand dort arbeitet, das Projekt, Privat, wenn alle Aufgaben angezeigt werden, und wann die Aufgabe eingegangen ist. Tippe auf einen Namen, um die Seite der Person im Graph zu öffnen.

Unter **Details** steht, dass du die Aufgabe selbst hinzugefügt hast, zu welchem Bereich sie gehört und welcher vollständige Wiederholungsrhythmus gilt. Wenn The Machine noch daran arbeitet, etwa mit „Wird vorbereitet…“ oder „Schreibt 3 Nachfassnachrichten …“, pulsiert ein kleiner Punkt neben dem Text sanft. Wenn dein Gerät weniger Bewegung anfordert, bleibt er still.

Bei einer längeren Zusammenfassung oder einem Entwurf werden die ersten Zeilen angezeigt und mit „…“ abgeschlossen. Mit **Mehr anzeigen** öffnest du den Rest.

Wenn im Graph ein Foto oder Logo für eine Person oder Organisation vorhanden ist, wird es angezeigt, andernfalls deren Initialen. Wenn ein Logo in dieser Größe unleserlich wäre, etwa weiß auf transparentem Hintergrund oder als breites Wortlogo, wird ebenfalls die Initiale angezeigt.

Manchmal steht in einer unaufdringlichen Zeile, was nicht bekannt ist, etwa „Letzter Kontakt vor 12 Tagen per E-Mail, seitdem nichts.“ Sie wird angezeigt, wenn der letzte Kontakt schon länger zurückliegt oder unbeantwortet ist, und nennt nicht verbundene Kanäle wie WhatsApp. Deine Machine sagt, was sie nicht weiß, statt zu raten.

Wenn ein nicht verbundener Kanal genannt wird, öffnet **Verbinden** daneben die Verbindung.

Ein Titel sagt, was zu tun ist, und ändert sich nur, wenn sich das ändert. Eine erledigte Aufgabe behält ihren Titel. Darunter steht, wie sie abgeschlossen wurde, etwa „Erledigt: Sam hat es am Dienstag unterschrieben“.

Über dem Entwurf steht in einer blassen Zeile die Nachricht, aus der er entstanden ist, mit dem Logo des Dienstes. Tippe darauf, um die Unterhaltung im selben Fenster wie den Posteingang zu öffnen: Ein Chat lässt sich als Chat selbst beantworten, mit einem Eingabefeld. Eine E-Mail wird als Thread mit **Antworten** darunter angezeigt. Das Logo über dem Entwurf zeigt, wohin er gesendet wird. So siehst du sofort, ob es eine Slack-Antwort oder eine E-Mail ist.

Wenn ein Entwurf auf den Beiträgen einer anderen Person an anderer Stelle beruht, etwa auf dem Vorschlag einer Teamkollegin in Slack, steht das in einer Zeile, etwa „Basiert auf Sam in #ops“. Tippe darauf, um die Nachricht zu lesen. Die Zeile verschwindet, wenn eine Aktualisierung den Entwurf ersetzt.

Ein Chat (Slack, WhatsApp, Telegram, Intercom …) wird als eine Unterhaltung angezeigt, vom ältesten zum neuesten Eintrag: die Nachrichten vor der Nachricht, um die es bei der Aufgabe geht, und die Antworten danach. In WhatsApp, Telegram oder Signal stehen deine Nachrichten rechts, wie in der App.

Die Nachrichten der Aufgabe sind in der Ansicht, im Chat und im E-Mail-Thread mit „Diese Aufgabe“ markiert. **Frühere Nachrichten anzeigen** oder nach oben scrollen fügt ältere Nachrichten hinzu. Bei einer E-Mail wird der restliche Thread darüber und darunter eingeklappt angezeigt. **Zurück zur Aufgabe**, gekennzeichnet durch einen Zurück-Pfeil im Menü **⋮**, schließt die Unterhaltung und zeigt wieder die Aufgabe.

In einer E-Mail- oder WhatsApp-Unterhaltung kannst du über die Büroklammer eine Datei anhängen, einen Screenshot in die Antwort einfügen oder Dateien auf die Unterhaltung ziehen. Siehe [Posteingang](inbox.md#open-and-reply).

Wenn die Unterhaltung in deinem Posteingang ist, öffnet **Im Posteingang öffnen** im Menü **⋮** sie dort bei derselben Nachricht. Mit der Zurück-Schaltfläche deines Browsers kehrst du zur Aufgabe zurück.

In einer Nur-Text-E-Mail werden ältere zitierte Nachrichten wie in Gmail hinter **•••** eingeklappt. Tippe darauf, um sie zu sehen. Links und Adressen werden als Links angezeigt, nie als roher Text `<mailto:…>`.

Du kannst eine E-Mail lesen und durch sie scrollen, während ihre Bilder noch geladen werden.

Unter [Posteingang](inbox.md#open-and-reply) findest du Informationen zu langen Unterhaltungstiteln, Absendernamen und breiten Tabellen.

Eine Nachricht wird von der Suche, dem Graph, den Antworten von Ask oder der letzten Prüfung auf dieselbe Weise geöffnet und mit „Diese Nachricht“ oder „Neue Nachrichten“ gekennzeichnet.

Mit **In Gmail öffnen** im Menü **⋮** oben rechts wird die E-Mail in dem Gmail-Konto geöffnet, bei dem sie eingegangen ist. Auf Android wird sie in der Gmail-App geöffnet, falls du sie installiert hast.

Unter **Details** einer E-Mail stehen nur Informationen, die im Kopfbereich fehlen, etwa vollständige Cc-Adressen, Bcc oder eine abweichende Antwortadresse. Gibt es nichts hinzuzufügen, bleibt der Bereich leer.

Bei einer Antwort in einem Slack-Thread wird auch angezeigt, was vor Beginn des Threads gesagt wurde. **In Slack öffnen** oder die App der Nachricht findest du im Menü **⋮**.

Unter **Details** stehen der Name, das Projekt und der Bereich der Aufgabe. Tippe darauf, um sie zu ändern. Außerdem stehen dort der Wiederholungsrhythmus, wann die Aufgabe eingegangen ist und wer sie hinzugefügt hat, deine letzte Notiz und das Ergebnis eines Programmieragenten. Über den Titel öffnest du den Chat. Eine erledigte Aufgabe bleibt kurz. Die ursprüngliche Nachricht steht unter **Details**.

Werte in eigenen Codefeldern haben eine Schaltfläche **Kopieren**. Wenn die Aufgabe eingeklappt ist, tippe zuerst auf **Mehr anzeigen**. Beim Kopieren landet nur der Wert in der Zwischenablage, einschließlich der Zeilenumbrüche.

Bei einer Aufgabe mit „Wartet auf“ wird deine letzte Nachricht an die andere Person verlinkt, auf deren Antwort du wartest: „E-Mail an Pat · Di“.

## Aufgabe selbst erstellen

Mit **Neue Aufgabe** (am Computer unter **Suchen**, auf dem Handy über **+** oder mit `N`) kannst du eine Aufgabe für alles erstellen. Dabei wird nichts gesendet. Wenn du weder **Arbeit** noch **Privat** auswählst, landet die Aufgabe dort, wo sie hingehört, je nachdem, um wen und was es geht. Auch die E-Mail, zu der die Aufgabe gehört, wird gefunden, selbst wenn sie schon älter ist.

Wenn du das Fenster schließt, bevor du die Aufgabe hinzufügst, bleiben dein Text und deine Auswahl für das nächste Mal erhalten, Dateien jedoch nicht. Mit **Verwerfen** in der Meldung werden sie entfernt.

- **Fällig**: Gib ein Datum oder eine Uhrzeit ein, etwa „morgen“, „nächsten Fr“, „3. Nov.“, „14 Uhr“ oder „in 2 Stunden“, auch in deiner eigenen Sprache. Das Kalendersymbol enthält Schnellauswahlen und **Datum wählen**.
- **Wiederholt sich**: Die Aufgabe kommt in einem bestimmten Rhythmus zurück. Siehe [Wiederkehrende Aufgaben](recurring.md).
- **Person**: Verknüpfe die Personen oder Unternehmen, um die es geht, bis zu 5.
- Nachrichtensymbol: Hänge die betreffende Nachricht an, etwa eine E-Mail, Slack-, Teams-, WhatsApp-, Telegram- oder eine andere Nachricht, die The Machine vorliegt. Suche nach Text oder Absender. Bei jedem Ergebnis stehen Quelle, Absender und Zeitpunkt.
- **Dateien**: Tippe auf die Büroklammer, füge einen Screenshot ein oder ziehe Dateien auf das Formular. Auf einem Handy kannst du mit der Kamera daneben ein Foto aufnehmen. Bis zu 5 Dateien, wie im Chat (siehe [Dateien hinzufügen](card-chat.md#add-files)). Mit × entfernst du eine Datei wieder.

Die Dateien bleiben bei der Aufgabe, und The Machine liest sie, während sie daran arbeitet. Auch Dateien allein reichen: The Machine erstellt aus einer PDF- oder Textdatei die Aufgabe. Ein Foto wird als kleines Bild angezeigt. Tippe darauf, um es in voller Größe zu sehen.
