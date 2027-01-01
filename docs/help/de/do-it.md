---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bis du den jeweiligen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: f0e9ce0406ead846
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Dabei nutzt sie deine Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Kaufaufgabe kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst ihn dann an der Kasse, bevor du bezahlst.

Die Schaltfläche sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. In jedem Fall wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Die Arbeit im Browser geht schnell: Ein schnelles Modell sucht, klickt, liest Seiten und füllt Formulare aus. Deine Machine prüft, was dabei herauskommt. Das Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas sendet, bezahlt oder löscht.

Während deine Machine arbeitet, kannst du im Chat der Aufgabe etwas ergänzen. Sie berücksichtigt es dann (siehe [Aufgaben-Chat](card-chat.md#add-something-while-it-works)).

Während deine Machine im Browser arbeitet, zeigen die Aufgabe und ihr Chat die aktuelle Seite live an, auch zwischen einzelnen Schritten, bis die Arbeit dort erledigt ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Einmal drücken beendet diesen Durchlauf sofort.

Im Browser wechseln du und deine Machine euch ab: Während du klickst oder etwas eingibst, wartet sie. Etwa 10 Sekunden nachdem du aufgehört hast oder sobald du die Ansicht schließt, macht sie weiter. Wenn sie dich bittet, auf die Stelle zu klicken, an der du etwas eingeben möchtest, mach das zuerst.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von einem Teammitglied. Wenn die Sache schon erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, verlinkt die Aufgabe darauf.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf klappt, merkt sich deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten ihn als Anleitung, niemals als Erlaubnis: Zum Senden oder Bezahlen braucht sie weiterhin dein Okay. Die Skills findest du unter **Lernen > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Das bleibt so, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne dein Okay gesendet

- Eine Antwort wird als Entwurf bereitgestellt. **Prüfen und senden** öffnet sie, sodass du sie bearbeiten kannst. Gesendet wird sie erst, wenn du **Jetzt senden** drückst (oder Ctrl+Enter, ⌘Enter auf einem Mac).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf der Schaltfläche **Wird gesendet…**. Wenn das Speichern fehlschlägt, erscheint die Schaltfläche wieder und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Jede wird nacheinander angezeigt, mit **Weiter**. Im letzten Schritt werden alle gesendet. Eine E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich ausführt, etwa etwas einzureichen, zu bezahlen oder zu buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiterhin. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind. Wenn die Nachricht noch um etwas anderes gebeten hat oder man auf deine Antwort wartet, bleibt die Aufgabe mit der bereiten Antwort zum Senden offen.
- Die Aufgabe und ihr Chat zeigen, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Information angezeigt, ob ein Meeting-Link hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt zu einer anderen Aufgabe, die bereits dasselbe erledigt hat: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, Problem, denselben Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch nicht bestätigt wurde. Deine Machine prüft erst, bevor sie es erneut versucht. Ein passender Betrag, Zahlungsempfänger oder Wortlaut reicht allein nicht dafür. Bei wiederkehrenden Aufgaben wird dieser Hinweis nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Bei der Suche nach einem passenden Zeitpunkt berücksichtigt sie verbundene Kalender: Bevor sie Zeiten vorschlägt, liest sie deine Termine für diese Tage. Wenn eine Nachricht einen Tag nennt, etwa „Freitag um 11“ oder „nächste Woche“, weiß sie zunächst, was dann in deinem Kalender steht.
- In einem Aufgaben-Chat wird ein Entwurf niemals in derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht außerdem, dass nichts gesendet wird, bis du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis bereit zur Freigabe ist. Endet die Arbeit ohne Entwurf oder Ergebnis, weil deine Machine etwas von dir braucht, etwa eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was benötigt wird. Das gilt auch, wenn sie nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). Dann steht **Ausführen** an erster Stelle. Dasselbe gilt für Benachrichtigungen und die morgendliche Zusammenfassung. Erst wenn etwas tatsächlich gesendet wurde, steht dort, dass ein Entwurf gesendet wurde.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, steht ebenfalls auf **Braucht dich**: Die Frage steht darunter und **Antworten** führt weiter. Der Entwurf bleibt in der Aufgabe. Seine Schaltfläche **Senden** findest du unter **⋯** oder **Entwurf kopieren** über den Schaltflächen. Ergänze selbst die fehlenden Angaben, dann steht die Aufgabe wieder auf **Vorbereitet**.
- Eine vorläufige Antwort, die nur verspricht, die Arbeit zu erledigen („Ich melde mich mit dem Angebot“), steht auf **Braucht dich**: „Antwort zum Überbrücken bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle und die Aufgabe bleibt danach offen.
- Ein Entwurf, der so gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten 3 Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. **Prüfen und senden** zeigt immer den vollständigen Entwurf.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf über **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter dem Eingabefeld schlägt **Änderungen anfragen** manchmal ein paar Änderungen vor. Tippe auf eine, um sie sofort anzufordern, so als hättest du sie eingegeben und gespeichert. Für etwas anderes gib deine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann sie eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Nutze die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Schaltflächen für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird ohne Farben und Bilder übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Anschließend wird angezeigt, wie die Nachricht gesendet wird. Drücke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird. Für E-Mail-Apps, die keine Formatierung anzeigen, wird zusätzlich eine einfache Textversion mitgesendet.

## Wenn es nicht klappt

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf über **Entwurf kopieren** kopierst und selbst sendest.
- Ein Entwurf für eine Webseite, etwa ein Formular oder ein Beitrag, hat stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und sendet sie ab, sobald du darauf tippst.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, steht **Antworten** an erster Stelle: Sag, was benötigt wird, und deine Machine macht weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung in deiner Bank, steht **Als erledigt markieren** an erster Stelle.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten** darauf. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht warum.
- Wurden mehrere Dinge angefragt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal bereits mit der Antwort vom letzten Mal ausgefüllt. Über **Antworten** werden alle zusammen abgeschickt.
- Bittet dich jemand um Informationen oder Dateien? Deine Machine entwirft eine Antwort mit dem, was sie gefunden hat, und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Sie bittet dich darum und entwirft nur, was auch ohne diese Angabe gesendet werden kann, etwa eine Antwort, die einen Termin bestätigt. Sie entwirft keine Antwort, die nur sagt, dass noch etwas nachgereicht wird.
- **Erneut versuchen** startet die Aufgabe noch einmal. **Änderungen anfragen** bittet um etwas anderes. Bei einer Aufgabe, die festhängt, steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- **Das dauert länger als sonst. Es wird noch einmal versucht.** bedeutet, dass beim ersten Versuch die Zeit abgelaufen ist. Beim zweiten Versuch macht deine Machine mit dem weiter, was sie beim ersten herausgefunden hat. Klappt es auch dann nicht, steht das in der Aufgabe und sie wartet auf dich.
- Hängt die Aufgabe fest, weil der Durchlauf selbst fehlgeschlagen ist? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe automatisch noch einmal.
- Einen fehlgeschlagenen Durchlauf versucht sie höchstens zweimal automatisch erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Nachricht im Chat, oder darauf, dass du **Erneut versuchen** auswählst.
- Wenn der KI-Dienst überlastet ist oder kurz nicht reagiert, steht das in der Aufgabe. Deine Machine macht dann mit einem von dir eingerichteten funktionierenden Ersatz weiter. Wenn es keinen gibt, versucht sie es innerhalb weniger Sekunden erneut und danach in längeren Abständen, bis zu sechs Stunden lang, ohne die üblichen Wiederholungsversuche zu nutzen. Kann sie immer noch nicht weitermachen, wähle **Erneut versuchen**.
- Während sie etwas vorbereitet, steht in der Aufgabe in einer schlichten Zeile, was deine Machine gerade tut, etwa „Liest die E-Mail“, „Liest das PDF“, „Denkt nach“ oder „Schreibt den Entwurf“. Der Roboter daneben macht dasselbe: Er liest, tippt oder denkt nach. Wenn deine Machine etwas von dir braucht, steht er mit einem Ausrufezeichen neben der Frage. Wenn etwas nicht geklappt hat, sieht er neben dem Grund betreten aus. Ist auf deinem Gerät reduzierte Bewegung eingestellt, bleibt er still. Die einzelnen Schritte findest du im Chat der Aufgabe.
- Während deine Machine eine Nachricht schreibt, wächst der Entwurf sichtbar, sowohl in der Aufgabe als auch im Chat. Die Schaltflächen zum Senden erscheinen, sobald sie den Entwurf geprüft und gespeichert hat. Der endgültige Text kann leicht von dem abweichen, was du gesehen hast.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** beginnt innerhalb weniger Sekunden. Wenn sie warten muss, steht dort warum und ungefähr wie lange, etwa „Beginnt nach der aktuellen Aufgabe“.
- Wenn es die Nutzung zulässt, hält deine Machine die wichtigsten berechtigten Aufgaben unter **Für dich** bereit. Wenn du das Dashboard öffnest, entwirft sie weitere Antworten in der Reihenfolge der Liste. Entwürfe warten, während du **Ausführen** verwendest oder in einem Aufgaben-Chat um etwas bittest. Ohne dein Okay wird nichts gesendet.
- **Ausführen** hat Vorrang vor Entwürfen im Hintergrund. Wenn das Nutzungslimit deines KI-Abos erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wird oder eine andere KI übernehmen kann. Drücke bei einer Aufgabe auf **Ausführen** oder schreibe in den Chat der Aufgabe. The Machine versucht es sofort erneut, höchstens einmal pro Minute.
- Eine Website fordert dich auf, dich anzumelden: Drücke auf **Anmelden** oder wähle **Browser öffnen** und melde dich dort an. Danach macht deine Machine automatisch weiter. Falls nicht, drücke auf **Weiter**. Deine Machine prüft zuerst erneut ihren Browser. Wenn die Website dort weiterhin die Anmeldung anzeigt, sagt sie dir Bescheid, statt von vorn anzufangen.
- Ein Code, der an dein Handy gesendet wurde, oder eine fehlende Berechtigung hält die Aufgabe an. In der Aufgabe steht, was benötigt wird. Wähle dann **Weiter** oder **Erneut versuchen**. Wenn eine Quelle nicht verbunden ist, etwa Slack, führt **Slack verbinden** direkt in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
