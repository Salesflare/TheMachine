---
title: Ausführen und was gesendet wird
area: cards
summary: Mit Ausführen wird die Arbeit vorbereitet. Nichts wird gesendet, bezahlt oder geändert, bevor du den Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: d7c9aa112632e5e3
---
## Was „Ausführen“ macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine Konten und ihren eigenen Browser, so wie du es auch tun würdest.

Bei einer Kaufaufgabe kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst dann deine Bestellung und bezahlst an der Kasse.

Die Schaltfläche sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht dort **Ausführen**. Dabei wird immer nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Assistenten durchzugehen geht so schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas anklickt, das etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, zeigen die Aufgabe und ihr Chat die Seite live an, auch zwischen einzelnen Schritten, bis sie dort fertig ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird es größer angezeigt, mit **Stoppen**: Ein Klick beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von einem Teammitglied. Wenn die Sache bereits erledigt ist, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, verlinkt die Aufgabe darauf.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf klappt, merkt sich deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten sie als Anleitung, aber niemals als Erlaubnis: Senden oder Bezahlen muss weiterhin von dir bestätigt werden. Die Skills findest du unter **Einstellungen > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder bis du ihn wieder einschaltest.

## Nichts wird ohne dein Ja gesendet

- Eine Antwort kommt als Entwurf zurück. **Prüfen und senden** öffnet sie, damit du sie bearbeiten kannst. Sie wird erst gesendet, wenn du **Jetzt senden** drückst (oder Strg+Enter, ⌘Enter auf einem Mac).
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle mit einer Schaltfläche im Chat der Aufgabe prüfen. Jede E-Mail wird der Reihe nach angezeigt, mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist reiner Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine überarbeitet daraufhin den Entwurf.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Bei einem Schritt, der etwas verbindlich ausführt, etwa Absenden, Bezahlen oder Buchen, wartet deine Machine auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, bleiben die anderen offen. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Angabe angezeigt, ob ein Meeting-Link hinzugefügt wird.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest die Termine für die entsprechenden Tage, bevor sie Zeiten vorschlägt.
- In einem Chat zu einer Aufgabe wird ein Entwurf niemals mit derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du etwas bestätigst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht, dass nichts gesendet wird, bevor du es bestätigst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Bestätigung bereit ist. Endet die Arbeit ohne Entwurf oder Ergebnis, weil deine Machine dich braucht, etwa für eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was sie braucht. Das gilt auch, wenn sie nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“), und **Ausführen** steht an erster Stelle. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Ein Entwurf wird erst dann als gesendet angezeigt, wenn er tatsächlich rausgegangen ist.
- Auch bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht **Braucht dich**: Die Frage wird darunter angezeigt, und **Antworten** führt dorthin. Der Entwurf bleibt an der Aufgabe. **Senden** findest du unter **⋯**, **Entwurf kopieren** oberhalb der Schaltflächen. Ergänze die fehlende Angabe selbst, dann ist der Entwurf wieder **Vorbereitet**.
- Bei einer Zwischenantwort, die nur verspricht, die Arbeit zu erledigen („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: das Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach geöffnet.
- Ein Entwurf, der unverändert verwendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das darunter: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Mit **Mehr anzeigen** oder durch Tippen auf den Text wird der Rest geöffnet. **Prüfen und senden** zeigt immer den ganzen Entwurf.

Wenn zwei Ansätze passen, kannst du über **Anderer Ansatz** unter dem Entwurf den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal einige Bearbeitungsvorschläge unter dem Eingabefeld angezeigt. Tippe auf einen Vorschlag, um ihn sofort anzufordern, so wie beim Eingeben und Speichern. Wenn du etwas anderes möchtest, gib deine Anweisung selbst ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Schaltflächen für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird ohne Farben oder Bilder als Klartext übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie gesendet wird. Drücke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird. Dazu kommt eine Klartextkopie für Mail-Apps, die keine Formatierungen anzeigen.

## Wenn es nicht geht

- „Das kann nicht von hier aus gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Steht **Braucht dich** bei einer Aufgabe, die noch nichts senden, öffnen oder lesen kann, wird **Antworten** angezeigt: Sag, was gebraucht wird, dann macht deine Machine weiter. Bei einem Schritt, den nur du selbst ausführen kannst, etwa einer Zahlung bei deiner Bank, wird **Als erledigt markieren** angezeigt.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten** darauf. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht der Grund.
- Hast du mehr als eine Frage gestellt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal mit der Antwort vom letzten Mal. Mit **Antworten** werden alle Antworten zusammen gesendet.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine entwirft eine Antwort mit dem, was sie gefunden hat, und fragt nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur, was auch ohne diese Angabe gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie entwirft keine Antwort, die nur sagt, dass noch etwas kommt.
- **Erneut versuchen** führt die Aufgabe noch einmal aus. Mit **Änderungen anfragen** kannst du etwas anderes anfordern. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Ist die Aufgabe stecken geblieben, weil der Durchlauf selbst fehlgeschlagen ist? Nach einer Aktualisierung deiner Machine versucht sie die Aufgabe noch einmal von selbst.
- Deine Machine versucht einen fehlgeschlagenen Durchlauf höchstens zweimal von selbst erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder eine Nachricht von dir in ihrem Chat, oder auf **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einer einfachen Zeile, was deine Machine gerade macht, etwa „E-Mail wird gelesen“, „PDF wird gelesen“ oder „Entwurf wird geschrieben“. Die ausführlichen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** startet innerhalb weniger Sekunden. Wenn sie warten muss, steht dort warum und ungefähr wie lange, etwa „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten Aufgaben, die ausgeführt werden können, unter **Für dich** bereit, sofern die Nutzung es zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Entwürfe warten, während du **Ausführen** verwendest oder in einem Aufgaben-Chat etwas anforderst. Nichts wird ohne dein Ja gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Abos erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website fordert dich auf, dich anzumelden: Drücke **Anmelden** oder **Browser öffnen** und melde dich dort an. Danach macht deine Machine selbstständig weiter. Falls nicht, drücke **Weiter**: Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldung anzeigt, weist sie dich darauf hin, statt von vorn anzufangen.
- Ein Code, der an dein Handy gesendet wurde, oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was sie braucht. Wähle dann **Weiter** oder **Erneut versuchen**. Wenn eine Quelle nicht verbunden ist, etwa Slack, führt **Slack verbinden** in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine selbstständig weiter.
