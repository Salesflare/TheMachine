---
title: „Ausführen“ und was gesendet wird
area: cards
summary: „Ausführen“ bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bevor du diesen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: aa61d66b07906dab
---
## Was „Ausführen“ macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet dafür deine eigenen Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst dann alles an der Kasse, bevor du bezahlst.

Die Schaltfläche sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. In jedem Fall wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten durchzugehen geht schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält vor einem Klick an, der etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, zeigen die Aufgabe und ihr Chat die Seite live an, auch zwischen den einzelnen Schritten, bis sie dort fertig ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt und enthält **Stoppen**: Ein Klick darauf beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von einem Teammitglied. Wenn die Sache bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dazu.

Wenn deine Machine eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf erfolgreich erledigt, speichert sie die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten die Schritte als Anleitung, aber nicht als Erlaubnis: Senden und Bezahlen musst weiterhin du bestätigen. Die Skills werden unter **Einstellungen > Skills** als **Aus einer Aufgabe gelernt** angezeigt.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne dein Ja gesendet

- Eine Antwort wird als Entwurf zurückgegeben. **Prüfen und senden** öffnet sie, damit du sie bearbeiten kannst. Sie wird erst gesendet, wenn du **Jetzt senden** drückst (oder Strg+Enter, ⌘Enter auf einem Mac).
- Während Änderungen gespeichert und das Senden gestartet werden, steht auf der Schaltfläche **Wird gesendet…**. Wenn das Speichern fehlschlägt, erscheint die Schaltfläche wieder und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Sie werden nacheinander angezeigt, jeweils mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine erstellt dann den Entwurf neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich ausführt, etwa absenden, bezahlen oder buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiter. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen vor dem Antippen, was bei einem solchen Schritt gesendet wird. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und der Hinweis angezeigt, ob ein Besprechungslink hinzugefügt wird.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest die Termine an den betreffenden Tagen, bevor sie Zeiten vorschlägt.
- Im Chat einer Aufgabe wird ein Entwurf niemals mit derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** als **Vorbereitet**. In der Liste steht einmal, dass nichts gesendet wird, bis du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereitsteht. Wenn die Arbeit ohne Entwurf oder Ergebnis endet, weil deine Machine dich braucht, etwa für eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was sie braucht. Das gilt auch, wenn sie nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“), mit **Ausführen** an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Es wird erst dann angezeigt, dass ein Entwurf gesendet wurde, wenn er tatsächlich rausgegangen ist.
- Bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht ebenfalls **Braucht dich**: Die Frage wird darunter angezeigt, und **Antworten** führt dich weiter. Der Entwurf bleibt in der Aufgabe. **Senden** findest du unter **⋯** oder **Entwurf kopieren** oberhalb der Schaltflächen. Ergänze die fehlende Information selbst, dann ist der Entwurf wieder **Vorbereitet**.
- Bei einer Zwischenantwort, die nur verspricht, dass die Arbeit erledigt wird („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der direkt gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Mit **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. Unter **Prüfen und senden** wird immer der ganze Entwurf angezeigt.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal einige Bearbeitungsvorschläge angezeigt. Tippe auf einen, um ihn sofort anzufordern, so wie wenn du ihn eingibst und speicherst. Wenn du etwas anderes möchtest, gib deine eigene Anweisung ein. Bei beiden Schritten wird die Nachricht nicht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Schaltflächen für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird als einfacher Text übernommen, ohne Farben oder Bilder.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie gesendet wird. Drücke erneut **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird, zusätzlich mit einer einfachen Textversion für E-Mail-Apps, die keine Formatierung anzeigen.

## Wenn es nicht geht

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, führt **Antworten** weiter: Sag, was gebraucht wird, dann macht deine Machine weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung bei deiner Bank, führt **Als erledigt markieren** weiter.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten**. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht warum.
- Wurden mehrere Dinge gefragt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal bereits mit deiner letzten Antwort ausgefüllt. Mit **Antworten** sendest du alle Antworten zusammen.
- Bittet dich jemand um Informationen oder Dateien? Deine Machine entwirft eine Antwort mit den gefundenen Informationen und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur, was auch ohne diese Information gesendet werden kann, etwa eine Antwort zur Bestätigung eines Termins. Sie entwirft keine Antwort, die nur sagt, dass noch etwas nachkommt.
- **Erneut versuchen** startet die Aufgabe noch einmal. Mit **Änderungen anfragen** bittest du um etwas anderes. Bei einer Aufgabe, die festhängt, steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Ist die Aufgabe fehlgeschlagen, weil der Durchlauf selbst nicht funktioniert hat? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe noch einmal von selbst.
- Einen fehlgeschlagenen Durchlauf versucht deine Machine höchstens zweimal selbst erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Nachricht im Chat, oder darauf, dass du **Erneut versuchen** drückst.
- Während der Vorbereitung steht in der Aufgabe in einfachen Worten, was deine Machine gerade macht, etwa „Liest die E-Mail“, „Liest das PDF“ oder „Schreibt den Entwurf“. Die ausführlichen Schritte stehen im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** beginnt innerhalb weniger Sekunden. Wenn sie warten muss, sagt sie warum und ungefähr wie lange, etwa „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten geeigneten Aufgaben unter **Für dich** bereit, sofern die Nutzung es zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anforderst, warten die Entwürfe. Nichts wird ohne dein Ja gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website fordert dich auf, dich anzumelden: Drücke **Anmelden** oder **Browser öffnen** und melde dich dort an. Danach macht deine Machine selbstständig weiter. Falls nicht, drücke **Weiter**: Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldeseite anzeigt, sagt sie dir Bescheid, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was sie braucht. Danach kannst du **Weiter** oder **Erneut versuchen** drücken. Ist eine Quelle nicht verbunden, etwa Slack, führt **Slack verbinden** in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine selbstständig weiter.
