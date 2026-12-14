---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bis du den Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 5972488806e67514
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie nutzt deine eigenen Konten und ihren eigenen Browser, so wie du selbst.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst ihn dann beim Bezahlen, bevor du bezahlst.

Die Schaltfläche beschreibt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. Dabei wird immer nur etwas vorbereitet. Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten zu durchlaufen geht schneller: Ein schnelles Modell klickt und tippt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas anklickt, das etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, werden die Seite live in der Aufgabe und im zugehörigen Chat angezeigt, auch zwischen den einzelnen Schritten, bis sie dort fertig ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Einmal drücken und der laufende Vorgang wird sofort beendet.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von einer Teamkollegin oder einem Teamkollegen. Wenn die Aufgabe bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, verlinkt die Aufgabe dorthin.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Ablauf funktioniert, speichert deine Machine die Schritte als Skill, ohne persönliche Daten. Spätere Aufgaben auf dieser Website bekommen sie als Anleitung, aber niemals als Erlaubnis: Senden oder Bezahlen musst du weiterhin selbst bestätigen. Sie werden unter **Einstellungen > Skills** als **Aus einer Aufgabe gelernt** angezeigt.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht mehr funktionieren, schaltet deine Machine ihn aus. Er bleibt aus, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne dein Ja gesendet

- Eine Antwort wird als Entwurf erstellt. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird er erst, wenn du **Jetzt senden** drückst.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Sie werden nacheinander angezeigt. Mit **Weiter** kommst du zur nächsten, und im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, mit Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** kannst du im selben Fenster sagen, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Bei einem Schritt, der etwas verbindlich macht, etwa einem Absenden, Bezahlen oder Buchen, wartet deine Machine auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, bleiben die anderen weiterhin ausstehend. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und der Hinweis angezeigt, ob ein Meeting-Link hinzugefügt wird.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest deine Termine für die betreffenden Tage, bevor sie dir Zeiten vorschlägt.
- Im Chat einer Aufgabe wird ein Entwurf niemals mit derselben Nachricht gesendet, in der er erstellt wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht einmal, dass nichts gesendet wird, bis du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Bestätigung bereit ist. Wenn die Arbeit endet, ohne dass ein Entwurf oder Ergebnis vorliegt, weil deine Machine etwas von dir braucht, etwa eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe, zusammen mit einer Zeile, die erklärt, was gebraucht wird. Das gilt auch, wenn sie nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). Dann steht **Ausführen** an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Erst wenn etwas tatsächlich gesendet wurde, steht dort, dass ein Entwurf gesendet wurde.
- Bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht ebenfalls **Braucht dich**: Die Frage wird als Zeile angezeigt, und **Antworten** führt weiter. Der Entwurf bleibt an der Aufgabe. **Senden** findest du unter **⋯** oder **Entwurf kopieren** über den Schaltflächen. Ergänze selbst, was fehlt, und der Status lautet wieder **Vorbereitet**.
- Bei einer Zwischenantwort, die nur die Arbeit verspricht („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach geöffnet.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das in einer Zeile: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Mit **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. Über **Prüfen und senden** wird immer der vollständige Entwurf angezeigt.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal einige Änderungsvorschläge unter dem Eingabefeld angezeigt. Tippe auf einen, um ihn sofort anzufordern. Das entspricht dem Eintippen und Speichern des Vorschlags. Für etwas anderes gib eine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## E-Mail bearbeiten

- Nutze die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Außerdem gibt es Schaltflächen für eine Aufzählung und eine nummerierte Liste.
- Ein Link muss mit https:// beginnen. Eingefügter Text wird als einfacher Text übernommen, ohne Farben oder Bilder.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. In der Nachricht siehst du, wie sie gesendet wird. Drücke noch einmal auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird. Dazu kommt eine Nur-Text-Kopie für E-Mail-Apps, die keine Formatierung anzeigen.

## Wenn es nicht geht

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei **Braucht dich** ohne etwas, das schon gesendet, geöffnet oder gelesen werden kann, führt **Antworten** weiter: Sag, was gebraucht wird, und deine Machine macht weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung über deine Bank, führt **Als erledigt markieren** weiter.
- **Braucht deine Hilfe** bedeutet, dass eine Frage offen ist: **Antworten**. **Hängt fest** bedeutet, dass deine Machine ohne offene Frage angehalten hat. In der Aufgabe steht der Grund.
- Hast du mehr als eine Frage gestellt? Jede Frage hat eine eigene Auswahl oder ein kurzes Eingabefeld, das manchmal schon mit deiner letzten Antwort ausgefüllt ist. Mit **Antworten** werden alle Antworten zusammen gesendet.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine entwirft die Antwort mit den gefundenen Informationen und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt dich danach und entwirft nur, was auch ohne die fehlende Information gesendet werden kann, etwa eine Antwort, die einen Termin bestätigt. Sie entwirft keine Antwort, die nur sagt, dass die Information noch kommt.
- **Erneut versuchen** führt die Aufgabe noch einmal aus. **Änderungen anfragen** bittet um etwas anderes. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Ist die Aufgabe fehlgeschlagen, weil der Vorgang selbst nicht funktioniert hat? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe noch einmal von selbst.
- Einen fehlgeschlagenen Vorgang versucht deine Machine höchstens zweimal von selbst erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Eingabe im Chat der Aufgabe, oder darauf, dass du **Erneut versuchen** wählst.
- Während der Vorbereitung steht in der Aufgabe in einer einfachen Zeile, was deine Machine gerade tut, etwa „E-Mail wird gelesen“, „PDF wird gelesen“ oder „Entwurf wird geschrieben“. Die detaillierten Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** beginnt innerhalb weniger Sekunden. Wenn deine Machine warten muss, sagt sie warum und ungefähr wie lange, etwa „Beginnt nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten geeigneten Aufgaben unter **Für dich** bereit, sofern es die Nutzung zulässt. Wenn du das Dashboard öffnest, erstellt sie der Listenreihenfolge nach weitere Entwürfe. Entwürfe warten, während du **Ausführen** verwendest oder im Chat einer Aufgabe um etwas bittest. Nichts wird ohne dein Ja gesendet.
- **Ausführen** hat Vorrang vor Entwürfen im Hintergrund. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website fordert dich auf, dich anzumelden: Drücke **Anmelden** oder **Browser öffnen** und melde dich dort an. Deine Machine macht danach von selbst weiter. Falls nicht, drücke **Weiter**: Deine Machine prüft zuerst erneut ihren Browser. Wenn die Website dort immer noch die Anmeldeseite zeigt, weist sie dich darauf hin, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was gebraucht wird. Wähle dann **Weiter** oder **Erneut versuchen**. Ist eine Quelle nicht verbunden, etwa Slack, führt **Slack verbinden** in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine von selbst weiter.
