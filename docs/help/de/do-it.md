---
title: Ausführen und was gesendet wird
area: cards
summary: „Ausführen“ bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bevor du diesen Schritt freigibst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 0d95d5ad96887e1e
---
## Was „Ausführen“ macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet dafür deine eigenen Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Kaufaufgabe kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst und bezahlst dann beim Bezahlvorgang.

Die Schaltfläche sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, Zahlung oder einem Formular, steht **Ausführen**. Damit wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Die Arbeit im Browser geht schnell: Ein schnelles Modell sucht, klickt, liest Seiten und füllt Formulare aus. Deine Machine prüft, was dabei herauskommt. Das Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas sendet, bezahlt oder löscht.

Während die Arbeit im Browser läuft, zeigen die Aufgabe und ihr Chat die jeweilige Seite live an, auch zwischen einzelnen Schritten, bis die Arbeit dort abgeschlossen ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt und du siehst **Stoppen**: Einmal drücken beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von einem Teammitglied. Wenn die Sache bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dazu.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf gelingt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten sie als Anleitung, aber niemals als Erlaubnis: Senden oder Bezahlen wartet weiterhin auf deine Freigabe. Sie erscheinen unter **Erkenntnisse > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines Skills bei drei Aufgaben hintereinander nicht mehr funktionieren, schaltet deine Machine ihn aus. Das bleibt so, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne dein Ja gesendet

- Eine Antwort wird als Entwurf zurückgegeben. **Prüfen und senden** öffnet ihn zum Bearbeiten. Gesendet wird er erst, wenn du **Jetzt senden** drückst (oder Strg+Eingabe, ⌘Eingabe auf einem Mac).
- Während die Schaltfläche Änderungen speichert und den Versand startet, steht dort **Wird gesendet…**. Wenn das Speichern fehlschlägt, erscheint die Schaltfläche wieder und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Jede E-Mail wird nacheinander angezeigt. Mit **Weiter** kommst du zur nächsten, und im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine überarbeitet dann den Entwurf.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Bei einem Schritt, der etwas verbindlich macht, etwa beim Absenden, Bezahlen oder Buchen, wartet deine Machine auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, bleiben die anderen weiterhin offen. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was bei einem solchen Schritt gesendet wird, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und ein möglicher Besprechungslink angezeigt.
- **Schon erledigt** über einem Schritt verlinkt zu einer anderen Aufgabe, die dasselbe bereits erledigt hat: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, dieselbe Anfrage, denselben Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch dort nicht bestätigt wurde. Deine Machine prüft nach, bevor sie es erneut versucht. Ein übereinstimmender Betrag, Zahlungsempfänger oder Wortlaut allein reicht dafür nie aus. Bei wiederkehrenden Aufgaben wird dieser Hinweis ebenfalls nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest deine Termine für diese Tage, bevor sie Zeiten vorschlägt. Wenn in einer Nachricht ein Tag genannt wird, etwa „Freitag um 11“ oder „nächste Woche“, weiß sie gleich, was dann in deinem Kalender steht.
- In einem Aufgabenchat wird ein Entwurf niemals in derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** als **Vorbereitet**. In der Liste steht einmal, dass nichts gesendet wird, bis du es freigibst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereit ist. Wenn die Arbeit ohne ein Ergebnis endet, weil sie dich braucht, etwa für eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl, steht dort stattdessen **Braucht dich**. Darunter steht, was benötigt wird. Das gilt auch, wenn die Aufgabe nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall steht **Ausführen** an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Erst wenn etwas tatsächlich gesendet wurde, steht dort, dass ein Entwurf rausgegangen ist.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, ist ebenfalls mit **Braucht dich** gekennzeichnet. Die Frage steht direkt darunter, und **Antworten** führt dich weiter. Der Entwurf bleibt in der Aufgabe. **Senden** findest du unter **⋯**, **Entwurf kopieren** über den Schaltflächen. Ergänze selbst, was fehlt, und der Status lautet wieder **Vorbereitet**.
- Bei einer Zwischenantwort, die nur die spätere Erledigung verspricht („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Mit **Mehr anzeigen** oder durch Tippen auf den Text wird der Rest geöffnet. **Prüfen und senden** zeigt immer den gesamten Entwurf.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter dem Eingabefeld schlägt **Änderungen anfragen** manchmal einige Anpassungen vor. Tippe auf eine davon, um sie sofort anzufragen, genau wie beim Eintippen und Speichern. Für eine andere Änderung gib deine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Schaltflächen für Listen mit Aufzählungszeichen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird ohne Farben oder Bilder als einfacher Text übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie versendet wird. Drücke erneut **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so versendet, wie sie angezeigt wird. Für Mail-Apps, die keine Formatierung anzeigen, wird zusätzlich eine einfache Textversion mitgeschickt.

## Wenn es nicht klappt

- „Das lässt sich von hier aus nicht senden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopieren und selbst senden musst.
- Bei einem Entwurf für eine Webseite, etwa ein Formular oder einen Beitrag, steht stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und sendet sie ab, nachdem du darauf getippt hast.
- Bei **Braucht dich**, wenn noch nichts bereitsteht, das gesendet, geöffnet oder gelesen werden kann, führt **Antworten** weiter: Sag, was benötigt wird, und die Arbeit geht weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung bei deiner Bank, führt **Als erledigt markieren** weiter.
- **Braucht deine Hilfe** bedeutet, dass eine Frage offen ist: **Antworten**. **Hängt fest** bedeutet, dass die Arbeit ohne offene Frage angehalten wurde. In der Aufgabe steht warum.
- Hast du mehr als eine Frage gestellt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld. Manchmal ist es bereits mit deiner letzten Antwort ausgefüllt. Mit **Antworten** werden alle Antworten zusammen gesendet.
- Bittet dich jemand um Informationen oder Dateien? Deine Machine entwirft eine Antwort mit dem, was sie gefunden hat, und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur, was auch ohne diese Information gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie entwirft keine Antwort, die nur sagt, dass noch etwas kommt.
- **Erneut versuchen** führt die Aufgabe noch einmal aus. **Änderungen anfragen** bittet um etwas anderes. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was versucht wurde.
- **Das dauert länger als sonst. Es wird noch einmal versucht.** bedeutet, dass der erste Versuch zu lange gedauert hat. Der zweite Versuch macht dort weiter, wo der erste aufgehört hat. Wenn auch dieser nicht fertig wird, sagt die Aufgabe Bescheid und wartet auf dich.
- Ist die Aufgabe stecken geblieben, weil der Durchlauf selbst fehlgeschlagen ist? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe noch einmal.
- Sie versucht einen fehlgeschlagenen Durchlauf höchstens zweimal selbst erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Nachricht im Chat, oder darauf, dass du **Erneut versuchen** auswählst.
- Wenn der KI-Dienst überlastet ist oder vorübergehend nicht reagiert, sagt die Aufgabe Bescheid und macht mit einer von dir eingerichteten funktionierenden Ausweichoption weiter. Gibt es keine, versucht sie es innerhalb weniger Sekunden erneut und danach in größeren Abständen, bis zu sechs Stunden lang. Dabei werden die üblichen Wiederholungsversuche nicht verwendet. Wenn sie trotzdem nicht weitermachen kann, wähle **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einer einfachen Zeile, was deine Machine gerade macht, etwa „E-Mail wird gelesen“, „PDF wird gelesen“, „Wird überlegt“ oder „Entwurf wird geschrieben“. Die ausführlichen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** startet innerhalb weniger Sekunden. Wenn sie warten muss, sagt sie warum und ungefähr wie lange, etwa „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten geeigneten Aufgaben unter **Für dich** bereit, sofern die Nutzung es zulässt. Wenn du das Dashboard öffnest, entwirft sie weitere Aufgaben der Reihe nach. Entwürfe warten, während du **Ausführen** verwendest oder im Chat einer Aufgabe um etwas bittest. Ohne dein Ja wird nichts gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wird oder eine andere KI übernehmen kann.
- Eine Website fordert dich auf, dich anzumelden: Wähle **Anmelden** oder **Browser öffnen** und melde dich dort an. Danach macht deine Machine selbstständig weiter. Falls nicht, wähle **Weiter**: Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldeseite zeigt, sagt sie Bescheid, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält die Arbeit an. Die Aufgabe sagt, was benötigt wird. Wähle dann **Weiter** oder **Erneut versuchen**. Ist eine Quelle nicht verbunden, etwa Slack, führt **Slack verbinden** in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine selbstständig weiter.
