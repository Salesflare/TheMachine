---
title: Benachrichtigungen
area: settings
summary: Was dich wann und wo erreicht: Nur was nicht warten kann, löst eine Benachrichtigung aus. Alles andere findest du in einer morgendlichen Zusammenfassung.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 981a8611f5e02b17
---
Weniger Benachrichtigungen oder andere? Wähle in **Einstellungen** unter **Benachrichtigungen** aus, wo dich die einzelnen Arten erreichen:

- **Neue Aufgaben**: nur was nicht warten kann, etwa etwas, das heute fällig oder dringend ist.
- **Ergebnisse und Fragen**: eine Antwort, die zum Senden bereit ist, eine Anmeldung, die eine Aufgabe erfordert, oder eine Frage zu einer Fleet.
- **Erinnerungen**: zurückgestellte Aufgaben und Antworten, auf die du wartest und die wieder anstehen.
- **Morgendliche Zusammenfassung**: eine kurze Zusammenfassung deines Tages. Siehe unten.
- **Abendliche Zusammenfassung**: was du heute erledigt hast und was morgen noch offen ist. Siehe unten.

Für jede Art kannst du Benachrichtigungen über **Telefon** (die Handy-App oder Benachrichtigungen im Browser deines Handys), **Desktop** (die Desktop-App oder Benachrichtigungen im Browser deines Computers), **Telegram**, sobald du es eingerichtet hast, und **E-Mail** auf einer gehosteten Machine oder einer im The Machine Network aktivieren. Alle sind eingeschaltet, außer den Zusammenfassungen in Telegram. Für **Telefon** und **Desktop** gilt zunächst die Einstellung deines bisherigen **Push**-Schalters.

In einer Spalte ohne eingerichtetes Gerät steht **Noch keine**. Die Schalter dort bleiben inaktiv, bis für ein Gerät Benachrichtigungen eingeschaltet sind. Unter der Tabelle wird für jedes Gerät angezeigt, ob es ein Handy oder ein Desktop ist.

Deine **Arbeitszeiten** findest du im selben Tab: Arbeitstage, wann Benachrichtigungen gesendet werden dürfen, wann Zurückgestelltes wieder ansteht, die Zeiten der Zusammenfassungen und deine Zeitzone. Siehe [Arbeitszeiten](work-hours.md).

## Nur was nicht warten kann

Eine Push-Benachrichtigung, ein Ton in Telegram oder eine E-Mail wird nur gesendet bei:

- einer Aufgabe, die heute fällig oder als dringend markiert ist;
- einer Antwort, auf die jemand wartet und die als Entwurf fertig zum Senden ist;
- einer Aufgabe, für die du dich anmelden musst;
- einer zurückgestellten Aufgabe, die zum von dir gewählten Zeitpunkt wieder ansteht.

Alles andere erscheint unauffällig auf dem Dashboard und ohne Ton in Telegram. Es wartet auf die morgendliche Zusammenfassung. An einem freien Tag erhältst du nur bei dringenden oder heute fälligen Aufgaben eine Benachrichtigung. Pro Tag werden höchstens 8 Push-Benachrichtigungen gesendet. Wenn du das Dashboard 3 Tage lang nicht öffnest, erhältst du nur die morgendliche Zusammenfassung, bis du wieder da bist.

## Wann Benachrichtigungen gesendet werden

Es wird geprüft, ob du das Dashboard tatsächlich nutzt, nicht nur, ob es geöffnet ist:

- Wenn du es nutzt (es ist im Vordergrund und du hast in den letzten 10 Minuten geklickt, getippt oder gescrollt), gibt es keine Töne. Telegram-Nachrichten kommen ohne Ton an. Nur das Öffnen oder Neuladen zählt nicht.
- Wenn du nicht da bist (das Dashboard ist im Hintergrund, geschlossen oder seit 10 Minuten inaktiv), wird eine Minute nach deinem Weggehen eine Push-Benachrichtigung gesendet, sofern du nicht zurückgekommen bist und sie gesehen hast. Sie wird an deine Handys, deine Computer oder beides gesendet, je nachdem, was in der Zeile für diese Art steht.
- Wenn dich 15 Minuten später noch nichts erreicht hat und es nicht warten kann, wird dafür eine E-Mail gesendet, höchstens eine pro Stunde. Was du gesehen oder erledigt hast, wird ausgelassen. Jede Aufgabe ist nur einmal enthalten, und zwar mit ihrem aktuellen Stand. An den meisten Tagen ist die morgendliche Zusammenfassung die einzige E-Mail.
- Als zugestellt gilt eine Benachrichtigung, wenn sie auf deinem Handy oder in deinem Browser angezeigt wurde oder Telegram die Nachricht angenommen hat. Ein ausgeschaltetes, offline befindliches Handy oder ein Handy mit deaktivierten Benachrichtigungen zählt nicht. Dasselbe gilt für Telegram, solange du das Dashboard nutzt. Wenn eine Benachrichtigung nur auf einem Computer angezeigt wurde, werden dringende oder heute fällige Aufgaben trotzdem per E-Mail gesendet: Vielleicht bist du gerade nicht da.
- Wenn du keine Handy-App, Browser-Benachrichtigungen oder Telegram hast, wird für alles oben eine E-Mail gesendet.
- Telegram ist nicht erreichbar: Die Push-Benachrichtigung wird trotzdem einmal gesendet. Telegram wird automatisch erneut versucht.
- Ein Teammitglied weist dir eine Aufgabe zu und deine Machine kann dich weder über ein Handy noch über Telegram erreichen: Wenn du sie noch nicht gesehen hast, erhältst du nach 15 Minuten eine E-Mail mit dem Titel und einem Link. Deaktiviere **E-Mail** für **Ergebnisse und Fragen**, um das auszuschalten.
- Deine KI-Anmeldung läuft ab: Während deiner Arbeitszeiten erhältst du eine Benachrichtigung über die Kanäle, die du für **Ergebnisse und Fragen** ausgewählt hast. Die Push-Benachrichtigung sagt dir, was pausiert wird. Wenn deine Machine eine Einrichtungsseite oder einen Dashboard-Link hat, enthält die E-Mail die Schaltfläche **Erneut anmelden**. Wenn für deine Claude-Anmeldung ein Ablaufdatum bekannt ist, kann die einmalige E-Mail bis zu 3 Tage vorher kommen.
- Außerhalb deiner Arbeitszeiten wird nichts gesendet. Die morgendliche Zusammenfassung enthält die Benachrichtigung.
- Eine neue Aufgabe für die Arbeit an einem freien Tag wartet bis zur Zusammenfassungszeit an deinem nächsten Arbeitstag. Bei der Aufgabe wird angezeigt, wann du benachrichtigt wirst, zum Beispiel „Benachrichtigung Mo., 2. Nov. · 08:30“.

Fortschritte und Änderungen lösen keine Benachrichtigungen aus. Ein neues Ergebnis für eine Aufgabe, die du noch nicht gesehen hast, wird aktualisiert, ohne eine neue Benachrichtigung zu senden. Bei mehreren Benachrichtigungen kurz hintereinander hörst du nur einmal einen Ton. Das App-Symbol zeigt an, wie viele Aufgaben deine Aufmerksamkeit brauchen.

## Schaltflächen in Benachrichtigungen

Jede Benachrichtigung bietet Schaltflächen für den nächsten Schritt. In der Handy-App:

- Neue Aufgabe: **Ausführen**, **Zurückstellen**, **Als erledigt markieren**.
- Entwurf fertig: **Entwurf öffnen**, **Zurückstellen**, **Als erledigt markieren**.
- Ergebnis fertig: **Öffnen**, **Als erledigt markieren**, **Zurückstellen**.
- Deine Antwort wird gebraucht, etwas hängt fest oder du musst dich anmelden: **Antworten**, **Öffnen** oder **Anmelden**, dann **Zurückstellen** und **Als erledigt markieren**.
- Erinnerung: **Als erledigt markieren**, **Zurückstellen**, **Öffnen**.
- Jemand hat noch nicht geantwortet: **Zum Erinnern schreiben**, **Zurückstellen**, **Als erledigt markieren**. Auf dem iPhone heißt die erste Schaltfläche **Ausführen**.
- Morgendliche Zusammenfassung: Tippe darauf, um sie zu öffnen.

Im Browser und in Telegram werden jeweils zwei davon angezeigt. Bei Fragen zu einer Fleet gibt es weiterhin die Optionen **Antworten** und **Ablehnen**.

Über eine Benachrichtigung wird nichts gesendet, bezahlt oder eingereicht. Ein Entwurf wird immer zuerst geöffnet, damit du ihn vor dem Senden sehen kannst. **Entwurf öffnen** zeigt die Aufgabe samt vollständigem Entwurf in deiner Liste. **Ausführen** startet nur die Arbeit an einer neuen Aufgabe, und **Zum Erinnern schreiben** erstellt nur einen Entwurf dafür.

In der Handy-App musst du dein Gerät entsperren, bevor du **Zurückstellen** oder **Als erledigt markieren** kannst. Im Browser öffnen die Schaltflächen das Dashboard, wo die Aktion ausgeführt wird. Mit **Zurückstellen** wird die Aufgabe in zwei Stunden wieder angezeigt oder, bei einer Erinnerung, morgen früh.

E-Mails enthalten Links zum Öffnen und bei Aufgaben, die warten, auch zum Zurückstellen. Die Links öffnen nur das Dashboard.

Wenn du auf eine Benachrichtigung tippst oder in einer E-Mail oder auf Telegram **Öffnen** auswählst, wird die Aufgabe in deiner Liste hervorgehoben, unabhängig davon, wo sie sich gerade befindet: **Gerade erledigt**, **Erledigt**, **Kommt später zurück** oder eine andere Ansicht. Der Chat wird nie geöffnet. Wenn die Seite noch nicht aktuell war, wird die Aufgabe angezeigt, sobald sie aktualisiert wurde.

## Die morgendliche Zusammenfassung

Sie kommt an Arbeitstagen zur Uhrzeit, die du unter **Morgendliche Zusammenfassung** festgelegt hast, sofern es etwas zu berichten gibt. Liegt diese Uhrzeit vor **Zurückgestelltes kommt um**, wartet die Zusammenfassung bis 5 Minuten danach, damit die Aufgaben enthalten sind, die an diesem Morgen wieder anstehen. Mit **Vorschau** kannst du sie ansehen, ohne sie zu senden.

Wenn dich die Zusammenfassung nirgendwo erreichen kann, zum Beispiel weil dein Computer noch nicht wieder online ist, wird bis zu 3 Stunden lang alle 5 Minuten erneut versucht, sie zu senden, und zwar nur innerhalb deiner Arbeitszeiten. Für die abendliche Zusammenfassung gilt dasselbe.

Standardmäßig wird sie als Push-Benachrichtigung und per E-Mail gesendet. Sie ist kurz genug, um sie auf einen Blick zu lesen:

- eine Begrüßung mit den wichtigsten Neuigkeiten des Tages, etwa „Guten Morgen, Sam, 2 Antworten sind versandbereit“ oder bei einer Aufgabe „Guten Morgen, Sam, wartet auf dein OK: Bestellformular senden“. Als bereit zählen nur Aufgaben mit einem Entwurf oder Ergebnis, das du freigeben musst. Eine Aufgabe, bei der zuerst deine Antwort gebraucht wird, zählt nicht dazu;
- die Aufgaben, die in der Begrüßung gezählt werden, jeweils mit einem Link zum Öffnen, sowie alles, was heute fällig ist. Andernfalls werden höchstens drei Aufgaben aufgeführt;
- Aufgaben, die du selbst hinzugefügt hast und für die du noch etwas tun musst, bis zu fünf, unabhängig davon, was in der Begrüßung gezählt wird;
- wie viele weitere Aufgaben warten und wie lange du bei deinem Tempo dafür brauchst, etwa „12 weitere warten, dauert ungefähr 5 Min.“ Aufgaben, bei denen deine Antwort gebraucht wird, sind in dieser Zeit nicht enthalten. Eine Aufgabe, die heute fällig ist, aber bis später zurückgestellt wurde, oder an der The Machine noch arbeitet, wird erst gezählt, wenn du etwas tun musst. Die Anzahl entspricht den Aufgaben, die in deiner Liste auf dich warten;
- deine Termine in einer Zeile.

Mit **Öffnen** wird die Aufgabe in deiner Liste hervorgehoben, auch wenn sie erledigt oder zurückgestellt ist. Ein Versprechen öffnet die zugehörige Aufgabe oder, falls es noch keine gibt, die eigene Seite.

Die Push-Benachrichtigung enthält dasselbe, aber ohne Links. Tippe darauf oder auf den Link am Ende der E-Mail, um die Zusammenfassung erneut unter **Aufgaben** zu lesen.

## Die abendliche Zusammenfassung

Sie kommt an Arbeitstagen einmal zur Uhrzeit, die unter **Arbeitszeiten** festgelegt ist. Standardmäßig ist das 15 Minuten vor **Bis**. Sie wird über die Kanäle gesendet, die du in der zugehörigen Zeile oben ausgewählt hast. Sie kommt nur an Tagen, an denen du da warst: Du hast das Dashboard genutzt oder dort, in Telegram, im Chat oder per Sprache eine Entscheidung zu einer Aufgabe getroffen. An einem Tag, an dem keine Aufgabe erledigt und kein Termin wahrgenommen wurde, kommt keine Zusammenfassung.

Sie beginnt mit einer Tagesbilanz, etwa „Guten Abend, Sam, heute 4 Aufgaben erledigt“. Danach folgen die Bereiche **Arbeit** und **Privat**. Ein leerer Bereich wird ausgelassen. Eine Meldung zu deiner Machine selbst erscheint in keinem der beiden Bereiche. Jeder Bereich enthält:

- **Heute erledigt**: bis zu drei Aufgaben, die du oder deine Machine erledigt habt, danach „+12 weitere“ und die Termine des Tages, etwa „+3 Termine: Preisgespräch und 2 weitere“;
- **Offen für morgen** (am Freitag für deinen nächsten Arbeitstag): die ersten Termine und alles, was fällig ist.

Am Ende steht, wie viele Aufgaben noch deine Aufmerksamkeit brauchen. Tippe auf die Push-Benachrichtigung oder auf den Link am Ende der E-Mail, um die Zusammenfassung mit **Arbeit kopieren** und **Privat kopieren** erneut zu lesen. Deaktiviere die zugehörige Zeile, um sie abzuschalten.

## Datenschutz

Push-Benachrichtigungen werden von deiner Machine direkt und verschlüsselt an dein Gerät gesendet. E-Mails laufen über den Mailserver von The Machine und deinen E-Mail-Anbieter. Wenn [Sorgfältig](security-levels.md) Aufgabentexte in Benachrichtigungen ausblendet, enthalten E-Mails nur Anzahlen. Deaktiviere **E-Mail** für eine Art, um sie von E-Mails auszuschließen.

Aktiviere Push-Benachrichtigungen für ein Gerät unter **Dieses Gerät** oder sieh dir [App installieren](phone-app.md) an. Die [Handy-App](mobile-app.md) erhält eine einfache Zeile über Apple oder Google und fragt dann deine Machine nach dem Titel und dem nächsten Schritt.
