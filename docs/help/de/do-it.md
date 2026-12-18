---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Erst wenn du den Schritt bestätigst, wird etwas gesendet, bezahlt oder geändert.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 12a8ae9d8dea575a
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine eigenen Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst dann alles an der Kasse, bevor du bezahlst.

Die Schaltfläche sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. Die Schaltfläche bereitet es nur vor. Du prüfst alles, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten zu durchlaufen geht so schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und stoppt, bevor es auf etwas klickt, das etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, zeigen die Aufgabe und ihr Chat die Seite live, auch zwischen den einzelnen Schritten, bis sie dort fertig ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe öffnet er sich größer und mit **Stoppen**: Einmal drücken beendet den aktuellen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von einem Teammitglied. Wenn die Sache bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, verlinkt die Aufgabe darauf.

Wenn deine Machine eine schwierige Aufgabe auf einer Website oder in einem Ablauf erfolgreich erledigt, speichert sie die Schritte als Skill, ohne persönliche Angaben. Bei späteren Aufgaben auf dieser Website dienen die Schritte als Anleitung, niemals als Erlaubnis: Senden oder Bezahlen muss weiterhin von dir bestätigt werden. Die Skills findest du unter **Erkenntnisse > Skills**. Dort steht **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht mehr funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder bis du ihn wieder einschaltest.

## Nichts wird ohne dein Okay gesendet

- Eine Antwort wird als Entwurf angezeigt. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird er erst, wenn du **Jetzt senden** drückst oder Ctrl+Enter, auf einem Mac ⌘Enter.
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf der Schaltfläche **Wird gesendet…**. Wenn das Speichern fehlschlägt, erscheint die Schaltfläche wieder und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Jede E-Mail wird nacheinander angezeigt, mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich verschickt wurde.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist reiner Text.
- Mit **Änderungen anfragen** kannst du im selben Fenster sagen, was geändert werden soll. Deine Machine überarbeitet dann den Entwurf.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich ausführt, etwa etwas einzureichen, zu bezahlen oder zu buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiterhin. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- In der Aufgabe und ihrem Chat siehst du, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und ein möglicher Besprechungslink angezeigt.
- Bei der Suche nach einem passenden Termin berücksichtigt die Aufgabe verbundene Kalender: Deine Machine liest deine Termine für diese Tage, bevor sie Zeiten vorschlägt.
- Ein Entwurf wird im Chat einer Aufgabe niemals mit derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du ihn freigibst, wartet der Entwurf in **Für dich** unter **Vorbereitet**. In der Liste steht außerdem einmalig, dass nichts gesendet wird, bis du es freigibst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereit ist. Wenn die Arbeit ohne einen Entwurf oder ein Ergebnis endet, weil deine Machine etwas von dir braucht, etwa eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was gebraucht wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall steht **Ausführen** an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Eine Nachricht wird erst dann als gesendet bezeichnet, wenn sie tatsächlich versendet wurde.
- Auch bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht **Braucht dich**. Darunter steht die Frage, und **Antworten** führt dich weiter. Der Entwurf bleibt an der Aufgabe. **Senden** findest du unter **⋯** oder **Entwurf kopieren** über den Schaltflächen. Ergänze selbst, was fehlt, und der Status wechselt wieder zu **Vorbereitet**.
- Bei einer vorläufigen Antwort, die nur die spätere Erledigung verspricht („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Vorläufige Antwort bereit. Noch zu erledigen: das Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten 3 Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. **Prüfen und senden** zeigt immer den ganzen Entwurf.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Anschließend kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter dem Feld schlägt **Änderungen anfragen** manchmal einige Änderungen vor. Tippe auf eine, um sie sofort anzufragen, genau wie beim Eintippen und Speichern. Wenn du etwas anderes möchtest, gib deine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Direktnachricht in Slack oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Außerdem gibt es Schaltflächen für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird ohne Farben oder Bilder als reiner Text übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Anschließend wird angezeigt, wie die Nachricht verschickt wird. Drücke noch einmal **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so versendet, wie sie angezeigt wird, zusätzlich mit einer Nur-Text-Version für E-Mail-Apps, die keine Formatierung anzeigen.

## Wenn es nicht klappt

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei **Braucht dich** ohne etwas, das bereits gesendet, geöffnet oder gelesen werden kann, steht **Antworten** an erster Stelle: Sag, was gebraucht wird, und deine Machine macht weiter. Wenn du einen Schritt selbst erledigen musst, etwa eine Zahlung bei deiner Bank, steht **Als erledigt markieren** an erster Stelle.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten**. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht warum.
- Hast du mehrere Fragen gestellt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Feld, das manchmal bereits mit deiner letzten Antwort ausgefüllt ist. Mit **Antworten** sendest du alle Antworten zusammen.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine entwirft eine Antwort mit dem, was sie gefunden hat, und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur das, was auch ohne die fehlende Information gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie entwirft keine Antwort, die nur sagt, dass noch etwas kommt.
- Mit **Erneut versuchen** wird die Aufgabe noch einmal ausgeführt. Mit **Änderungen anfragen** bittest du um etwas anderes. Bei einer Aufgabe, die festhängt, steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Ist der Durchlauf selbst fehlgeschlagen? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe automatisch noch einmal.
- Einen fehlgeschlagenen Durchlauf versucht deine Machine höchstens zweimal automatisch erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht, eine Nachricht von dir in ihrem Chat oder auf **Erneut versuchen**.
- Wenn der KI-Dienst überlastet ist oder kurz nicht reagiert, steht das in der Aufgabe. Deine Machine macht dann mit einem von dir eingerichteten funktionierenden Ersatz weiter. Gibt es keinen, versucht sie es bis zu sechs Stunden lang in größeren Abständen erneut, ohne die üblichen Wiederholungsversuche zu verwenden. Kann sie danach immer noch nicht weitermachen, verwende **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einer kurzen Zeile, was deine Machine gerade macht, etwa „E-Mail wird gelesen“, „PDF wird gelesen“ oder „Entwurf wird geschrieben“. Die einzelnen Schritte findest du im Chat der Aufgabe.
- Eine als **Wird vorbereitet…** markierte Aufgabe startet innerhalb weniger Sekunden. Wenn deine Machine warten muss, steht dort warum und ungefähr wann es weitergeht, etwa „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten geeigneten Aufgaben in **Für dich** bereit, sofern die Nutzung es zulässt. Wenn du das Dashboard öffnest, erstellt sie der Reihe nach weitere Entwürfe. Während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst, warten die Entwürfe. Ohne dein Okay wird nichts gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website fordert dich auf, dich anzumelden: Drücke **Anmelden** oder **Browser öffnen** und melde dich dort an. Deine Machine macht dann automatisch weiter. Falls nicht, drücke **Weiter**. Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldung anzeigt, weist sie dich darauf hin, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält die Aufgabe an. In der Aufgabe steht, was gebraucht wird. Wähle dann **Weiter** oder **Erneut versuchen**. Ist eine Quelle wie Slack nicht verbunden, findest du in der Aufgabe **Slack verbinden**. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
