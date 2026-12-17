---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bis du diesen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 56cbb24bf2e0025e
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort als Entwurf zu schreiben, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Kaufaufgabe kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst anschließend die Bestellung an der Kasse, bevor du bezahlst.

Die Schaltfläche sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, Zahlung oder einem Formular, steht **Ausführen**. In jedem Fall wird nur etwas vorbereitet. Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten zu durchlaufen geht schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und stoppt, bevor es auf eine Schaltfläche klickt, die etwas sendet, bezahlt oder löscht.

Während deine Machine im Browser arbeitet, zeigen die Aufgabe und ihr Chat die Seite live, auch zwischen einzelnen Schritten, bis die Arbeit dort abgeschlossen ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Ein Klick darauf beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft deine Machine, ob neue Antworten eingegangen sind, auch von Teammitgliedern. Wenn die Aufgabe bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dazu.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Ablauf klappt, speichert deine Machine die Schritte als Skill, ohne persönliche Daten. Bei späteren Aufgaben auf dieser Website dienen sie als Anleitung, niemals als Erlaubnis: Senden oder Bezahlen musst du weiterhin selbst bestätigen. Die Skills erscheinen unter **Einstellungen > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht mehr funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne deine Zustimmung gesendet

- Eine Antwort kommt als Entwurf zurück. **Prüfen und senden** öffnet sie, damit du sie bearbeiten kannst. Sie wird erst gesendet, wenn du **Jetzt senden** drückst (oder Ctrl+Enter, auf einem Mac ⌘Enter).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf der Schaltfläche **Wird gesendet…**. Schlägt das Speichern fehl, erscheint die Schaltfläche wieder und das Fenster erklärt den Grund.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Sie werden nacheinander angezeigt, jeweils mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich verschickt wurde.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** kannst du im selben Fenster sagen, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich abschließt, etwa Absenden, Bezahlen oder Buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiter. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen dir, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und ein möglicher Besprechungslink angezeigt.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest deine Termine für die betreffenden Tage, bevor sie dir Zeiten vorschlägt.
- In einem Aufgabenchat wird ein Entwurf niemals in derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht einmalig, dass erst nach deiner Zustimmung etwas gesendet wird. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Bestätigung bereitsteht. Endet die Arbeit ohne Entwurf oder Ergebnis, weil deine Machine dich braucht (etwa für eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl), steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was benötigt wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). **Ausführen** wird dann zuerst angezeigt. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Ein Entwurf wird erst dann als gesendet bezeichnet, wenn er tatsächlich verschickt wurde.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, wird ebenfalls mit **Braucht dich** gekennzeichnet. Die Frage steht darunter, und über **Antworten** kannst du darauf eingehen. Der Entwurf bleibt erhalten. **Senden** findest du unter **⋯** oder **Entwurf kopieren** oberhalb der Schaltflächen. Ergänze die fehlenden Angaben selbst. Danach steht wieder **Vorbereitet** in der Aufgabe.
- Eine Zwischenmeldung, die nur verspricht, die Arbeit zu erledigen („Ich melde mich mit dem Angebot“), wird mit **Braucht dich** gekennzeichnet: „Zwischenmeldung bereit. Noch zu erledigen: das Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach geöffnet.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Gibt es noch etwas, das verbessert werden könnte, steht es darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. **Mehr anzeigen** oder ein Tipp auf den Text öffnet den Rest. Über **Prüfen und senden** wird immer der ganze Entwurf angezeigt.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf über **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Anschließend kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal einige mögliche Änderungen unter dem Eingabefeld vorgeschlagen. Tippe auf eine davon, um sie sofort anzufragen. Das funktioniert genauso, wie sie einzutippen und zu speichern. Wenn du etwas anderes möchtest, gib deine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung erfährst du, was sie senden kann.

## E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf dem Mac). Es gibt auch Schaltflächen für Listen mit Aufzählungszeichen und nummerierte Listen.
- Ein Link muss mit https:// beginnen. Eingefügter Text wird ohne Farben oder Bilder als einfacher Text übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt, wie sie gesendet wird. Drücke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird, zusammen mit einer Nur-Text-Version für E-Mail-Apps, die keine Formatierung anzeigen.

## Wenn es nicht klappt

- „Das kann nicht von hier aus gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, wird zuerst **Antworten** angezeigt. Sag, was benötigt wird, und deine Machine macht weiter. Einen Schritt, den du selbst erledigen musst, etwa eine Zahlung über deine Bank, kannst du über **Als erledigt markieren** kennzeichnen.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten**. **Hängt fest** bedeutet, dass sie ohne Frage angehalten wurde. In der Aufgabe steht warum.
- Wurden mehrere Dinge gefragt? Für jede Frage gibt es eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal schon mit deiner letzten Antwort ausgefüllt. Über **Antworten** sendest du alle Antworten zusammen.
- Bittet dich jemand um Informationen oder Dateien? Deine Machine erstellt einen Antwortentwurf mit den gefundenen Informationen und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und erstellt nur den Teil, der auch ohne diese Information gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie erstellt keinen Entwurf, der nur sagt, dass die eigentliche Antwort noch kommt.
- **Erneut versuchen** startet die Aufgabe noch einmal. Über **Änderungen anfragen** kannst du etwas anderes anfordern. Bei einer festgefahrenen Aufgabe wird **Erneut versuchen** zuerst angezeigt. Unter **Details** siehst du, was deine Machine versucht hat.
- Ist der Durchlauf selbst fehlgeschlagen und die Aufgabe hängt deshalb fest? Nach einer Aktualisierung deiner Machine versucht sie die Aufgabe automatisch noch einmal.
- Einen fehlgeschlagenen Durchlauf wiederholt deine Machine höchstens zweimal automatisch. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht, deine Nachricht im Aufgabenchat oder einen Klick auf **Erneut versuchen**.
- Ist der KI-Dienst überlastet oder antwortet er kurzzeitig nicht, steht das in der Aufgabe. Deine Machine macht mit einem von dir eingerichteten funktionierenden Ersatz weiter. Gibt es keinen, versucht sie es bis zu sechs Stunden lang in größeren Abständen erneut, ohne ihre üblichen Wiederholungsversuche zu verwenden. Kann sie danach immer noch nicht weitermachen, klicke auf **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einer einfachen Zeile, was deine Machine gerade macht, etwa „Liest die E-Mail“, „Liest das PDF“ oder „Schreibt den Entwurf“. Die einzelnen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** beginnt innerhalb weniger Sekunden. Muss sie warten, steht dort warum und ungefähr wie lange, etwa „Beginnt nach der aktuellen Aufgabe“.
- Wenn es die Nutzung zulässt, hält deine Machine die wichtigsten passenden Aufgaben unter **Für dich** bereit. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst, warten die Entwürfe. Ohne deine Zustimmung wird nichts gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Ist das Nutzungslimit deines KI-Plans erreicht, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website bittet dich, dich anzumelden: Drücke auf **Anmelden** oder auf **Browser öffnen** und melde dich dort an. Danach macht deine Machine automatisch weiter. Falls nicht, drücke auf **Weiter**. Zuerst prüft deine Machine den Browser erneut. Wird dort weiterhin die Anmeldeseite angezeigt, weist sie dich darauf hin, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was benötigt wird. Wähle dann **Weiter** oder **Erneut versuchen**. Ist eine Quelle nicht verbunden, etwa Slack, wird in der Aufgabe **Slack verbinden** angezeigt. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
