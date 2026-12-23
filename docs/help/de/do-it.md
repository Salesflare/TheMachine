---
title: Ausführen und was gesendet wird
area: cards
summary: „Ausführen“ bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bis du diesen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 275142b534e7a13c
---
## Was „Ausführen“ macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine eigenen Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst anschließend alles an der Kasse, bevor du bezahlst.

Der Button sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht **Ausführen**. Dabei wird immer nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Die Arbeit im Browser geht schnell: Ein schnelles Modell sucht, klickt, liest Seiten und füllt Formulare aus. Deine Machine prüft, was dabei herauskommt. Das Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas sendet, bezahlt oder löscht.

Während deine Machine im Browser arbeitet, zeigen die Aufgabe und ihr Chat die Seite live, auch zwischen einzelnen Schritten, bis die Arbeit dort erledigt ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Ein Klick beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft sie, ob es neuere Antworten gibt, auch von Teammitgliedern. Wenn sich die Sache bereits erledigt hat, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dazu.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf gelingt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Bei späteren Aufgaben auf dieser Website dienen die Schritte als Anleitung, aber niemals als Erlaubnis: Senden oder Bezahlen wartet weiterhin auf dich. Die Skills findest du unter **Erkenntnisse > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, deaktiviert deine Machine ihn. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder aktivierst.

## Nichts wird ohne dein Ja gesendet

- Eine Antwort kommt als Entwurf zurück. **Prüfen und senden** öffnet sie, damit du sie bearbeiten kannst. Sie wird erst gesendet, wenn du auf **Jetzt senden** drückst (oder Strg+Eingabetaste, auf dem Mac ⌘Eingabetaste).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf dem Button **Wird gesendet…**. Schlägt das Speichern fehl, wird der Button wieder angezeigt und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über einen Button im Chat der Aufgabe prüfen. Sie werden nacheinander angezeigt, jeweils mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich verschickt wurde.
- Eine E-Mail wird so angezeigt, wie sie später aussieht, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** kannst du im selben Fenster sagen, was geändert werden soll. Deine Machine überarbeitet dann den Entwurf.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, der etwas verbindlich macht, etwa Absenden, Bezahlen oder Buchen, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, warten die anderen weiter: Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen dir, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung siehst du Titel, Uhrzeit, Gäste und ob ein Besprechungslink hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt zu einer anderen Aufgabe, bei der dasselbe bereits erledigt wurde: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, dieselbe Anfrage, derselbe Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch dort nicht bestätigt wurde. Deine Machine prüft deshalb erst nach, bevor sie es erneut versucht. Ein übereinstimmender Betrag, Zahlungsempfänger oder Wortlaut allein reicht dafür nicht aus. Bei wiederkehrenden Aufgaben wird dieser Hinweis nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Bevor deine Machine Zeiten vorschlägt, liest sie deine Besprechungen für die betreffenden Tage. Wenn in einer Nachricht ein Tag genannt wird, etwa „Freitag um 11“ oder „nächste Woche“, berücksichtigt sie von Anfang an deine Kalendereinträge für diesen Zeitraum.
- Im Chat einer Aufgabe wird ein Entwurf niemals mit derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** als **Vorbereitet**. In der Liste steht außerdem einmal, dass nichts gesendet wird, bis du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereit ist. Wenn die Arbeit ohne Ergebnis endet, weil sie dich braucht, etwa für eine Entscheidung, eine fehlende Angabe, eine Anmeldung oder eine Auswahl, steht dort stattdessen **Braucht dich**, mit einer Zeile dazu, was gebraucht wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall steht zuerst **Ausführen**. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Erst wenn ein Entwurf tatsächlich gesendet wurde, steht dort, dass er gesendet wurde.
- Bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht ebenfalls **Braucht dich**: Die Frage wird in der Zeile angezeigt und über **Antworten** kannst du sie beantworten. Der Entwurf bleibt erhalten. **Senden** findest du unter **⋯** oder **Entwurf kopieren** über den Buttons. Ergänze selbst, was fehlt, und der Status wechselt wieder zu **Vorbereitet**.
- Bei einer Zwischenantwort, die nur verspricht, dass die Arbeit noch erledigt wird („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle und die Aufgabe bleibt danach geöffnet.
- Ein Entwurf, der unverändert gesendet werden kann, bleibt **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht das in der Zeile: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. **Prüfen und senden** zeigt immer den ganzen Text.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf über **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal einige Vorschläge für Änderungen angezeigt. Tippe auf einen Vorschlag, um ihn direkt anzufragen, so als hättest du ihn selbst eingegeben und gespeichert. Wenn du etwas anderes anfragen möchtest, gib deine eigene Anweisung ein. Keiner der beiden Schritte sendet die Nachricht.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## E-Mail bearbeiten

- Verwende die Buttons über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf dem Mac). Es gibt auch Buttons für Aufzählungs- und Nummerierungslisten.
- Ein Link muss mit https:// beginnen. Eingefügter Text wird ohne Farben und Bilder übernommen.
- Nicht unterstützte Formatierungen werden aus der E-Mail entfernt. Anschließend zeigt die Nachricht, wie sie gesendet wird. Drücke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so gesendet, wie sie angezeigt wird. Zusätzlich wird eine reine Textversion für E-Mail-Apps mitgesendet, die keine Formatierung anzeigen.

## Wenn es nicht geht

- „Das kann nicht von hier aus gesendet werden.“ bedeutet, dass du den Entwurf über **Entwurf kopieren** kopierst und selbst sendest.
- Für einen Entwurf für eine Webseite, etwa ein Formular oder einen Beitrag, gibt es stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und sendet sie ab, nachdem du darauf getippt hast.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, erscheint zuerst **Antworten**: Sag, was gebraucht wird, und deine Machine macht weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung über deine Bank, erscheint zuerst **Als erledigt markieren**.
- **Braucht deine Hilfe** bedeutet, dass eine Frage offen ist: Beantworte sie über **Antworten**. **Hängt fest** bedeutet, dass die Aufgabe ohne offene Frage angehalten wurde. In der Aufgabe steht warum.
- Hast du mehrere Fragen gestellt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Eingabefeld, das manchmal schon mit deiner letzten Antwort ausgefüllt ist. Über **Antworten** sendest du alle Antworten zusammen.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine erstellt einen Antwortentwurf mit den gefundenen Angaben und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und erstellt nur den Teil, der auch ohne diese Angabe gesendet werden kann, etwa eine Antwort zur Bestätigung eines Termins. Sie erstellt keine Antwort, die nur sagt, dass etwas noch kommt.
- **Erneut versuchen** startet die Aufgabe noch einmal. **Änderungen anfragen** bittet um etwas anderes. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** an erster Stelle. Über **Details** siehst du, was deine Machine versucht hat.
- **Das dauert länger als gewöhnlich. Es wird noch einmal versucht.** bedeutet, dass dem ersten Versuch die Zeit ausgegangen ist. Der zweite Versuch macht dort weiter, wo der erste aufgehört hat. Wenn auch dieser Versuch nicht zum Ende kommt, steht das in der Aufgabe und sie wartet auf dich.
- Hängt die Aufgabe fest, weil der Durchlauf selbst fehlgeschlagen ist? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe selbst noch einmal.
- Deine Machine unternimmt höchstens zwei automatische Wiederholungsversuche für einen fehlgeschlagenen Durchlauf. Danach wartet sie auf etwas Neues, zum Beispiel eine neue Nachricht oder deine Nachricht im Chat der Aufgabe, oder darauf, dass du auf **Erneut versuchen** drückst.
- Wenn der KI-Dienst überlastet ist oder vorübergehend nicht reagiert, steht das in der Aufgabe. Deine Machine macht mit einer funktionierenden Ausweichoption weiter, die du eingerichtet hast. Ist keine eingerichtet, versucht sie es innerhalb weniger Sekunden erneut und danach in größeren Abständen, bis zu sechs Stunden lang, ohne die üblichen Wiederholungsversuche zu verwenden. Kann sie dann immer noch nicht weitermachen, drücke auf **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einer einfachen Zeile, was deine Machine gerade macht, zum Beispiel „E-Mail wird gelesen“, „PDF wird gelesen“, „Nachdenken“ oder „Entwurf wird geschrieben“. Die einzelnen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** startet innerhalb weniger Sekunden. Wenn sie warten muss, steht dort warum und ungefähr wie lange, zum Beispiel „Startet nach der aktuellen Aufgabe“.
- Deine Machine hält die wichtigsten passenden Aufgaben unter **Für dich** bereit, sobald es die Nutzung zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Entwürfe warten, während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst. Ohne dein Ja wird nichts gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wurde.
- Eine Website fordert dich auf, dich anzumelden: Drücke auf **Anmelden** oder auf **Browser öffnen** und melde dich dort an. Danach macht deine Machine selbstständig weiter. Falls sie nicht weitermacht, drücke auf **Weiter**: Sie prüft zuerst ihren Browser erneut. Wenn dort weiterhin die Anmeldeseite zu sehen ist, sagt sie dir das, statt von vorn anzufangen.
- Ein Code, der an dein Handy gesendet wird, oder eine fehlende Berechtigung hält die Aufgabe an. In der Aufgabe steht, was gebraucht wird. Drücke dann auf **Weiter** oder **Erneut versuchen**. Ist eine Quelle nicht verbunden, etwa Slack, wird in der Aufgabe **Slack verbinden** angezeigt. Sobald Slack verbunden ist, macht deine Machine selbstständig weiter.
