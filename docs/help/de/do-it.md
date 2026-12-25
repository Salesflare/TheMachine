---
title: Ausführen und was gesendet wird
area: cards
summary: Ausführen bereitet die Arbeit vor. Nichts wird gesendet, bezahlt oder geändert, bevor du diesen Schritt bestätigst.
covers: do-it
code: dashboard.html, next_actions.py, assistant.py
order: 2
translated: c10dd0f465aa8374
---
## Was „Ausführen“ macht

**Ausführen** weist deine Machine an, die Aufgabe vorzubereiten: eine Antwort zu entwerfen, etwas nachzuschlagen oder ein Formular auszufüllen. Sie verwendet deine Konten und ihren eigenen Browser, so wie du es tun würdest.

Bei einer Kaufaufgabe kann **Ausführen** [mit Shop Produkte finden](shop.md). Du wählst einen Artikel aus und prüfst ihn dann beim Bezahlen.

Die Schaltfläche zeigt an, was geschrieben wird: **Antwort schreiben** für eine Antwort auf eine E-Mail oder Chatnachricht, **E-Mail schreiben** oder **Nachricht schreiben** für eine neue Nachricht und **Schreib es** für ein Dokument. Bei allem anderen, etwa einer Buchung, einer Zahlung oder einem Formular, steht dort **Ausführen**. In jedem Fall wird nur etwas vorbereitet: Du prüfst es, bevor etwas gesendet wird.

Die Arbeit im Browser geht schnell: Ein schnelles Modell sucht, klickt, liest Seiten und füllt Formulare aus. Deine Machine prüft, was dabei herauskommt. Dieses Modell gibt niemals ein Passwort oder einen Code ein und hält an, bevor es auf eine Schaltfläche klickt, die etwas sendet, bezahlt oder löscht.

Während die Arbeit im Browser läuft, zeigen die Aufgabe und ihr Chat die Seite live an, auch zwischen einzelnen Schritten, bis die Arbeit dort abgeschlossen ist. Klicke auf das Bild, um den Browser zu öffnen. In der Aufgabe wird er größer angezeigt, mit **Stoppen**: Ein Klick beendet diesen Durchlauf sofort.

Im Browser wechselt ihr euch ab: Während du klickst oder etwas eingibst, wartet deine Machine. Etwa 10 Sekunden nachdem du aufgehört hast oder sobald du die Ansicht schließt, macht sie weiter. Wenn sie dich auffordert, an die Stelle zu klicken, an der du etwas eingeben möchtest, mach das zuerst.

Vor einer Nachfassnachricht oder einer Übergabe prüft sie, ob es neuere Antworten gibt, auch von Teammitgliedern. Wenn sich die Sache bereits erledigt hat, steht das in der Aufgabe. Wenn sie ein Dokument oder eine Seite geändert hat, enthält die Aufgabe einen Link dorthin.

Wenn eine schwierige Aufgabe auf einer Website oder in einem Arbeitsablauf gelingt, speichert deine Machine die Schritte als Skill, ohne persönliche Angaben. Spätere Aufgaben auf dieser Website erhalten sie als Anleitung, niemals als Erlaubnis: Senden oder Bezahlen wartet weiterhin auf dich. Die Skills findest du unter **Erkenntnisse > Skills** mit dem Hinweis **Aus einer Aufgabe gelernt**.

Wenn die Schritte eines solchen Skills bei drei Aufgaben hintereinander nicht funktionieren, schaltet deine Machine ihn aus. Das bleibt so, bis eine spätere Aufgabe zeigt, was jetzt funktioniert, oder du ihn wieder einschaltest.

## Nichts wird ohne dein Ja gesendet

- Eine Antwort kommt als Entwurf zurück. **„Prüfen und senden“** öffnet ihn und du kannst ihn bearbeiten. Gesendet wird er erst, wenn du auf **„Jetzt senden“** klickst (oder Strg+Enter, auf dem Mac ⌘Enter drückst).
- Während Änderungen gespeichert und der Versand gestartet wird, steht auf der Schaltfläche **Wird gesendet…**. Wenn das Speichern fehlschlägt, wird die Schaltfläche wieder angezeigt und das Fenster erklärt warum.
- Bei zwei oder mehr E-Mails in einer Aufgabe kannst du sie alle über eine Schaltfläche im Chat der Aufgabe prüfen. Sie werden nacheinander angezeigt. Klicke auf **Weiter**, um zur nächsten zu kommen. Beim letzten Schritt werden alle gesendet. Jede E-Mail wird erst dann als gesendet angezeigt, wenn sie tatsächlich rausgegangen ist.
- Eine E-Mail wird so angezeigt, wie sie aussehen wird, einschließlich Fettdruck, Listen und Links. Eine Slack- oder Chatnachricht ist einfacher Text.
- Mit **Änderungen anfragen** im selben Fenster kannst du sagen, was geändert werden soll. Deine Machine erstellt den Entwurf dann neu.
- Eine Antwort bezieht sich auf die neueste E-Mail im jeweiligen Thread. Über die Quelle der Aufgabe öffnest du diese E-Mail.
- Bei einem Schritt, der etwas verbindlich macht, etwa Absenden, Bezahlen oder Buchen, wartet deine Machine auf deine Bestätigung oder darauf, dass du im Chat darum bittest. Wenn du einen Schritt bestätigst, bleiben die anderen weiterhin offen. Die Aufgabe wird erst geschlossen, wenn alle Schritte erledigt sind. Wenn in derselben Nachricht noch um etwas anderes gebeten wurde oder auf deine Antwort gewartet wird, bleibt die Aufgabe offen und die Antwort ist versandbereit.
- Die Aufgabe und ihr Chat zeigen vor dem Antippen, was ein solcher Schritt sendet. Bei einer Kalendereinladung werden Titel, Uhrzeit, Gäste und die Angabe angezeigt, ob ein Meeting-Link hinzugefügt wird.
- **Schon erledigt** über einem Schritt verlinkt zu einer anderen Aufgabe, die dasselbe bereits erledigt hat: dieselbe Rechnungsnummer bezahlt, dieselbe Reservierung gebucht oder dasselbe Ereignis, dieselbe Meldung, denselben Kommentar oder dasselbe Dokument hinzugefügt. **Versucht …, Ergebnis unbekannt** bedeutet, dass ein früherer Versuch nicht bestätigt wurde. Deine Machine prüft nach, bevor sie es noch einmal versucht. Ein übereinstimmender Betrag, Zahlungsempfänger oder Wortlaut allein reicht dafür nie aus. Bei wiederkehrenden Aufgaben wird dieser Hinweis ebenfalls nie angezeigt. Du kannst den Schritt trotzdem bestätigen.
- Verbundene Kalender werden bei der Suche nach einem passenden Zeitpunkt berücksichtigt: Deine Machine liest die Termine für die betreffenden Tage, bevor sie Zeiten vorschlägt. Wenn in einer Nachricht ein Tag genannt wird, etwa „Freitag um 11 Uhr“ oder „nächste Woche“, weiß sie bereits, was dann in deinem Kalender steht.
- Ein Entwurf wird im Chat einer Aufgabe niemals mit derselben Nachricht gesendet, in der er erstellt wurde.
- Bis du zustimmst, wartet die Aufgabe unter **Für dich** als **Vorbereitet**. In der Liste steht einmalig, dass nichts gesendet wird, bevor du zustimmst. **Vorbereitet** bedeutet, dass ein Entwurf oder Ergebnis zur Freigabe bereitsteht. Wenn die Arbeit ohne Entwurf oder Ergebnis endet, weil deine Hilfe nötig ist, etwa bei einer Entscheidung, einer fehlenden Information, einer Anmeldung oder einer Auswahl, steht stattdessen **Braucht dich** in der Aufgabe. Darunter steht, was gebraucht wird. Dasselbe gilt, wenn deine Machine nur geantwortet oder etwas erklärt hat („Beantwortet. Noch nichts erledigt.“). In diesem Fall steht **Ausführen** an erster Stelle. Das gilt auch für die Benachrichtigung und die morgendliche Zusammenfassung. Ein Entwurf wird erst dann als gesendet bezeichnet, wenn er tatsächlich rausgegangen ist.
- Ein Entwurf, der noch nicht verwendet werden kann, etwa ein Angebot ohne Preis, ist ebenfalls mit **Braucht dich** gekennzeichnet. Darunter steht die Frage, und über **Antworten** geht es weiter. Der Entwurf bleibt in der Aufgabe. **Senden** findest du unter **⋯** und **Entwurf kopieren** über den Schaltflächen. Ergänze die fehlenden Angaben selbst, dann wird der Status wieder **Vorbereitet**.
- Bei einer Zwischenantwort, die nur verspricht, die Arbeit zu erledigen („Ich melde mich mit dem Angebot“), steht **Braucht dich**: „Zwischenantwort bereit. Noch zu erledigen: Angebot senden.“ **Senden** steht weiterhin an erster Stelle, und die Aufgabe bleibt danach offen.
- Ein Entwurf, der so versendet werden kann, ist **Vorbereitet**. Wenn ein Punkt noch verbessert werden könnte, steht darunter zum Beispiel: „Der Entwurf ist bereit. Eine Frage: …“.
- Bei einem langen Entwurf werden die ersten drei Zeilen angezeigt. Über **Mehr anzeigen** oder durch Tippen auf den Text öffnest du den Rest. **Prüfen und senden** zeigt immer den vollständigen Entwurf.

Wenn zwei Ansätze passen, kannst du unter dem Entwurf mit **Anderer Ansatz** den zweiten lesen. **Diesen Entwurf verwenden** ersetzt den ersten Entwurf. Danach kannst du ihn wie gewohnt prüfen, bearbeiten oder senden. Die meisten Entwürfe haben nur einen Ansatz.

Bei **Änderungen anfragen** werden manchmal unter dem Eingabefeld einige mögliche Änderungen vorgeschlagen. Tippe auf eine, um sie sofort anzufordern. Das ist dasselbe, als würdest du sie eingeben und speichern. Wenn du etwas anderes möchtest, gib deine Anweisung selbst ein. Bei keinem der beiden Schritte wird die Nachricht gesendet.

Je nach Quelle kann deine Machine eine E-Mail, eine Slack-Direktnachricht oder eine Nachricht über WhatsApp, Telegram, LinkedIn oder X senden. Im Artikel zu jeder Verbindung steht, was sie senden kann.

## Eine E-Mail bearbeiten

- Verwende die Schaltflächen über dem Text oder `Ctrl B` für Fettdruck, `Ctrl I` für Kursivschrift und `Ctrl K` für einen Link (`⌘` auf einem Mac). Es gibt auch Schaltflächen für Aufzählungen und nummerierte Listen.
- Ein Link braucht eine Adresse, die mit https:// beginnt. Eingefügter Text wird ohne Farben oder Bilder als einfacher Text übernommen.
- Formatierungen, die eine E-Mail nicht unterstützt, werden zuerst entfernt. Die Nachricht zeigt dann, wie sie versendet wird. Klicke erneut auf **Jetzt senden**, um sie zu senden.
- Die E-Mail wird genau so versendet, wie sie angezeigt wird. Zusätzlich wird eine Version als einfacher Text mitgeschickt, falls die Mail-App keine Formatierung anzeigt.

## Wenn es nicht geht

- „Das lässt sich von hier aus nicht senden.“ bedeutet, dass du den Entwurf mit **Entwurf kopieren** kopierst und selbst sendest.
- Bei einem Entwurf für eine Webseite, etwa für ein Formular oder einen Beitrag, steht stattdessen **Ausführen**: Deine Machine füllt die Seite in ihrem Browser aus und sendet sie ab, nachdem du getippt hast.
- Bei **Braucht dich**, wenn noch nichts gesendet, geöffnet oder gelesen werden kann, steht **Antworten** an erster Stelle. Sag, was gebraucht wird, dann macht deine Machine weiter. Bei einem Schritt, den nur du selbst erledigen kannst, etwa einer Zahlung über deine Bank, steht **Als erledigt markieren**.
- **Braucht deine Hilfe** bedeutet, dass deine Machine eine Frage hat: **Antworten**. **Hängt fest** bedeutet, dass sie ohne Frage angehalten hat. In der Aufgabe steht warum.
- Wenn mehrere Dinge gefragt werden, hat jede Frage ihre eigenen Auswahlmöglichkeiten oder ein kurzes Eingabefeld, manchmal bereits mit deiner letzten Antwort ausgefüllt. Über **Antworten** werden alle Antworten zusammen gesendet.
- Wenn jemand dich um Informationen oder Dateien gebeten hat, erstellt deine Machine mit den gefundenen Informationen einen Antwortentwurf und fragt nur nach dem Rest.
- Wenn etwas fehlt, das nur du hast, fragt deine Machine danach und erstellt nur, was auch ohne die fehlende Information gesendet werden kann, etwa eine Antwort zur Bestätigung eines Datums. Sie erstellt keinen Entwurf, der nur sagt, dass etwas noch kommt.
- **Erneut versuchen** führt die Aufgabe noch einmal aus. **Änderungen anfragen** bittet um etwas anderes. Bei einer Aufgabe, die festhängt, steht **Erneut versuchen** an erster Stelle. Unter **Details** siehst du, was deine Machine versucht hat.
- **Das dauert länger als gewöhnlich. Es wird noch einmal versucht.** bedeutet, dass beim ersten Versuch die Zeit abgelaufen ist. Der zweite Versuch macht mit den Ergebnissen des ersten weiter. Wenn auch dieser Versuch nicht abgeschlossen wird, sagt die Aufgabe Bescheid und wartet auf dich.
- Wenn die Aufgabe festhängt, weil der Durchlauf selbst fehlgeschlagen ist, versucht deine Machine es nach einem Update einmal selbst erneut.
- Deine Machine versucht einen fehlgeschlagenen Durchlauf höchstens zweimal selbst erneut. Danach wartet sie auf etwas Neues, etwa eine neue Nachricht, eine Nachricht von dir im Chat oder einen Klick auf **Erneut versuchen**.
- Wenn der KI-Dienst überlastet ist oder kurzzeitig nicht reagiert, teilt die Aufgabe dir das mit und macht mit einer eingerichteten funktionierenden Ausweichlösung weiter. Ohne eine solche Lösung versucht deine Machine es innerhalb weniger Sekunden erneut und danach bis zu sechs Stunden lang in größeren Abständen, ohne die üblichen Wiederholungsversuche zu verwenden. Wenn sie dann immer noch nicht weitermachen kann, klicke auf **Erneut versuchen**.
- Während der Vorbereitung steht in der Aufgabe kurz, was deine Machine gerade macht, etwa „E-Mail wird gelesen“, „PDF wird gelesen“, „Wird nachgedacht“ oder „Entwurf wird geschrieben“. Der Roboter daneben macht dasselbe: Er liest, tippt oder denkt nach. Wenn dein Gerät weniger Bewegung anfordert, bleibt er stehen. Die ausführlichen Schritte findest du im Chat der Aufgabe.
- Eine Aufgabe mit dem Status **Wird vorbereitet…** beginnt innerhalb weniger Sekunden. Wenn sie warten muss, steht dort warum und ungefähr wie lange, etwa „Beginnt nach der aktuellen Aufgabe“.
- Deine Machine hält die am höchsten priorisierten geeigneten Aufgaben unter **Für dich** bereit, sofern die Nutzung es zulässt. Wenn du das Dashboard öffnest, erstellt sie weitere Entwürfe in der Reihenfolge der Liste. Entwürfe warten, während du **Ausführen** verwendest oder im Chat einer Aufgabe etwas anfragst. Nichts wird ohne dein Ja gesendet.
- **Ausführen** hat Vorrang vor Entwürfen, die im Hintergrund erstellt werden. Wenn das Nutzungslimit deines KI-Tarifs erreicht ist, teilt **Ausführen** dir das mit und startet, sobald das Limit zurückgesetzt wird oder eine andere KI übernehmen kann.
- Eine Website fordert dich zur Anmeldung auf: Klicke auf **Anmelden** oder auf **Browser öffnen** und melde dich dort an. Danach macht deine Machine selbst weiter. Falls nicht, klicke auf **Weiter**: Deine Machine prüft zuerst noch einmal ihren Browser. Wenn die Website dort immer noch die Anmeldeseite zeigt, sagt sie dir Bescheid, statt von vorne anzufangen.
- Ein an dein Handy gesendeter Code oder eine fehlende Berechtigung hält die Aufgabe an. Sie sagt, was gebraucht wird. Danach kannst du auf **Weiter** oder **Erneut versuchen** klicken. Wenn eine Quelle nicht verbunden ist, zum Beispiel Slack, erscheint in der Aufgabe **Slack verbinden**. Sobald Slack verbunden ist, macht deine Machine selbst weiter.
