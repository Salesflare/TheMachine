---
title: Ausführen und was gesendet wird
area: cards
summary: „Ausführen“ bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bevor du den jeweiligen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 1ac3e7b90b2d774d
---
## Was „Ausführen“ macht

„**Ausführen**“ bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort als Entwurf zu schreiben, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet dafür deine Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Aufgabe zum Einkaufen kann „**Ausführen**“ [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst deine Bestellung und bezahlst beim Bezahlen.

Die Schaltfläche sagt, was geschrieben wird: „**Antwort schreiben**“ für eine Antwort auf eine E-Mail oder Chat-Nachricht, „**E-Mail schreiben**“ oder „**Nachricht schreiben**“ für eine neue Nachricht und „**Schreib es**“ für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht dort „**Ausführen**“. Es wird immer nur etwas vorbereitet. Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten durchzugehen geht schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas anklickt, das etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, zeigt die Aufgabe samt Chat die Seite live an, auch zwischen den einzelnen Schritten, bis die Arbeit dort erledigt ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird es größer angezeigt, zusammen mit „**Stoppen**“. Ein Klick darauf beendet den aktuellen Durchlauf sofort.

Vor einer Nachfassnachricht oder einer Übergabe prüft deine Machine, ob es neuere Antworten gibt, auch von Teammitgliedern. Wenn die Sache bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, ist in der Aufgabe ein Link dazu.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Ablauf gelingt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten den Skill als Anleitung, niemals als Erlaubnis: Senden oder Bezahlen wartet weiterhin auf deine Bestätigung. Die Skills findest du unter „**Einstellungen > Skills**“ mit dem Hinweis „**Aus einer Aufgabe gelernt**“.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht mehr funktionieren, schaltet deine Machine ihn aus. Er wird erst wieder aktiviert, wenn eine spätere Aufgabe zeigt, was jetzt funktioniert, oder wenn du ihn selbst wieder einschaltest.

## Ohne dein Okay wird nichts gesendet

- Eine Antwort kommt als Entwurf zurück. „**Prüfen und senden**“ öffnet sie, damit du sie bearbeiten kannst. Sie wird erst versendet, wenn du auf „**Jetzt senden**“ drückst.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Jede E-Mail wird nacheinander angezeigt. Mit „**Weiter**“ kommst du zur nächsten, und im letzten Schritt werden alle versendet. Eine E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich versendet wurde.
- Eine E-Mail wird so angezeigt, wie sie später aussieht, mit Fettdruck, Listen und Links. Eine Slack- oder Chat-Nachricht ist einfacher Text.
- Mit „**Änderungen anfragen**“ kannst du im selben Fenster sagen, was geändert werden soll. Deine Machine überarbeitet dann den Entwurf.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein verbindlicher Schritt, etwa etwas einzureichen, zu bezahlen oder zu buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, bleiben die anderen offen. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Angabe angezeigt, ob ein Meeting-Link hinzugefügt wird.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest die Termine für die jeweiligen Tage, bevor sie dir Zeiten vorschlägt.
- Im Chat einer Aufgabe wird ein Entwurf niemals mit derselben Nachricht versendet, in der er geschrieben wurde.
- Bis du etwas bestätigst, wartet die Aufgabe unter „**Für dich**“ mit dem Status „**Vorbereitet**“. In der Liste steht einmal, dass nichts gesendet wird, bevor du es bestätigst. „**Vorbereitet**“ bedeutet, dass ein Entwurf oder Ergebnis bereit zur Bestätigung ist. Wenn die Arbeit endet, ohne dass ein Entwurf oder Ergebnis vorliegt, weil deine Machine etwas von dir braucht, etwa eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht stattdessen „**Braucht dich**“ in der Aufgabe. Darunter steht, was benötigt wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). Dann steht „**Ausführen**“ an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Dass ein Entwurf versendet wurde, steht dort erst, wenn er tatsächlich versendet wurde.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, erhält ebenfalls den Status „**Braucht dich**“. Als Hinweis steht die Frage in der Aufgabe, und „**Antworten**“ führt dich weiter. Der Entwurf bleibt in der Aufgabe. „**Senden**“ findest du unter „⋯“ oder „**Entwurf kopieren**“ oberhalb der Schaltflächen. Ergänze selbst, was fehlt, und der Status wechselt wieder zu „**Vorbereitet**“.
- Bei einer Zwischenantwort, die nur die Arbeit verspricht („Ich melde mich mit dem Angebot“), steht „**Braucht dich**“: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ „**Senden**“ steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der unverändert versendet werden kann, bleibt „**Vorbereitet**“. Wenn ein Punkt noch verbessert werden könnte, steht das als Hinweis dabei: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Über „**Mehr anzeigen**“ oder durch Tippen auf den Text lässt sich der Rest öffnen. Bei „**Prüfen und senden**“ wird immer der gesamte Entwurf angezeigt.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Nutze die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link. Auf dem Mac verwendest du `⌘`. Es gibt auch Schaltflächen für Aufzählungen und nummerierte Listen.
- Für einen Link brauchst du eine Adresse, die mit https:// beginnt. Eingefügter Text wird als einfacher Text übernommen, ohne Farben oder Bilder.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie versendet wird. Drücke noch einmal auf „**Jetzt senden**“, um sie zu versenden.
- Die E-Mail wird genau so versendet, wie sie angezeigt wird. Dazu gibt es eine Nur-Text-Version für Mail-Apps, die keine Formatierungen anzeigen.

## Wenn es nicht geht

- „Das lässt sich von hier aus nicht senden.“ bedeutet, dass du den Entwurf über „**Entwurf kopieren**“ kopierst und selbst versendest.
- Bei „**Braucht dich**“, wenn sich noch nichts senden, öffnen oder lesen lässt, steht „**Antworten**“ an erster Stelle. Sag, was benötigt wird, dann macht deine Machine weiter. Wenn nur du selbst einen Schritt erledigen kannst, etwa eine Zahlung bei deiner Bank, führt „**Als erledigt markieren**“ weiter.
- „**Braucht deine Hilfe**“ bedeutet, dass deine Machine eine Frage hat: „**Antworten**“. „**Hängt fest**“ bedeutet, dass sie ohne eine Frage angehalten hat. In der Aufgabe steht warum.
- Hast du mehr als eine Frage gestellt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Feld, das manchmal bereits mit deiner letzten Antwort ausgefüllt ist. Über „**Antworten**“ werden alle Antworten auf einmal gesendet.
- Hat dich jemand um Angaben oder Dateien gebeten? Deine Machine entwirft eine Antwort mit dem, was sie gefunden hat, und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur, was auch ohne diese Angabe gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie entwirft keine Antwort, die nur verspricht, dass noch etwas kommt.
- „**Erneut versuchen**“ startet die Aufgabe noch einmal. Mit „**Änderungen anfragen**“ bittest du um etwas anderes. Bei einer festgefahrenen Aufgabe steht „**Erneut versuchen**“ an erster Stelle. Über „**Details**“ siehst du, was deine Machine versucht hat.
- Ist die Aufgabe fehlgeschlagen, weil der Durchlauf selbst nicht funktioniert hat? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe einmal selbst erneut.
- Einen fehlgeschlagenen Durchlauf versucht deine Machine höchstens zweimal selbst erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht, eine Nachricht von dir im Chat oder einen Klick auf „**Erneut versuchen**“.
- Während deine Machine eine Aufgabe vorbereitet, steht in der Aufgabe in einfachen Worten, was sie gerade tut, etwa „Liest die E-Mail“, „Liest das PDF“ oder „Schreibt den Entwurf“. Die genauen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status „**Wird vorbereitet…**“ beginnt innerhalb weniger Sekunden. Wenn deine Machine warten muss, sagt sie warum und ungefähr wie lange, etwa „Startet nach der aktuellen Aufgabe“.
- Eine Aufgabe, die deine Machine vorbereitet, bevor du darum bittest, kann warten, damit die Nutzung geschont wird. „**Ausführen**“ wird trotzdem angezeigt. Drücke darauf, um die Aufgabe sofort und vor den anderen zu starten. Ohne dein Okay wird nichts gesendet. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, zeigt „**Ausführen**“ das an. Die Aufgabe beginnt, sobald das Limit zurückgesetzt wird.
- Wenn eine Website eine Anmeldung verlangt, drücke auf „**Anmelden**“ oder öffne über „**Browser öffnen**“ den Browser und melde dich dort an. Deine Machine macht dann selbstständig weiter. Falls nicht, drücke auf „**Weiter**“. Deine Machine prüft zuerst noch einmal ihren Browser. Wenn dort weiterhin die Anmeldeseite angezeigt wird, sagt sie dir Bescheid, statt von vorn anzufangen.
- Ein Code, der an dein Handy gesendet wird, oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was benötigt wird. Danach kannst du auf „**Weiter**“ oder „**Erneut versuchen**“ drücken. Wenn eine Quelle nicht verbunden ist, etwa Slack, führt „**Slack verbinden**“ in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine selbstständig weiter.
