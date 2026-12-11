---
title: Benachrichtigungen
area: settings
summary: Was dich wo und wann erreicht: Nur was nicht warten kann, meldet sich. Alles andere kommt in einer morgendlichen Zusammenfassung.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 265fe75dbec57f0d
---
Weniger Benachrichtigungen oder andere? Wähle unter **Einstellungen** > **Benachrichtigungen** aus, wo dich die einzelnen Arten erreichen:

- **Neue Aufgaben**: nur was nicht warten kann, zum Beispiel etwas, das heute fällig oder dringend ist.
- **Ergebnisse und Fragen**: ein fertiger Antwortentwurf, eine Anmeldung, die für eine Aufgabe nötig ist, oder eine Frage zu Fleet.
- **Erinnerungen**: zurückgestellte Aufgaben und ausstehende Antworten, die wieder anstehen.
- **Morgendliche Zusammenfassung**: eine kurze Zusammenfassung deines Tages. Mehr dazu weiter unten.
- **Abendliche Zusammenfassung**: was du heute erledigt hast und was morgen noch offen ist. Mehr dazu weiter unten.

Für jede Art gibt es einen Schalter für **Telefon** (die Handy-App oder Benachrichtigungen im Browser deines Handys), **Desktop** (die Desktop-App oder Benachrichtigungen im Browser deines Computers), **Telegram**, sobald du es eingerichtet hast, und **E-Mail** auf einer gehosteten Machine oder einer Machine im The Machine Network. Alles ist aktiviert, außer den Zusammenfassungen bei Telegram. Für Telefon und Desktop gilt zunächst die Einstellung deines alten **Push**-Schalters.

In einer Spalte ohne eingerichtetes Gerät steht **Noch keine**. Die Schalter funktionieren erst, wenn für das Gerät Benachrichtigungen aktiviert sind. Unter der Tabelle wird für jedes Gerät angezeigt, ob es ein Handy oder ein Desktop ist.

Deine **Arbeitszeiten** findest du im selben Tab: Arbeitstage, Zeiten, zu denen Benachrichtigungen gesendet werden dürfen, wann Zurückgestelltes wieder ansteht, die Zeiten für Zusammenfassungen und deine Zeitzone. Mehr dazu unter [Arbeitszeiten](work-hours.md).

## Nur was nicht warten kann

Eine Push-Benachrichtigung, eine Telegram-Nachricht oder eine E-Mail wird nur gesendet, wenn:

- eine Aufgabe heute fällig oder als dringend markiert ist;
- eine erwartete Antwort als Entwurf bereit zum Senden ist;
- du dich für eine Aufgabe anmelden musst;
- eine zurückgestellte Aufgabe zur gewählten Zeit wieder ansteht.

Alles andere erscheint unauffällig im Dashboard und lautlos in Telegram und wartet auf die morgendliche Zusammenfassung. An einem freien Tag meldet sich nur, was dringend oder heute fällig ist. Du erhältst höchstens 8 Push-Benachrichtigungen am Tag. Wenn du das Dashboard 3 Tage lang nicht öffnest, erhältst du nur die morgendliche Zusammenfassung, bis du wieder da bist.

## Wann Benachrichtigungen gesendet werden

Es wird geprüft, ob du das Dashboard tatsächlich verwendest, nicht nur, ob es geöffnet ist:

- Bei aktiver Nutzung, also wenn das Dashboard im Vordergrund ist und du in den letzten 10 Minuten geklickt, getippt oder gescrollt hast, meldet sich nichts. Telegram-Nachrichten kommen lautlos an. Nur das Öffnen oder Neuladen zählt nicht.
- Wenn du nicht da bist, also das Dashboard im Hintergrund oder geschlossen ist oder du 10 Minuten lang nichts gemacht hast, wird eine Minute nach deinem Weggang eine Push-Benachrichtigung gesendet, sofern du nicht zurückgekommen bist und sie gesehen hast. Sie geht an dein Handy, deinen Computer oder beide, wie in der Zeile für diese Art angegeben.
- Wenn dich nach 15 Minuten noch nichts erreicht hat und es nicht warten kann, wird eine E-Mail dafür gesendet, höchstens eine pro Stunde. Was du bereits gesehen oder erledigt hast, wird ausgelassen. Jede Aufgabe kommt nur einmal vor, mit ihrem aktuellen Stand. An den meisten Tagen ist die morgendliche Zusammenfassung die einzige E-Mail.
- Als zugestellt gilt eine Benachrichtigung, wenn sie auf deinem Handy oder im Browser angezeigt wurde oder Telegram die Nachricht angenommen hat. Ein ausgeschaltetes oder offline befindliches Handy sowie ein Handy, auf dem Benachrichtigungen deaktiviert sind, zählen nicht. Das gilt auch für Telegram, während du das Dashboard verwendest. Wurde etwas nur auf einem Computer angezeigt, wird Dringendes oder heute Fälliges trotzdem per E-Mail gesendet: Vielleicht bist du gerade nicht da.
- Hast du keine Handy-App, keine Browser-Benachrichtigungen und kein Telegram, wird alles oben per E-Mail gesendet.
- Ist Telegram nicht erreichbar, wird die Push-Benachrichtigung trotzdem einmal gesendet und Telegram automatisch erneut versucht.
- Weist dir ein Teammitglied eine Aufgabe zu und deine Machine kann dich weder per Handy noch über Telegram erreichen, erhältst du nach 15 Minuten eine E-Mail mit dem Titel und einem Link, falls du die Aufgabe noch nicht gesehen hast. Deaktiviere **E-Mail** für **Ergebnisse und Fragen**, um das auszuschalten.
- Läuft deine KI-Anmeldung ab, erhältst du während deiner Arbeitszeiten eine Benachrichtigung über die Kanäle, die du für **Ergebnisse und Fragen** ausgewählt hast. Die Push-Benachrichtigung sagt, was pausiert wird. Wenn deine Machine eine Einrichtungsseite oder einen Dashboard-Link hat, enthält die E-Mail die Schaltfläche **Erneut anmelden**. Wenn das bekannte Ablaufdatum deiner Claude-Anmeldung feststeht, kann die einmalige E-Mail bis zu 3 Tage vorher kommen.
- Außerhalb deiner Arbeitszeiten kommt nichts. Die morgendliche Zusammenfassung enthält die Information.
- Eine neue Arbeitsaufgabe an einem freien Tag wartet bis zur Zusammenfassungszeit deines nächsten Arbeitstags. Bei der Aufgabe steht, wann sie dich erreicht, zum Beispiel „Benachrichtigung Mo., 2. Nov. · 08:30“.

Fortschritte und Änderungen lösen keine Benachrichtigungen aus. Gibt es ein neueres Ergebnis zu einer Aufgabe, die du noch nicht gesehen hast, wird es aktualisiert, ohne eine neue Benachrichtigung zu senden. Mehrere Benachrichtigungen auf einmal lösen nur eine Meldung aus. Das App-Symbol zeigt, wie viele Aufgaben deine Aufmerksamkeit brauchen.

## Schaltflächen in Benachrichtigungen

Jede Benachrichtigung enthält Schaltflächen für den nächsten Schritt. In der Handy-App:

- Neue Aufgabe: **Ausführen**, **Zurückstellen**, **Erledigen**.
- Entwurf bereit: **Entwurf öffnen**, **Zurückstellen**, **Erledigen**.
- Ergebnis bereit: **Öffnen**, **Erledigen**, **Zurückstellen**.
- Antwort nötig, Aufgabe blockiert oder Anmeldung erforderlich: **Antworten**, **Öffnen** oder **Anmelden**, dann **Zurückstellen** und **Erledigen**.
- Erinnerung: **Erledigen**, **Zurückstellen**, **Öffnen**.
- Morgendliche Zusammenfassung: Zum Öffnen antippen.

Im Browser und in Telegram werden zwei davon angezeigt. Bei Fragen zu Fleet gibt es weiterhin die Optionen **Antworten** und **Ablehnen**.

Über eine Benachrichtigung wird nichts gesendet, bezahlt oder eingereicht. Ein Entwurf wird immer zuerst geöffnet, damit du ihn vor dem Senden sehen kannst. **Entwurf öffnen** zeigt die Aufgabe mit dem vollständigen Entwurf in deiner Liste. **Ausführen** startet nur die Arbeit an einer neuen Aufgabe.

In der Handy-App musst du dich zuerst entsperren, um **Zurückstellen** oder **Erledigen** auszuwählen. Im Browser wird das Dashboard geöffnet. Dort wird die Aktion ausgeführt und die Option „Rückgängig“ angezeigt. Beim Zurückstellen steht die Aufgabe nach zwei Stunden oder bei einer Erinnerung am nächsten Morgen wieder an.

E-Mails enthalten Links zum Öffnen und bei ausstehenden Aufgaben auch zum Zurückstellen. Sie öffnen nur das Dashboard.

Wenn du auf eine Benachrichtigung tippst oder in einer E-Mail oder Telegram auf **Öffnen**, wird die Aufgabe an ihrer aktuellen Stelle in deiner Liste hervorgehoben: **Gerade erledigt**, **Erledigt**, **Kommt später zurück** oder in einer anderen Ansicht. Der Chat wird nie geöffnet. Ist die Seite noch nicht auf dem neuesten Stand, wird der Aufgabe gefolgt, sobald sie aktualisiert ist.

## Die morgendliche Zusammenfassung

Sie kommt an Arbeitstagen zur Zeit deiner **Morgendliche Zusammenfassung**, sofern es etwas mitzuteilen gibt. Liegt diese Zeit vor **Zurückgestelltes kommt um**, wird die Zusammenfassung bis 5 Minuten danach zurückgehalten, damit die Aufgaben enthalten sind, die an diesem Morgen wieder anstehen. Mit **Vorschau** kannst du sie ansehen, ohne sie zu senden. Standardmäßig kommt sie als Push-Benachrichtigung und E-Mail. Sie ist kurz genug, um sie auf einen Blick zu lesen:

- eine Begrüßung mit dem Wichtigsten für heute, zum Beispiel „Guten Morgen, Sam. 2 Antworten sind bereit zum Senden“ oder bei einer Aufgabe „Guten Morgen, Sam. Bereit für deine Freigabe: Bestellformular senden“. Als bereit zählen nur Aufgaben mit einem Entwurf oder Ergebnis, das freigegeben werden kann. Aufgaben, bei denen zuerst deine Antwort nötig ist, zählen nicht dazu;
- die Aufgaben, die in der Begrüßung gezählt werden, jeweils mit einem Link zum Öffnen, sowie alles, was heute fällig ist. Gibt es das nicht, werden höchstens drei Aufgaben angezeigt;
- bis zu fünf Aufgaben, die du selbst hinzugefügt hast und die auf dich warten, unabhängig davon, was in der Begrüßung gezählt wird;
- wie viele weitere Aufgaben warten können und wie lange du bei deinem Tempo dafür brauchst, zum Beispiel „12 weitere können warten. Dauert etwa 5 Min., sie zu erledigen.“ Aufgaben, die auf deine Antwort warten, sind in dieser Zeit nicht enthalten. Eine Aufgabe, die heute fällig ist, aber bis später zurückgestellt wurde, oder an der The Machine noch arbeitet, wird erst gezählt, wenn sie auf dich wartet. Die Anzahl entspricht den Aufgaben, die in deiner Liste auf dich warten.
- deine Termine in einer Zeile.

Über **Öffnen** wird die Aufgabe in deiner Liste hervorgehoben, auch wenn sie bereits erledigt oder zurückgestellt ist. Ein Versprechen öffnet die zugehörige Aufgabe oder, falls es noch keine gibt, die eigene Seite.

Die Push-Benachrichtigung enthält dasselbe, aber ohne Links. Tippe darauf oder auf den Link am Ende der E-Mail, um die Zusammenfassung unter **Aufgaben** erneut zu lesen.

## Die abendliche Zusammenfassung

Sie kommt an Arbeitstagen einmal zu der in **Arbeitszeiten** festgelegten Zeit. Standardmäßig ist das 15 Minuten vor **Bis**. Sie wird über die in der Zeile oben ausgewählten Kanäle gesendet. Du erhältst sie nur an Tagen, an denen du aktiv warst: Du hast das Dashboard verwendet oder dort, in Telegram, im Chat oder per Sprache eine Entscheidung zu einer Aufgabe getroffen. An Tagen, an denen keine Aufgabe erledigt und kein Termin wahrgenommen wurde, kommt keine Zusammenfassung.

Sie beginnt mit einer Zusammenfassung des Tages, zum Beispiel „Guten Abend, Sam. Heute 4 Aufgaben erledigt“, und enthält dann einen Abschnitt **Arbeit** und einen Abschnitt **Privat**. Leere Abschnitte werden ausgelassen. Hinweise zu deiner Machine selbst erscheinen in keinem der beiden Abschnitte. Beide enthalten:

- **Heute erledigt**: bis zu drei Aufgaben, die du oder deine Machine erledigt habt, dann „+12 weitere“ und die Termine des Tages, zum Beispiel „+3 Termine: Gespräch zur Preisgestaltung und 2 weitere“;
- **Offen für morgen** (an einem Freitag für deinen nächsten Arbeitstag): die ersten Termine und alles, was fällig ist.

Am Ende steht, wie viele Aufgaben noch deine Aufmerksamkeit brauchen. Tippe auf die Push-Benachrichtigung oder auf den Link am Ende der E-Mail, um die Zusammenfassung erneut mit **Arbeit kopieren** und **Privat kopieren** zu lesen. Deaktiviere die Zeile, um sie abzubestellen.

## Datenschutz

Push-Benachrichtigungen werden direkt von deiner Machine an dein Gerät gesendet und dafür verschlüsselt. E-Mails laufen über den Mailserver von The Machine und deinen E-Mail-Anbieter. Wenn [Sorgfältig](security-levels.md) Aufgabentexte in Benachrichtigungen ausblendet, enthalten E-Mails nur Anzahlen. Deaktiviere **E-Mail** für eine Art, damit sie nicht per E-Mail gesendet wird.

Aktiviere Push-Benachrichtigungen für ein Gerät unter **Dieses Gerät** oder lies [App installieren](phone-app.md). Die [Handy-App](mobile-app.md) erhält eine einfache Mitteilung über Apple oder Google und fragt dann deine Machine nach dem Titel und dem nächsten Schritt.
