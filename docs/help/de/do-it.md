---
title: Ausführen und was dabei gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Erst wenn du den jeweiligen Schritt bestätigst, wird etwas gesendet, bezahlt oder geändert.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1a0976de28869797
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort als Entwurf zu schreiben, etwas nachzuschlagen oder ein Formular auszufüllen. Sie nutzt deine Konten und ihren eigenen Browser, so wie du es auch tun würdest.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst deine Bestellung, bevor du zur Kasse gehst und bezahlst.

Die Schaltfläche nennt, was sie schreibt: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, zum Beispiel einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. In jedem Fall wird nur etwas vorbereitet. Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten durchzugehen geht schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, zeigen die Aufgabe und ihr Chat die Seite live, auch zwischen den einzelnen Schritten, bis die Arbeit dort erledigt ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Einmal tippen beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft deine Machine, ob es neuere Antworten gibt, auch von Teammitgliedern. Wenn sich die Sache bereits erledigt hat, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, verlinkt die Aufgabe darauf.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Ablauf klappt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten den Skill als Anleitung, aber niemals als Erlaubnis: Zum Senden oder Bezahlen brauchst du weiterhin deine Zustimmung. Die Skills findest du unter **Lernen > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht mehr funktionieren, deaktiviert deine Machine ihn. Das bleibt so, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder aktivierst.

## Nichts wird ohne deine Zustimmung gesendet

- Eine Antwort kommt als Entwurf zurück. **Prüfen und senden** öffnet sie, damit du sie bearbeiten kannst. Gesendet wird sie erst, wenn du **Jetzt senden** drückst (oder Strg+Enter, ⌘Enter auf einem Mac).
- Beim Speichern deiner Änderungen und Starten des Versands steht auf der Schaltfläche **Wird gesendet…**. Wenn das Speichern fehlschlägt, erscheint die Schaltfläche wieder und das Fenster erklärt den Grund.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche in ihrem Chat prüfen. Jede E-Mail wird nacheinander angezeigt, mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich verschickt wurde.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, mit Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist reiner Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich ausführt, zum Beispiel Absenden, Bezahlen oder Buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiterhin. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit und Gäste angezeigt, ebenso wie der Hinweis, ob ein Meeting-Link hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt auf eine andere Aufgabe, die bereits dasselbe erledigt hat: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, dieselbe Aufgabe, denselben Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch dort nicht bestätigt wurde. Deine Machine prüft erst, bevor sie es erneut versucht. Ein passender Betrag, Zahlungsempfänger oder Wortlaut allein reicht dafür nie aus. Bei wiederkehrenden Aufgaben wird dieser Hinweis ebenfalls nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Bei der Suche nach einem passenden Zeitpunkt berücksichtigt deine Machine verbundene Kalender: Sie liest deine Termine für die betreffenden Tage, bevor sie Zeiten vorschlägt.
- In einem Aufgaben-Chat wird ein Entwurf niemals in derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht außerdem, dass nichts gesendet wird, bevor du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Bestätigung bereit ist. Wenn die Arbeit ohne Entwurf oder Ergebnis endet, weil deine Machine dich braucht, etwa für eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was gebraucht wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall steht **Ausführen** an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Erst wenn etwas tatsächlich gesendet wurde, steht dort, dass ein Entwurf gesendet wurde.
- Ein Entwurf, der noch nicht verwendet werden kann, zum Beispiel ein Angebot ohne Preis, trägt ebenfalls den Status **Braucht dich**. Die Frage dazu steht direkt darunter, und über **Antworten** gelangst du dorthin. Der Entwurf bleibt in der Aufgabe. **Senden** findest du unter **⋯** oder **Entwurf kopieren** über den Schaltflächen. Ergänze selbst, was fehlt, und der Status wechselt wieder zu **Vorbereitet**.
- Eine Eingangsbestätigung, die nur verspricht, dass die Arbeit noch erledigt wird („Ich melde mich mit dem Angebot“), trägt den Status **Braucht dich**. Darunter steht: „Eingangsbestätigung bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der so verwendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten 3 Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text wird der Rest geöffnet. **Prüfen und senden** zeigt immer den gesamten Entwurf.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf über **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter dem Eingabefeld schlägt **Änderungen anfragen** manchmal ein paar Bearbeitungen vor. Tippe auf einen Vorschlag, um ihn sofort anzufordern. Das ist dasselbe, als würdest du ihn eingeben und speichern. Wenn du etwas anderes möchtest, gib deine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Direktnachricht in Slack oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Schaltflächen für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird als reiner Text übernommen, ohne Farben oder Bilder.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie gesendet wird. Drücke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird, zusätzlich mit einer Nur-Text-Kopie für Mail-Apps, die keine Formatierung anzeigen.

## Wenn es nicht geht

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf über **Entwurf kopieren** kopierst und selbst sendest.
- Bei einem Entwurf für eine Webseite, zum Beispiel ein Formular oder einen Beitrag, steht stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und sendet sie ab, nachdem du getippt hast.
- Bei **Braucht dich**, wenn noch nichts darauf gesendet, geöffnet oder gelesen werden kann, steht **Antworten** an erster Stelle. Sag, was gebraucht wird, dann macht deine Machine weiter. Wenn du einen Schritt selbst erledigen musst, zum Beispiel eine Zahlung bei deiner Bank, steht **Als erledigt markieren** an erster Stelle.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat. **Beantworte** sie. **Hängt fest** bedeutet, dass sie ohne eine Frage angehalten hat. In der Aufgabe steht der Grund.
- Wurde mehr als eine Frage gestellt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal bereits mit deiner letzten Antwort ausgefüllt. Über **Antworten** werden alle Antworten zusammen gesendet.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine erstellt einen Antwortentwurf mit den gefundenen Informationen und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und erstellt nur den Teil, der auch ohne diese Angabe verschickt werden kann, zum Beispiel eine Antwort zur Bestätigung eines Termins. Sie erstellt keinen Entwurf, der nur sagt, dass noch etwas kommt.
- **Erneut versuchen** startet die Aufgabe noch einmal. Über **Änderungen anfragen** kannst du etwas anderes anfordern. Bei einer Aufgabe, die festhängt, steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Hängt die Aufgabe fest, weil der Durchlauf selbst fehlgeschlagen ist? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe automatisch noch einmal.
- Bei einem fehlgeschlagenen Durchlauf unternimmt deine Machine höchstens zwei automatische Wiederholungsversuche. Danach wartet sie auf etwas Neues, zum Beispiel eine neue Nachricht oder deine Nachricht im Chat, oder darauf, dass du **Erneut versuchen** auswählst.
- Wenn der KI-Dienst überlastet ist oder kurz nicht reagiert, steht das in der Aufgabe. Deine Machine macht mit einer eingerichteten Ausweichlösung weiter. Ohne eine solche Lösung versucht sie es bis zu sechs Stunden lang in größeren Abständen erneut, ohne die üblichen Wiederholungsversuche zu nutzen. Kann sie danach immer noch nicht weitermachen, wähle **Erneut versuchen**.
- Während der Vorbereitung steht in einer kurzen, einfachen Zeile, was deine Machine gerade tut, zum Beispiel „E-Mail wird gelesen“, „PDF wird gelesen“ oder „Entwurf wird geschrieben“. Die genauen Schritte stehen im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** startet innerhalb weniger Sekunden. Wenn sie warten muss, steht dort der Grund und ungefähr, wann es weitergeht, zum Beispiel „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten geeigneten Aufgaben unter **Für dich** bereit, sofern die Nutzung das zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst, warten die Entwürfe. Nichts wird ohne deine Zustimmung gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, zeigt **Ausführen** einen entsprechenden Hinweis an und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website fordert dich auf, dich anzumelden: Wähle **Anmelden** oder **Browser öffnen** und melde dich dort an. Danach macht deine Machine automatisch weiter. Falls nicht, wähle **Weiter**. Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldeseite zeigt, sagt sie dir Bescheid, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält die Aufgabe an. In der Aufgabe steht, was gebraucht wird. Wähle dann **Weiter** oder **Erneut versuchen**. Wenn eine Quelle nicht verbunden ist, zum Beispiel Slack, steht in der Aufgabe **Slack verbinden**. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
