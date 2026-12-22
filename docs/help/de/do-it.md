---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Erst wenn du den jeweiligen Schritt bestätigst, wird etwas gesendet, bezahlt oder geändert.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: 4e2589ce37b25f4a
---
## Was Ausführen macht

**Ausführen** bittet deine Machine, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Aufgabe zum Einkaufen kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst ihn dann beim Bezahlen, bevor du bezahlst.

Der Button sagt, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Für alles andere, etwa eine Buchung, eine Zahlung oder ein Formular, steht **Ausführen**. In jedem Fall wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Die Arbeit im Browser geht schnell: Ein schnelles Modell sucht, klickt, liest Seiten und füllt Formulare aus. Deine Machine prüft, was dabei herauskommt. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es etwas sendet, bezahlt oder löscht.

Während deine Machine in ihrem Browser arbeitet, zeigen die Aufgabe und ihr Chat die gerade geöffnete Seite, auch zwischen einzelnen Schritten, bis die Arbeit dort erledigt ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Ein Klick beendet diesen Durchlauf sofort.

Vor einer Nachfassnachricht oder Übergabe prüft deine Machine, ob es neuere Antworten gibt, auch von einem Teammitglied. Wenn die Aufgabe bereits erledigt ist, steht das in der Aufgabe. Wenn deine Machine ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dorthin.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf klappt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website bekommen sie als Anleitung, aber niemals als Erlaubnis: Zum Senden oder Bezahlen brauchst du weiterhin deine Zustimmung. Die Skills findest du unter **Learning > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Er bleibt ausgeschaltet, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne deine Zustimmung gesendet

- Eine Antwort kommt als Entwurf zurück. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird er erst, wenn du **Jetzt senden** klickst (oder Strg+Enter, ⌘Enter auf einem Mac).
- Während Änderungen gespeichert und der Versand gestartet werden, steht auf dem Button **Wird gesendet…**. Wenn das Speichern fehlschlägt, erscheint der Button wieder und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über einen Button im Chat der Aufgabe prüfen. Jede E-Mail wird der Reihe nach angezeigt, mit **Weiter**. Im letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine erstellt dann den Entwurf neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im Thread. Über die Quelle der Aufgabe wird diese E-Mail geöffnet.
- Ein Schritt, bei dem etwas verbindlich ausgeführt wird, etwa eine Übermittlung, Zahlung oder Buchung, wartet auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, bleiben die anderen offen. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind.
- Die Aufgabe und ihr Chat zeigen dir, was ein solcher Schritt sendet, bevor du darauf tippst. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Angabe angezeigt, ob ein Besprechungslink hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt zu einer anderen Aufgabe, die bereits dasselbe erledigt hat: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, dieselbe Aufgabe, denselben Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch nicht bestätigt wurde. Deine Machine prüft erst, bevor sie es erneut versucht. Ein übereinstimmender Betrag, Zahlungsempfänger oder Wortlaut allein reicht dafür nicht aus. Bei wiederkehrenden Aufgaben wird der Hinweis nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Verbundene Kalender werden bei der Suche nach einem Termin berücksichtigt: Deine Machine liest deine Besprechungen an den betreffenden Tagen, bevor sie Zeiten vorschlägt.
- Im Chat einer Aufgabe wird ein Entwurf nie in derselben Nachricht gesendet, in der er geschrieben wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** mit dem Status **Vorbereitet**. In der Liste steht dann, dass erst etwas gesendet wird, wenn du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereit ist. Wenn die Arbeit ohne Entwurf oder Ergebnis endet, weil deine Machine etwas von dir braucht, etwa eine Entscheidung, eine fehlende Information, eine Anmeldung oder eine Auswahl, steht dort stattdessen **Braucht dich**, mit einem Hinweis darauf, was benötigt wird. Das gilt auch, wenn deine Machine nur geantwortet oder etwas erklärt hat (»Beantwortet. Noch nichts erledigt.«). In diesem Fall wird zuerst **Ausführen** angezeigt. Dasselbe gilt für die Benachrichtigung und die morgendliche Zusammenfassung. Es wird erst dann angezeigt, dass ein Entwurf gesendet wurde, wenn er tatsächlich rausgegangen ist.
- Auch bei einem Entwurf, der noch nicht verwendet werden kann, etwa einem Angebot ohne Preis, steht **Braucht dich**. Die Frage wird als Hinweis angezeigt und über **Antworten** kannst du direkt loslegen. Der Entwurf bleibt in der Aufgabe. **Senden** findest du unter **⋯**, **Entwurf kopieren** über den Buttons. Ergänze selbst, was fehlt, und der Status wechselt wieder zu **Vorbereitet**.
- Bei einer Zwischenantwort, die nur verspricht, dass die Arbeit noch erledigt wird (»Ich melde mich mit dem Angebot«), steht **Braucht dich**: »Zwischenantwort bereit. Noch zu erledigen: Angebot senden.« **Senden** wird weiterhin zuerst angezeigt, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der unverändert verschickt werden kann, bleibt **Vorbereitet**. Wenn eine Stelle noch verbessert werden könnte, steht das im Hinweis: »Der Entwurf ist bereit. Eine Frage: …«.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. Unter **Prüfen und senden** wird immer der gesamte Entwurf angezeigt.

Wenn zwei Vorgehensweisen passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Unter **Änderungen anfragen** werden manchmal ein paar Bearbeitungsvorschläge angezeigt. Tippe auf einen, um ihn direkt anzufordern. Das funktioniert genauso, wie ihn einzutippen und zu speichern. Wenn du etwas anderes möchtest, gib deine eigene Anweisung ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was damit gesendet werden kann.

## Eine E-Mail bearbeiten

- Verwende die Buttons über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Buttons für eine Aufzählung und eine nummerierte Liste.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird ohne Farben oder Bilder übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dir dann, wie sie versendet wird. Klicke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so verschickt, wie sie angezeigt wird, zusätzlich mit einer Nur-Text-Version für Mail-Apps, die keine Formatierung darstellen.

## Wenn es nicht klappt

- »Das kann nicht von hier aus gesendet werden.« bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei einem Entwurf für eine Webseite, etwa ein Formular oder einen Beitrag, steht stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und übermittelt sie, nachdem du darauf getippt hast.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, steht zuerst **Antworten**. Sag, was gebraucht wird, und deine Machine macht weiter. Bei einem Schritt, den nur du selbst ausführen kannst, etwa einer Zahlung über deine Bank, steht zuerst **Als erledigt markieren**.
- **Braucht deine Hilfe** bedeutet, dass eine Frage offen ist: **Antworten**. **Hängt fest** bedeutet, dass deine Machine ohne offene Frage angehalten hat. In der Aufgabe steht warum.
- Wurden mehrere Dinge gefragt? Jede Frage hat eigene Auswahlmöglichkeiten oder ein kurzes Feld, manchmal schon mit deiner letzten Antwort ausgefüllt. Über **Antworten** werden alle Antworten zusammen gesendet.
- Hat dich jemand um Informationen oder Dateien gebeten? Deine Machine entwirft eine Antwort mit dem, was sie gefunden hat, und fragt dich nur nach dem Rest.
- Fehlt etwas, das nur du hast? Deine Machine fragt danach und entwirft nur, was auch ohne diese Information gesendet werden kann, etwa eine Antwort, die einen Termin bestätigt. Sie entwirft keine Antwort, die nur sagt, dass etwas noch kommt.
- **Erneut versuchen** startet den Vorgang noch einmal. **Änderungen anfragen** bittet um etwas anderes. Bei einer festgefahrenen Aufgabe steht **Erneut versuchen** zuerst. Über **Details** siehst du, was deine Machine versucht hat.
- **Das dauert länger als gewöhnlich. Neuer Versuch läuft.** bedeutet, dass beim ersten Versuch die Zeit abgelaufen ist. Der zweite Versuch macht dort weiter, wo der erste aufgehört hat. Wenn auch dieser Versuch nicht fertig wird, steht das in der Aufgabe und sie wartet auf dich.
- Hängt die Aufgabe fest, weil der Durchlauf selbst fehlgeschlagen ist? Nachdem deine Machine aktualisiert wurde, versucht sie die Aufgabe automatisch noch einmal.
- Einen fehlgeschlagenen Durchlauf wiederholt deine Machine höchstens zweimal automatisch. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht oder deine Nachricht im Chat der Aufgabe, oder darauf, dass du **Erneut versuchen** auswählst.
- Wenn der KI-Dienst überlastet ist oder kurz nicht reagiert, steht das in der Aufgabe. Deine Machine macht dann mit einer von dir eingerichteten funktionierenden Ausweichlösung weiter. Gibt es keine, versucht sie es nach wenigen Sekunden erneut und danach in längeren Abständen, bis zu sechs Stunden lang, ohne die üblichen Wiederholungsversuche zu verwenden. Wenn sie dann immer noch nicht weitermachen kann, wähle **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe in einer kurzen Zeile, was deine Machine gerade macht, etwa »E-Mail wird gelesen«, »PDF wird gelesen«, »Wird überlegt« oder »Entwurf wird geschrieben«. Die detaillierten Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** startet innerhalb weniger Sekunden. Wenn sie warten muss, steht dort warum und ungefähr wie lange, etwa »Startet nach der aktuellen Aufgabe«.
- Deine Machine hält die wichtigsten geeigneten Aufgaben in **Für dich** bereit, soweit es die Nutzung zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Während du **Ausführen** verwendest oder im Chat einer Aufgabe um etwas bittest, warten die Entwürfe. Ohne deine Zustimmung wird nichts gesendet.
- **Ausführen** startet vor Entwürfen, die im Hintergrund erstellt werden. Wenn du das Nutzungslimit deines KI-Tarifs erreicht hast, weist **Ausführen** darauf hin und startet, sobald das Limit zurückgesetzt wird.
- Eine Website verlangt, dass du dich anmeldest: Wähle **Anmelden** oder **Browser öffnen** und melde dich dort an. Danach macht deine Machine automatisch weiter. Falls nicht, wähle **Weiter**: Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort weiterhin die Anmeldung verlangt, teilt sie dir das mit, statt von vorn anzufangen.
- Ein Code, der an dein Handy gesendet wird, oder eine fehlende Berechtigung hält deine Machine auf. In der Aufgabe steht, was sie braucht. Wähle dann **Weiter** oder **Erneut versuchen**. Wenn eine Quelle nicht verbunden ist, etwa Slack, wird in der Aufgabe **Slack verbinden** angezeigt. Sobald Slack verbunden ist, macht deine Machine automatisch weiter.
