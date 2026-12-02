---
title: Benachrichtigungen
area: settings
summary: Was dich wann und wo erreicht: Nur Unaufschiebbares löst einen Signalton aus, alles andere steht in einer Morgenzusammenfassung.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: fd48d09a53f28be6
---
Weniger Benachrichtigungen oder andere? Wähle unter **Einstellungen**, **Benachrichtigungen** aus, wo dich die einzelnen Arten erreichen:

- **Neue Aufgaben**: nur Unaufschiebbares, zum Beispiel etwas, das heute fällig oder dringend ist.
- **Ergebnisse und Fragen**: ein Entwurf, der zum Senden bereit ist, eine Aufgabe, für die du dich anmelden musst, oder eine Fleet-Frage.
- **Erinnerungen**: zurückgestellte Aufgaben und ausstehende Antworten, die wieder anstehen.
- **Morgendliche Zusammenfassung**: eine kurze Zusammenfassung deines Tages. Mehr dazu weiter unten.
- **Abendliche Zusammenfassung**: was du heute erledigt hast und was morgen noch offen ist. Mehr dazu weiter unten.

Für jede Art gibt es Schalter für **Telefon** (die Handy-App oder Benachrichtigungen im Browser eines Handys), **Desktop** (die Desktop-App oder Benachrichtigungen im Browser eines Computers), **Telegram**, sobald es eingerichtet ist, und **E-Mail** auf einer gehosteten Machine oder einer Machine im The Machine Network. Alle sind aktiviert, außer die Zusammenfassungen bei Telegram. **Telefon** und **Desktop** übernehmen anfangs den Status deines bisherigen **Push**-Schalters.

In einer Spalte ohne eingerichtetes Gerät steht **Noch keine**. Die Schalter funktionieren dort erst, wenn Benachrichtigungen für mindestens ein Gerät aktiviert sind. Unter der Tabelle steht bei jedem Gerät, ob es ein Handy oder ein Desktop ist.

Deine **Arbeitszeiten** findest du im selben Tab: Arbeitstage, wann Benachrichtigungen gesendet werden dürfen, wann Zurückgestelltes wieder ansteht, die Zeiten für Zusammenfassungen und deine Zeitzone. Mehr dazu unter [Arbeitszeiten](work-hours.md).

## Nur Unaufschiebbares

Eine Push-Benachrichtigung, ein Signalton bei Telegram oder eine E-Mail kommt nur bei:

- einer Aufgabe, die heute fällig oder als dringend markiert ist;
- einer Antwort, auf die jemand wartet und die als Entwurf bereit zum Senden ist;
- einer Aufgabe, für die du dich anmelden musst;
- einer Zurückstellung, die zum ausgewählten Zeitpunkt endet.

Alles andere erscheint unauffällig im Dashboard und ohne Ton bei Telegram. Dort wartet es auf die Morgenzusammenfassung. An einem freien Tag gibt es nur bei Dringendem oder heute Fälligem einen Signalton. Pro Tag gibt es höchstens 8 Push-Benachrichtigungen. Wenn du das Dashboard 3 Tage lang nicht öffnest, kommt nur die Morgenzusammenfassung, bis du wieder da bist.

## Wann Benachrichtigungen kommen

Es wird geprüft, ob du das Dashboard tatsächlich nutzt, nicht nur, ob es geöffnet ist:

- Wenn du es nutzt (es im Vordergrund ist und du in den letzten 10 Minuten geklickt, getippt oder gescrollt hast), gibt es keinen Signalton. Telegram-Nachrichten kommen ohne Ton. Es reicht nicht, das Dashboard nur zu öffnen oder neu zu laden.
- Wenn du nicht da bist (das Dashboard im Hintergrund oder geschlossen ist oder du es seit 10 Minuten nicht genutzt hast), kommt eine Push-Benachrichtigung eine Minute, nachdem du es verlassen hast, sofern du nicht zurückgekommen bist und sie gesehen hast. Sie wird an deine Handys, deine Computer oder beide gesendet, je nachdem, was in der Zeile für diese Art steht.
- Wenn dich die Benachrichtigung auch 15 Minuten später nicht erreicht hat und es nicht warten kann, kommt dafür eine E-Mail, höchstens eine pro Stunde. Was du gesehen oder erledigt hast, wird ausgelassen. Jede Aufgabe erscheint nur einmal und mit ihrem aktuellen Stand. An den meisten Tagen ist die Morgenzusammenfassung die einzige E-Mail.
- Als erreicht gilt eine Benachrichtigung, wenn sie auf deinem Handy oder in deinem Browser angezeigt wurde oder Telegram die Nachricht angenommen hat. Ein ausgeschaltetes oder offline befindliches Handy sowie ein Handy mit deaktivierten Benachrichtigungen zählen nicht. Das gilt auch für Telegram, solange du das Dashboard nutzt. Wird etwas nur auf einem Computer angezeigt, werden dringende oder heute fällige Aufgaben trotzdem per E-Mail gesendet: Vielleicht bist du gerade nicht da.
- Hast du keine Handy-App, keine Browser-Benachrichtigungen und kein Telegram? Dann kommt für alles Obige eine E-Mail.
- Telegram nicht erreichbar: Die Push-Benachrichtigung wird trotzdem einmal gesendet und Telegram versucht es automatisch erneut.
- Gibt dir ein Teammitglied eine Aufgabe und deine Machine kann dich weder per Handy noch über Telegram erreichen, kommt nach 15 Minuten eine E-Mail mit dem Titel und einem Link, sofern du die Aufgabe noch nicht gesehen hast. Deaktiviere **E-Mail** für **Ergebnisse und Fragen**, um das auszuschalten.
- Läuft deine Claude-Anmeldung innerhalb von 3 Tagen ab oder ist sie bereits abgelaufen, kommt einmal pro Anmeldung eine E-Mail mit **Erneut anmelden**. Deaktiviere **E-Mail** für **Ergebnisse und Fragen**, um das auszuschalten.
- Außerhalb deiner Arbeitszeiten kommt nichts. Die Morgenzusammenfassung enthält es.
- Eine neue Arbeitsaufgabe an einem freien Tag wartet bis zur Zusammenfassungszeit an deinem nächsten Arbeitstag. Bei der Aufgabe steht, wann sie dich erreicht, zum Beispiel „Benachrichtigung Mo. 2. Nov. · 08:30“.

Fortschritte und Änderungen lösen keine Benachrichtigungen aus. Gibt es ein neueres Ergebnis für eine Aufgabe, die du noch nicht gesehen hast, wird sie aktualisiert, ohne eine neue Benachrichtigung zu senden. Bei mehreren Benachrichtigungen auf einmal gibt es nur einen Signalton. Das App-Symbol zeigt, wie viele Aufgaben deine Aufmerksamkeit brauchen.

## Schaltflächen in Benachrichtigungen

Jede Benachrichtigung hat Schaltflächen für den nächsten Schritt. In der Handy-App:

- Neue Aufgabe: Ausführen, Zurückstellen, Als erledigt markieren.
- Entwurf bereit: Entwurf öffnen, Zurückstellen, Als erledigt markieren.
- Ergebnis bereit: Öffnen, Als erledigt markieren, Zurückstellen.
- Deine Antwort oder Anmeldung wird benötigt oder etwas hängt fest: Antworten, Öffnen oder Anmelden, dann Zurückstellen und Als erledigt markieren.
- Erinnerung: Als erledigt markieren, Zurückstellen, Öffnen.
- Morgenzusammenfassung: Tippe darauf, um sie zu öffnen.

Im Browser und bei Telegram werden zwei davon angezeigt. Bei Fleet-Fragen gibt es weiterhin einmal die Möglichkeit, zu antworten oder abzulehnen.

Über eine Benachrichtigung wird nichts gesendet, bezahlt oder eingereicht. Ein Entwurf wird immer zuerst geöffnet, damit du ihn vor dem Senden sehen kannst. „Entwurf öffnen“ zeigt die Aufgabe mit dem vollständigen Entwurf in deiner Liste. „Ausführen“ startet nur die Arbeit an einer neuen Aufgabe.

In der Handy-App musst du dein Gerät zuerst entsperren, um etwas zurückzustellen oder als erledigt zu markieren. Im Browser öffnet sich das Dashboard. Dort wird die Aktion ausgeführt und „Rückgängig“ angezeigt. Eine zurückgestellte Aufgabe kommt in zwei Stunden wieder, eine Erinnerung am nächsten Morgen.

E-Mails enthalten Links zum Öffnen und, wenn etwas noch aussteht, zum Zurückstellen. Die Links öffnen nur das Dashboard.

Wenn du auf eine Benachrichtigung oder in einer E-Mail oder bei Telegram auf „Öffnen“ tippst, wird die Aufgabe in deiner Liste hervorgehoben, wo auch immer sie sich gerade befindet: **Gerade erledigt**, **Erledigt**, **Kommt später zurück** oder in einer anderen Ansicht. Der Chat wird dabei nie geöffnet. Falls die Seite noch nicht aktualisiert ist, folgt sie der Aufgabe, sobald sie es ist.

## Die morgendliche Zusammenfassung

Sie kommt an Arbeitstagen zur Zeit deiner **Morgendliche Zusammenfassung**, sofern es etwas zu berichten gibt. Liegt dieser Zeitpunkt vor **Zurückgestelltes kommt um**, wartet sie bis 5 Minuten danach, damit die Aufgaben enthalten sind, die an diesem Morgen wieder anstehen. Mit **Vorschau** kannst du sie dir anzeigen lassen, ohne sie zu senden. Standardmäßig kommt sie als Push-Benachrichtigung und per E-Mail. Sie ist kurz genug, um sie auf einen Blick zu lesen:

- eine Begrüßung mit dem Wichtigsten für heute, zum Beispiel „Guten Morgen, Sam, 2 Antworten sind bereit zum Senden“ oder bei einer Aufgabe „Guten Morgen, Sam, wartet auf dein OK: Bestellformular senden“. Als bereit zählen nur Aufgaben mit einem Entwurf oder einem Ergebnis, das du freigeben kannst. Eine Aufgabe, die zuerst deine Antwort braucht, zählt nicht dazu;
- die Aufgaben, die in der Begrüßung gezählt werden, jeweils mit einem Link zum Öffnen, sowie was heute fällig ist. Andernfalls gibt es höchstens drei Aufgaben;
- bis zu fünf Aufgaben, die du selbst hinzugefügt hast und die noch auf dich warten, unabhängig davon, was in der Begrüßung gezählt wird;
- wie viele weitere Aufgaben warten können und wie lange sie bei deinem Tempo dauern, zum Beispiel „12 weitere können warten, etwa 5 Min. zum Erledigen.“ Aufgaben, die auf deine Antwort warten, werden bei der Zeit nicht mitgezählt. Eine heute fällige Aufgabe, die bis später zurückgestellt ist, oder an der The Machine noch arbeitet, wird erst gezählt, wenn sie auf dich wartet. Die Anzahl entspricht den Aufgaben, die in deiner Liste auf dich warten.
- deine Termine in einer Zeile.

„Öffnen“ zeigt die Aufgabe hervorgehoben in deiner Liste, auch wenn sie erledigt oder zurückgestellt ist. Über ein Versprechen wird die zugehörige Aufgabe geöffnet oder, falls es noch keine gibt, die Seite des Versprechens.

Die Push-Benachrichtigung enthält dasselbe, aber ohne Links. Tippe darauf oder auf den Link am Ende der E-Mail, um diese Zusammenfassung erneut unter **Aufgaben** zu lesen.

## Die abendliche Zusammenfassung

Sie kommt an Arbeitstagen einmal zur in **Arbeitszeiten** festgelegten Uhrzeit, standardmäßig 15 Minuten vor **Bis**, über die in der Zeile oben ausgewählten Wege. Sie kommt nur an Tagen, an denen du da warst: Du hast das Dashboard genutzt oder eine Aufgabe im Dashboard, bei Telegram, im Chat oder per Sprache bearbeitet. Wenn an einem Tag keine Aufgabe erledigt und kein Meeting abgehalten wurde, kommt keine Zusammenfassung.

Sie beginnt mit einer Zusammenfassung des Tages als Zahl, zum Beispiel „Guten Abend, Sam, heute 4 Aufgaben erledigt“. Danach folgen ein Abschnitt **Arbeit** und ein Abschnitt **Privat**. Leere Abschnitte werden ausgelassen. Hinweise zu deiner Machine selbst erscheinen in keinem der beiden Abschnitte. Beide enthalten:

- **Heute erledigt**: bis zu drei Aufgaben, die du oder deine Machine abgeschlossen habt, danach „+12 weitere“ und die Meetings des Tages, zum Beispiel „+3 Meetings: Preisgespräch und 2 weitere“;
- **Offen für morgen** (am Freitag für deinen nächsten Arbeitstag): die nächsten Meetings und alles, was fällig ist.

Zum Schluss steht, wie viele Aufgaben noch deine Aufmerksamkeit brauchen. Tippe auf die Push-Benachrichtigung oder auf den Link am Ende der E-Mail, um sie erneut zu lesen. Dort findest du **Arbeit kopieren** und **Privat kopieren**. Deaktiviere die entsprechende Zeile, um sie abzuschalten.

## Datenschutz

Push-Benachrichtigungen gehen direkt von deiner Machine an dein Gerät und werden für dieses verschlüsselt. E-Mails laufen über den Mailserver von The Machine und deinen E-Mail-Anbieter. Wenn [Sorgfältig](security-levels.md) Aufgabentexte in Benachrichtigungen ausblendet, enthalten E-Mails nur Zahlen. Deaktiviere **E-Mail** für eine Art, damit sie nicht per E-Mail gesendet wird.

Aktiviere Push-Benachrichtigungen für ein Gerät unter **Dieses Gerät** oder lies [App installieren](phone-app.md). Die [Handy-App](mobile-app.md) sendet über Apple oder Google eine einfache Zeile und fragt deine Machine anschließend nach dem Titel und dem nächsten Schritt.
