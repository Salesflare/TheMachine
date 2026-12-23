---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bevor du den Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 4d2cf37a38a4bc2f
---
## Was „Ausführen“ macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine eigenen Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Aufgabe zum Kauf kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst ihn dann beim Bezahlen.

Der Button benennt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, Zahlung oder einem Formular, steht **Ausführen**. In jedem Fall wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Die Arbeit im Browser geht schnell: Ein schnelles Modell sucht, klickt, liest Seiten und füllt Formulare aus. Deine Machine prüft anschließend die Ergebnisse. Das Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas sendet, bezahlt oder löscht.

Während deine Machine im Browser arbeitet, zeigen die Aufgabe und der zugehörige Chat die Seite live, auch zwischen den einzelnen Schritten, bis die Arbeit dort abgeschlossen ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt und bietet **Stoppen**: Ein Klick beendet diesen Durchlauf sofort.

Im Browser wechselt ihr euch ab: Während du klickst oder etwas eingibst, wartet deine Machine. Sie macht etwa 10 Sekunden, nachdem du aufgehört hast, oder nachdem du die Ansicht geschlossen hast, weiter. Wenn sie dich auffordert, auf die Stelle zu klicken, an der du etwas eingeben möchtest, mach das zuerst.

Vor einer Nachfassnachricht oder Übergabe prüft deine Machine, ob neuere Antworten eingegangen sind, auch von einem Teammitglied. Wurde die Aufgabe bereits erledigt, steht das in der Aufgabe. Wenn deine Machine ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dazu.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Workflow klappt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten sie als Anleitung, niemals als Erlaubnis: Deine Machine wartet weiterhin auf dich, bevor sie etwas sendet oder bezahlt. Die Skills erscheinen unter **Lernen > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder bis du ihn wieder einschaltest.

## Nichts wird ohne deine Zustimmung gesendet

- Eine Antwort wird als Entwurf bereitgestellt. **Prüfen und senden** öffnet sie, sodass du sie bearbeiten kannst. Sie wird erst gesendet, wenn du **Jetzt senden** drückst (oder Strg+Eingabe, ⌘Enter auf einem Mac).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf dem Button **Wird gesendet…**. Schlägt das Speichern fehl, erscheint wieder der ursprüngliche Button und das Fenster erklärt den Grund.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über einen Button im zugehörigen Chat prüfen. Sie werden nacheinander angezeigt, jeweils mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich verschickt wurde.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** kannst du im selben Fenster sagen, was geändert werden soll. Deine Machine erstellt dann den Entwurf neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich ausführt, etwa das Absenden, Bezahlen oder Buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiterhin. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind. Wenn die Nachricht außerdem um etwas anderes gebeten hat oder auf deine Antwort wartet, bleibt die Aufgabe mit der zum Senden bereiten Antwort offen.
- Die Aufgabe und ihr Chat zeigen vor dem Antippen, was ein solcher Schritt sendet. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und der Hinweis angezeigt, ob ein Meeting-Link hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt auf eine andere Aufgabe, mit der dasselbe bereits erledigt wurde: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, denselben Vorgang, Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch dort nicht bestätigt wurde. Deine Machine prüft, bevor sie es erneut versucht. Eine übereinstimmende Summe, ein passender Zahlungsempfänger oder eine ähnliche Formulierung allein reichen dafür nie aus. Bei wiederkehrenden Aufgaben erscheint dieser Hinweis ebenfalls nie. Du kannst den Schritt trotzdem bestätigen.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest deine Termine für die entsprechenden Tage, bevor sie Zeiten vorschlägt. Wenn eine Nachricht einen Tag nennt, etwa „Freitag um 11“ oder „nächste Woche“, berücksichtigt sie von Anfang an, was dann in deinem Kalender steht.
- In einem Aufgabenchat wird ein Entwurf niemals mit derselben Nachricht gesendet, in der er erstellt wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** als **Vorbereitet**. In der Liste steht einmal der Hinweis, dass erst nach deiner Zustimmung etwas gesendet wird. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Bestätigung bereit ist. Wird die Arbeit ohne Entwurf oder Ergebnis beendet, weil deine Machine dich braucht, etwa für eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was benötigt wird. Dasselbe gilt, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). Dann steht **Ausführen** an erster Stelle. Das gilt auch für die Benachrichtigung und die morgendliche Zusammenfassung. Erst nachdem etwas gesendet wurde, steht dort, dass ein Entwurf gesendet wurde.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, trägt ebenfalls den Hinweis **Braucht dich**. Die Frage dazu steht darunter, und **Antworten** führt dich weiter. Der Entwurf bleibt in der Aufgabe. Du findest **Senden** unter **⋯** oder **Entwurf kopieren** über den Buttons. Ergänze die fehlenden Angaben selbst, dann ist der Entwurf wieder **Vorbereitet**.
- Bei einer Zwischenantwort, die nur die spätere Erledigung verspricht („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht darunter ein entsprechender Hinweis: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei langen Entwürfen werden die ersten 3 Zeilen angezeigt. **Mehr anzeigen** oder ein Tippen auf den Text zeigt den Rest. **Prüfen und senden** zeigt immer den vollständigen Entwurf.

Wenn zwei Ansätze infrage kommen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter dem Eingabefeld werden manchmal ein paar mögliche Änderungen für **Änderungen anfragen** vorgeschlagen. Tippe auf eine davon, um sie sofort anzufragen, so wie beim Eingeben und Speichern einer eigenen Anweisung. Wenn du etwas anderes möchtest, gib deine Anweisung selbst ein. Bei beiden Möglichkeiten wird die Nachricht nicht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## E-Mail bearbeiten

- Verwende die Buttons über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Buttons für eine Aufzählung und eine nummerierte Liste.
- Für einen Link ist eine Adresse erforderlich, die mit https:// beginnt. Eingefügter Text wird ohne Farben und Bilder als einfacher Text übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie gesendet wird. Drücke erneut **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird. Für Mail-Apps, die keine Formatierung anzeigen, wird zusätzlich eine einfache Textversion mitgesendet.

## Wenn es nicht geht

- „Das kann hier nicht gesendet werden.“ bedeutet, dass du den Entwurf über **Entwurf kopieren** kopierst und selbst sendest.
- Für einen Entwurf für eine Webseite, etwa ein Formular oder einen Beitrag, steht stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und sendet sie, nachdem du tippst.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, führt **Antworten** weiter: Sag, was benötigt wird, dann macht deine Machine weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung bei deiner Bank, führt **Als erledigt markieren** weiter.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten**. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht warum.
- Wurden mehrere Dinge angefragt? Zu jeder Frage gibt es eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal bereits mit deiner letzten Antwort ausgefüllt. Über **Antworten** werden alle Antworten zusammen gesendet.
- Bittet dich jemand um Informationen oder Dateien? Deine Machine entwirft eine Antwort mit den gefundenen Informationen und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur das, was auch ohne diese Angabe gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie entwirft keine Antwort, die nur sagt, dass noch etwas kommt.
- **Erneut versuchen** startet die Aufgabe noch einmal. Mit **Änderungen anfragen** kannst du um etwas anderes bitten. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- **Das dauert länger als üblich. Ein weiterer Versuch läuft.** bedeutet, dass beim ersten Versuch die Zeit abgelaufen ist. Der zweite Versuch macht mit dem weiter, was der erste herausgefunden hat. Wenn auch dieser nicht fertig wird, steht das in der Aufgabe und sie wartet auf dich.
- Ist die Aufgabe hängengeblieben, weil der Durchlauf selbst fehlgeschlagen ist? Nachdem deine Machine aktualisiert wurde, versucht sie diese Aufgabe automatisch noch einmal.
- Deine Machine wiederholt einen fehlgeschlagenen Durchlauf höchstens zweimal automatisch. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht, eine Nachricht von dir im zugehörigen Chat oder einen Klick auf **Erneut versuchen**.
- Wenn der KI-Dienst überlastet ist oder kurzzeitig nicht reagiert, steht das in der Aufgabe. Deine Machine macht dann mit einem von dir eingerichteten funktionierenden Ersatz weiter. Gibt es keinen, versucht sie es innerhalb weniger Sekunden erneut und danach bis zu sechs Stunden lang in größeren Abständen, ohne ihre üblichen Wiederholungsversuche zu nutzen. Wenn sie trotzdem nicht weitermachen kann, wähle **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einem kurzen Satz, was deine Machine gerade macht, etwa „E-Mail wird gelesen“, „PDF wird gelesen“, „Nachdenken“ oder „Entwurf wird geschrieben“. Die ausführlichen Schritte stehen im Aufgabenchat.
- Eine als **Wird vorbereitet…** gekennzeichnete Aufgabe startet innerhalb weniger Sekunden. Wenn sie warten muss, steht dort warum und ungefähr wann sie startet, etwa „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten geeigneten Aufgaben unter **Für dich** bereit, sofern es die Nutzung zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Entwürfe warten, während du **Ausführen** verwendest oder im Aufgabenchat um etwas bittest. Nichts wird ohne deine Zustimmung gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Ist das Nutzungslimit deines KI-Tarifs erreicht, steht das unter **Ausführen**. Die Aufgabe startet, sobald das Limit zurückgesetzt wird oder eine andere KI übernehmen kann.
- Eine Website fordert dich auf, dich anzumelden: Drücke **Anmelden** oder öffne über **Browser öffnen** den Browser und melde dich dort an. Danach macht deine Machine automatisch weiter. Falls nicht, drücke **Weiter**: Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldung anzeigt, sagt sie dir das, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält die Aufgabe an. In der Aufgabe steht, was benötigt wird. Wähle dann **Weiter** oder **Erneut versuchen**. Ist eine Quelle nicht verbunden, etwa Slack, führt **Slack verbinden** in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
