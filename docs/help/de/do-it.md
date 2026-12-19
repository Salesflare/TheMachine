---
title: Ausführen und was gesendet wird
area: cards
summary: „Ausführen“ bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bis du den jeweiligen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: ac84e6ca90d33784
---
## Was „Ausführen“ macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort als Entwurf zu schreiben, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine eigenen Konten und ihren eigenen Browser, so wie du es auch tun würdest.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und überprüfst dann alles an der Kasse, bevor du bezahlst.

Der Button sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. Die Aktion bereitet nur etwas vor: Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten durchzugehen geht schneller: Ein schnelles Modell klickt und gibt die Werte ein, deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält vor einem Klick an, der etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, wird diese Seite in der Aufgabe und im Chat der Aufgabe live angezeigt, auch zwischen den einzelnen Schritten, bis sie dort fertig ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer geöffnet und zeigt **Stoppen**: Ein Klick darauf beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von Teammitgliedern. Wenn sich die Sache bereits erledigt hat, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dazu.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Workflow klappt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Bei späteren Aufgaben auf dieser Website dienen sie als Anleitung, aber niemals als Erlaubnis: Senden oder Bezahlen musst weiterhin du. Die Skills werden unter **Lernen > Skills** mit **Aus einer Aufgabe gelernt** angezeigt.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Das bleibt so, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne dein Okay gesendet

- Eine Antwort wird als Entwurf zurückgegeben. **Prüfen und senden** öffnet sie, damit du sie bearbeiten kannst. Gesendet wird sie erst, wenn du **Jetzt senden** drückst (oder Strg+Eingabe, ⌘Eingabe auf einem Mac).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf dem Button **Wird gesendet…**. Schlägt das Speichern fehl, wird der Button wieder angezeigt und das Fenster erklärt, warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle mit einem Button im Chat der Aufgabe prüfen. Jede E-Mail wird nacheinander mit **Weiter** angezeigt. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich versendet wurde.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist reiner Text.
- Mit **Änderungen anfragen** kannst du im selben Fenster angeben, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich macht, zum Beispiel eine Einsendung, Zahlung oder Buchung, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiterhin. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was bei einem solchen Schritt gesendet wird, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Angabe angezeigt, ob ein Besprechungslink hinzugefügt wird.
- Verbundene Kalender werden bei der Suche nach einem Termin berücksichtigt: Bevor sie dir Zeiten vorschlägt, liest deine Machine deine Termine für diese Tage.
- Im Chat einer Aufgabe wird ein Entwurf niemals mit derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht einmal, dass nichts gesendet wird, bevor du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereitsteht. Wenn die Arbeit ohne Entwurf oder Ergebnis endet, weil deine Machine dich braucht, etwa für eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was benötigt wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall wird zuerst **Ausführen** angezeigt. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Dass ein Entwurf gesendet wurde, steht erst dort, wenn er tatsächlich versendet wurde.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, zeigt ebenfalls **Braucht dich** an. Die Frage steht darunter, und **Antworten** führt zum nächsten Schritt. Der Entwurf bleibt dabei erhalten. **Senden** findest du unter **⋯** oder **Entwurf kopieren** oberhalb der Buttons. Ergänze selbst die fehlenden Angaben, und der Status lautet wieder **Vorbereitet**.
- Eine Zwischenantwort, die nur verspricht, die Arbeit später zu erledigen („Ich melde mich mit dem Angebot“), zeigt **Braucht dich** an: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht darunter zum Beispiel: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Mit **Mehr anzeigen** oder einem Tippen auf den Text wird der Rest geöffnet. **Prüfen und senden** zeigt immer den gesamten Entwurf.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal unter dem Eingabefeld ein paar Änderungsvorschläge angezeigt. Tippe auf einen Vorschlag, um ihn direkt anzufordern, genau wie beim Eintippen und Speichern. Für etwas anderes gib deine eigene Anweisung ein. Bei beiden Schritten wird die Nachricht nicht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Verwende die Buttons über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Buttons für eine Aufzählung und eine nummerierte Liste.
- Ein Link muss mit https:// beginnen. Eingefügter Text wird ohne Farben oder Bilder als reiner Text übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie gesendet wird. Drücke erneut **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird. Dazu wird eine Klartextversion für E-Mail-Apps mitgeschickt, die keine Formatierung anzeigen.

## Wenn es nicht geht

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Ein Entwurf für eine Webseite, etwa für ein Formular oder einen Beitrag, zeigt stattdessen **Ausführen** an. Deine Machine füllt die Seite in ihrem Browser aus und sendet sie ab, nachdem du darauf getippt hast.
- Bei **Braucht dich**, wenn noch nichts abgeschickt, geöffnet oder gelesen werden kann, steht zuerst **Antworten**. Sag, was gebraucht wird, und deine Machine macht weiter. Bei einem Schritt, den nur du selbst ausführen kannst, etwa einer Zahlung bei deiner Bank, steht zuerst **Als erledigt markieren**.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten** darauf. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht warum.
- Wurden mehrere Dinge gefragt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, das manchmal mit deiner letzten Antwort vorausgefüllt ist. Mit **Antworten** werden alle Antworten zusammen gesendet.
- Bittet dich jemand um Informationen oder Dateien? Deine Machine erstellt einen Antwortentwurf mit den gefundenen Informationen und fragt nur nach dem, was noch fehlt.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und erstellt nur den Teil, der ohne diese Information möglich ist, etwa eine Antwort, die einen Termin bestätigt. Sie erstellt keinen Entwurf, der nur verspricht, dass noch etwas kommt.
- **Erneut versuchen** startet den Vorgang noch einmal. Mit **Änderungen anfragen** kannst du etwas anderes anfordern. Bei einer Aufgabe, die festhängt, steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Wenn der Durchlauf selbst fehlgeschlagen ist, weil die Aufgabe festhängt, versucht deine Machine es nach einem Update noch einmal von allein.
- Einen fehlgeschlagenen Durchlauf wiederholt deine Machine höchstens zweimal von allein. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Nachricht im Chat der Aufgabe, oder darauf, dass du **Erneut versuchen** auswählst.
- Wenn der KI-Dienst überlastet ist oder kurz nicht antwortet, steht das in der Aufgabe. Deine Machine macht dann mit einer von dir eingerichteten funktionierenden Ausweichoption weiter. Gibt es keine, versucht sie es bis zu sechs Stunden lang in längeren Abständen erneut, ohne die üblichen Wiederholungsversuche zu nutzen. Kann sie danach immer noch nicht weitermachen, wähle **Erneut versuchen**.
- Während deine Machine die Aufgabe vorbereitet, steht in der Aufgabe in einer kurzen Zeile, was sie gerade tut, etwa „E-Mail wird gelesen“, „PDF wird gelesen“ oder „Entwurf wird geschrieben“. Die einzelnen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** startet innerhalb weniger Sekunden. Wenn deine Machine warten muss, steht dort warum und ungefähr wie lange, etwa „Startet nach der aktuellen Aufgabe“.
- Wenn die Nutzung es zulässt, hält deine Machine die wichtigsten passenden Aufgaben unter **Für dich** bereit. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe, der Reihenfolge in der Liste nach. Entwürfe warten, während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst. Ohne dein Okay wird nichts gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Plans erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wird.
- Eine Website verlangt eine Anmeldung: Drücke **Anmelden** oder wähle **Browser öffnen** und melde dich dort an. Danach macht deine Machine von allein weiter. Falls nicht, drücke **Weiter**. Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldung anzeigt, weist sie dich darauf hin, statt von vorn anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was benötigt wird. Wähle dann **Weiter** oder **Erneut versuchen**. Wenn eine Quelle wie Slack nicht verbunden ist, steht in der Aufgabe **Slack verbinden**. Sobald Slack verbunden ist, macht deine Machine von allein weiter.
