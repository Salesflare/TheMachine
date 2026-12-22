---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bevor du diesen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 0bb6454852920166
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet dafür deine eigenen Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Kaufaufgabe kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst und bezahlst dann an der Kasse.

Der Button nennt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht dort **Ausführen**. In jedem Fall wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Ein Formular auszufüllen oder einen Einrichtungsassistenten durchzugehen geht schneller: Ein schnelles Modell klickt und gibt die Werte ein, und deine Machine prüft das Ergebnis. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es auf etwas klickt, das etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, wird die Seite live in der Aufgabe und im zugehörigen Chat angezeigt, auch zwischen den einzelnen Schritten, bis die Arbeit dort abgeschlossen ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, zusammen mit **Stoppen**: Einmal tippen beendet diesen Durchlauf sofort.

Vor einem Nachfassen oder einer Übergabe prüft sie, ob es neuere Antworten gibt, auch von einem Teammitglied. Wurde die Aufgabe bereits erledigt, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, ist es in der Aufgabe verlinkt.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf gelingt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website bekommen sie als Anleitung, aber niemals als Erlaubnis: Senden oder Bezahlen wartet weiterhin auf dich. Die Skills erscheinen unter **Lernen > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne deine Zustimmung gesendet

- Eine Antwort kommt als Entwurf zurück. **Prüfen und senden** öffnet sie, sodass du sie bearbeiten kannst. Sie wird erst gesendet, wenn du auf **Jetzt senden** drückst (oder Strg+Eingabetaste, ⌘Eingabetaste auf einem Mac).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf dem Button **Wird gesendet…**. Schlägt das Speichern fehl, erscheint wieder der Button und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über einen Button im Chat der Aufgabe prüfen. Jede E-Mail wird der Reihe nach angezeigt, mit **Weiter** dazwischen. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich verschickt wurde.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist reiner Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, bei dem etwas verbindlich abgeschlossen wird, etwa Absenden, Bezahlen oder Buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiterhin. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Information angezeigt, ob ein Besprechungslink hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt auf eine andere Aufgabe, die dasselbe bereits erledigt hat: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, denselben Vorgang, Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch dort nicht bestätigt wurde. Deine Machine prüft erst, bevor sie es erneut versucht. Ein übereinstimmender Betrag, Zahlungsempfänger oder Wortlaut allein reicht dafür nie aus. Bei wiederkehrenden Aufgaben wird dieser Hinweis ebenfalls nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest deine Termine für diese Tage, bevor sie Zeiten vorschlägt.
- Im Chat einer Aufgabe wird ein Entwurf niemals in derselben Nachricht gesendet, in der er erstellt wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** als **Vorbereitet**. In der Liste steht einmal der Hinweis, dass nichts gesendet wird, bevor du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereitsteht. Endet die Arbeit ohne Entwurf oder Ergebnis, weil deine Machine etwas von dir braucht, etwa eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht stattdessen **Braucht dich** in der Aufgabe, mit einer Zeile, die erklärt, was benötigt wird. Das gilt auch, wenn sie nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall wird zuerst **Ausführen** angezeigt. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Es wird erst dann angegeben, dass ein Entwurf gesendet wurde, wenn er tatsächlich gesendet wurde.
- Auch bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht **Braucht dich**. Die Frage steht in der Zeile, und **Antworten** führt weiter. Der Entwurf bleibt in der Aufgabe. **Senden** findest du unter **⋯** oder **Entwurf kopieren** über den Buttons. Ergänze die fehlenden Angaben selbst, damit der Status wieder **Vorbereitet** lautet.
- Bei einer Zwischenantwort, die nur verspricht, die Arbeit später zu erledigen („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der so gesendet werden kann, wie er ist, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das in der Zeile: „Der Entwurf ist bereit. Eine Frage: …“.
- Von einem langen Entwurf werden die ersten drei Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text lässt sich der Rest öffnen. Unter **Prüfen und senden** wird immer der ganze Entwurf angezeigt.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf über **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter dem Eingabefeld schlägt **Änderungen anfragen** manchmal ein paar Änderungen vor. Tippe auf einen Vorschlag, um ihn sofort anzufordern, genau wie beim Eingeben und Speichern einer eigenen Anweisung. Wenn du etwas anderes möchtest, gib deine eigene Anweisung ein. In keinem der beiden Fälle wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine WhatsApp-, Telegram-, LinkedIn- oder X-Nachricht senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Verwende die Buttons über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Buttons für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird unformatiert übernommen, ohne Farben oder Bilder.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie gesendet wird. Drücke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird, zusätzlich mit einer Nur-Text-Kopie für E-Mail-Apps, die keine Formatierung anzeigen.

## Wenn es nicht klappt

- „Das kann von hier aus nicht gesendet werden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei einem Entwurf für eine Webseite, etwa ein Formular oder einen Beitrag, steht stattdessen **Ausführen**. Deine Machine füllt die Seite in ihrem Browser aus und sendet sie, nachdem du darauf getippt hast.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, führt **Antworten** weiter: Sag, was benötigt wird, und deine Machine macht weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung über deine Bank, führt **Als erledigt markieren** weiter.
- **Braucht deine Hilfe** bedeutet, dass eine Frage offen ist. **Antworten**. **Hängt fest** bedeutet, dass die Aufgabe ohne Frage angehalten wurde. In der Aufgabe steht warum.
- Hast du mehr als eine Frage gestellt? Jede Frage hat eigene Antwortmöglichkeiten oder ein kurzes Eingabefeld, das manchmal mit der Antwort vom letzten Mal ausgefüllt ist. **Antworten** sendet alles zusammen.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine erstellt einen Antwortentwurf mit den gefundenen Informationen und fragt nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt dich danach und entwirft nur, was auch ohne diese Angabe gesendet werden kann, etwa eine Antwort, die einen Termin bestätigt. Sie entwirft keine Antwort, die nur sagt, dass die eigentliche Antwort noch kommt.
- **Erneut versuchen** startet die Aufgabe noch einmal. **Änderungen anfragen** bittet um etwas anderes. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- Ist die Aufgabe fehlgeschlagen, weil der Durchlauf selbst nicht funktioniert hat? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe automatisch noch einmal.
- Deine Machine versucht einen fehlgeschlagenen Durchlauf höchstens zweimal automatisch erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Nachricht im zugehörigen Chat, oder darauf, dass du auf **Erneut versuchen** drückst.
- Ist der KI-Dienst überlastet oder reagiert er kurzzeitig nicht, steht das in der Aufgabe. Deine Machine macht mit einem von dir eingerichteten funktionierenden Ersatzdienst weiter. Gibt es keinen, versucht sie es innerhalb weniger Sekunden und dann in größeren Abständen bis zu sechs Stunden lang erneut, ohne die üblichen Wiederholungsversuche zu nutzen. Kann sie danach immer noch nicht weitermachen, verwende **Erneut versuchen**.
- Während der Vorbereitung steht in einer einfachen Zeile, was deine Machine gerade macht, etwa „E-Mail lesen“, „PDF lesen“, „Nachdenken“ oder „Entwurf schreiben“. Die ausführlichen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** beginnt innerhalb weniger Sekunden. Muss sie warten, steht dort warum und ungefähr wie lange, etwa „Beginnt nach der aktuellen Aufgabe“.
- Wenn es die Nutzung zulässt, hält deine Machine die wichtigsten geeigneten Aufgaben unter **Für dich** bereit. Wenn du das Dashboard öffnest, erstellt sie in der Reihenfolge der Liste weitere Entwürfe. Entwürfe warten, während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst. Nichts wird ohne deine Zustimmung gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Ist das Nutzungslimit deines KI-Tarifs erreicht, wird das unter **Ausführen** angezeigt. Die Aufgabe startet, sobald das Limit zurückgesetzt wird.
- Möchte eine Website, dass du dich anmeldest? Drücke auf **Anmelden** oder auf **Browser öffnen** und melde dich dort an. Deine Machine macht dann automatisch weiter. Falls nicht, drücke auf **Weiter**: Zuerst prüft deine Machine den Browser erneut. Wenn die Website dort weiterhin die Anmeldeseite zeigt, teilt sie dir das mit, statt von vorn zu beginnen.
- Ein Code, der an dein Handy gesendet wurde, oder eine fehlende Berechtigung hält die Aufgabe an. In der Aufgabe steht, was benötigt wird. Wähle dann **Weiter** oder **Erneut versuchen**. Ist eine Quelle nicht verbunden, etwa Slack, führt **Slack verbinden** in der Aufgabe weiter. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
