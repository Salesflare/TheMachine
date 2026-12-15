---
title: Benachrichtigungen
area: settings
summary: Was dich wo und wann erreicht: Nur Dringendes macht sich bemerkbar, alles andere findest du in einer morgendlichen Zusammenfassung.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: dd1a06fd9ac02a0a
---
Weniger Benachrichtigungen oder andere? Wähle unter **Einstellungen** > **Benachrichtigungen** aus, wo dich die einzelnen Arten erreichen:

- **Neue Aufgaben**: nur Dringendes, zum Beispiel etwas, das heute fällig oder dringend ist.
- **Ergebnisse und Fragen**: ein Antwortentwurf, der bereit zum Senden ist, eine Aufgabe, für die du dich anmelden musst, oder eine Frage zu einem Fleet.
- **Erinnerungen**: zurückgestellte Aufgaben und Antworten, auf die du wartest und die wieder anstehen.
- **Morgendliche Zusammenfassung**: eine kurze Zusammenfassung deines Tages. Mehr dazu weiter unten.
- **Abendliche Zusammenfassung**: was du heute erledigt hast und was für morgen offen ist. Mehr dazu weiter unten.

Für jede Art gibt es einen Schalter für **Telefon** (die Handy-App oder Benachrichtigungen im Browser auf einem Handy), **Desktop** (die Desktop-App oder Benachrichtigungen im Browser auf einem Computer), **Telegram**, sobald es eingerichtet ist, und **E-Mail** auf einer gehosteten Machine oder einer im The Machine Network. Alles ist aktiviert, außer den Zusammenfassungen für Telegram. **Telefon** und **Desktop** übernehmen den bisherigen Status deines **Push**-Schalters.

In einer Spalte ohne Gerät steht **Noch keine**. Ihre Schalter bleiben inaktiv, bis für mindestens ein Gerät Benachrichtigungen aktiviert sind. Unter der Tabelle steht bei jedem Gerät, ob es ein Handy oder ein Desktop ist.

Deine **Arbeitszeiten** findest du im selben Tab: Arbeitstage, wann Benachrichtigungen gesendet werden dürfen, wann Zurückgestelltes wieder ansteht, die Zeiten der Zusammenfassungen und deine Zeitzone. Mehr dazu unter [Arbeitszeiten](work-hours.md).

## Nur Dringendes

Eine Push-Benachrichtigung, ein Signalton von Telegram oder eine E-Mail wird nur gesendet, wenn:

- eine Aufgabe heute fällig oder als dringend markiert ist;
- ein Antwortentwurf zum Senden bereitsteht, auf den jemand wartet;
- du dich für eine Aufgabe anmelden musst;
- eine Zurückstellung zu dem von dir gewählten Zeitpunkt endet.

Alles andere erscheint still auf dem Dashboard (und ohne Ton in Telegram) und wartet auf die morgendliche Zusammenfassung. An einem freien Tag machen sich nur dringende oder heute fällige Aufgaben bemerkbar. Es gibt höchstens 8 Push-Benachrichtigungen am Tag. Wenn du das Dashboard 3 Tage lang nicht öffnest, kommt nur die morgendliche Zusammenfassung, bis du wieder da bist.

## Wann Benachrichtigungen gesendet werden

Es wird geprüft, ob du das Dashboard tatsächlich nutzt, nicht nur, ob es geöffnet ist:

- Wenn du es nutzt (es im Vordergrund ist und du in den letzten 10 Minuten geklickt, getippt oder gescrollt hast), gibt es keine Signaltöne. Telegram-Benachrichtigungen kommen ohne Ton. Nur Öffnen oder Neuladen zählt nicht.
- Wenn du nicht da bist (das Dashboard im Hintergrund oder geschlossen ist oder du 10 Minuten inaktiv warst), wird eine Minute nach deinem Weggehen eine Push-Benachrichtigung gesendet, sofern du nicht zurückgekommen bist und sie gesehen hast. Sie geht an deine Handys, Computer oder beides, je nachdem, was in der Zeile für diese Art angegeben ist.
- Wenn dich die Benachrichtigung auch nach 15 Minuten nicht erreicht hat und die Sache nicht warten kann, kommt eine E-Mail dazu, höchstens eine pro Stunde. Was du bereits gesehen oder erledigt hast, wird ausgelassen. Jede Aufgabe erscheint nur einmal und wird mit ihrem aktuellen Stand angezeigt. An den meisten Tagen ist die morgendliche Zusammenfassung die einzige E-Mail.
- Als erreicht gilt eine Benachrichtigung, wenn sie auf deinem Handy oder im Browser angezeigt wurde oder Telegram die Nachricht angenommen hat. Ein ausgeschaltetes, nicht verbundenes Handy oder ein Handy mit deaktivierten Benachrichtigungen zählt nicht. Dasselbe gilt für Telegram, wenn du gerade das Dashboard nutzt. Wird die Benachrichtigung nur auf einem Computer angezeigt, werden dringende oder heute fällige Aufgaben trotzdem per E-Mail gesendet: Vielleicht bist du gerade nicht da.
- Hast du keine Handy-App, keine Browser-Benachrichtigungen und kein Telegram? Dann kommt für alles oben eine E-Mail.
- Telegram ist nicht erreichbar: Die Push-Benachrichtigung wird trotzdem einmal gesendet und Telegram automatisch erneut versucht.
- Ein Teammitglied weist dir eine Aufgabe zu und deine Machine kann dich weder per Handy noch über Telegram erreichen: Wenn du sie nach 15 Minuten noch nicht gesehen hast, kommt eine E-Mail mit dem Titel und einem Link. **E-Mail** für **Ergebnisse und Fragen** deaktiviert diese Nachricht.
- Deine Anmeldung bei einer KI läuft ab: Während der Arbeitszeiten erhältst du eine Benachrichtigung über die Kanäle, die du für **Ergebnisse und Fragen** ausgewählt hast. Die Push-Benachrichtigung erklärt, was pausiert wird. Wenn deine Machine eine Einrichtungsseite oder einen Dashboard-Link hat, enthält die E-Mail die Schaltfläche **Erneut anmelden**. Wenn das bekannte Ablaufdatum deiner Claude-Anmeldung bevorsteht, kann die einmalige E-Mail bis zu 3 Tage vorher kommen.
- Außerhalb deiner Arbeitszeiten kommt nichts. Die morgendliche Zusammenfassung informiert dich darüber.
- Eine neue Arbeitsaufgabe an einem freien Tag wartet bis zur Uhrzeit der Zusammenfassung am nächsten Arbeitstag. Bei der Aufgabe steht, wann sie dich erreicht, zum Beispiel „Benachrichtigung Mo., 2. Nov. · 08:30“.

Über Fortschritte und Änderungen gibt es keine Benachrichtigungen. Ein neues Ergebnis für eine Aufgabe, die du noch nicht gesehen hast, wird ergänzt, ohne eine neue Benachrichtigung auszulösen. Mehrere Benachrichtigungen auf einmal lösen nur einen Signalton aus. Das App-Symbol zeigt, wie viele Aufgaben deine Aufmerksamkeit brauchen.

## Schaltflächen in Benachrichtigungen

Jede Benachrichtigung hat Schaltflächen für den nächsten Schritt. In der Handy-App:

- Neue Aufgabe: **Ausführen**, **Zurückstellen**, **Erledigt**.
- Entwurf bereit: **Entwurf öffnen**, **Zurückstellen**, **Erledigt**.
- Ergebnis bereit: **Öffnen**, **Erledigt**, **Zurückstellen**.
- Deine Antwort oder Anmeldung wird gebraucht oder etwas steckt fest: **Antworten**, **Öffnen** oder **Anmelden**, danach **Zurückstellen** und **Erledigt**.
- Erinnerung: **Erledigt**, **Zurückstellen**, **Öffnen**.
- Jemand hat noch nicht geantwortet: **Nachricht zur Erinnerung schreiben**, **Zurückstellen**, **Erledigt**. Auf dem iPhone heißt die erste Schaltfläche **Ausführen**.
- Morgendliche Zusammenfassung: Tippe darauf, um sie zu öffnen.

Im Browser und in Telegram werden jeweils zwei Schaltflächen angezeigt. Bei Fleet-Fragen gibt es außerdem immer **Antworten** und **Ablehnen**.

Über eine Benachrichtigung wird nichts gesendet, bezahlt oder eingereicht. Ein Entwurf wird immer zuerst geöffnet, damit du ihn vor dem Senden siehst. **Entwurf öffnen** zeigt die Aufgabe mit dem vollständigen Entwurf in deiner Liste. **Ausführen** startet nur die Arbeit an einer neuen Aufgabe. **Nachricht zur Erinnerung schreiben** erstellt nur einen Entwurf.

In der Handy-App musst du dein Gerät erst entsperren, bevor du **Zurückstellen** oder **Erledigt** auswählen kannst. Im Browser öffnen die Schaltflächen das Dashboard, wo die Aktion ausgeführt wird. Bei **Zurückstellen** erscheint die Aufgabe nach zwei Stunden wieder. Bei einer Erinnerung kommt sie am nächsten Morgen wieder.

E-Mails enthalten Links zum Öffnen und bei Aufgaben, die warten können, auch zum Zurückstellen. Sie öffnen nur das Dashboard.

Wenn du auf eine Benachrichtigung oder in einer E-Mail oder Telegram auf **Öffnen** tippst, wird die Aufgabe an ihrer aktuellen Stelle in deiner Liste hervorgehoben: **Gerade erledigt**, **Erledigt**, **Kommt später zurück** oder in einer anderen Ansicht. Der Chat wird dabei nie geöffnet. Falls die Seite noch nicht auf dem neuesten Stand war, wird die Aufgabe angezeigt, sobald sie aktualisiert ist.

## Die morgendliche Zusammenfassung

Sie kommt an Arbeitstagen zur eingestellten Uhrzeit für **Morgendliche Zusammenfassung**, sofern es etwas zu berichten gibt. Liegt diese Uhrzeit vor **Zurückgestelltes kommt um**, wartet die Zusammenfassung bis 5 Minuten danach, damit die Aufgaben enthalten sind, die an diesem Morgen wieder anstehen. Mit **Vorschau** kannst du sie ansehen, ohne sie zu senden. Standardmäßig kommt sie als Push-Benachrichtigung und per E-Mail. Sie ist kurz genug, um sie auf einen Blick zu lesen:

- eine Begrüßung mit dem Wichtigsten für heute, zum Beispiel „Guten Morgen, Sam. 2 Antworten sind bereit zum Senden“ oder, wenn es nur eine Aufgabe gibt, „Guten Morgen, Sam. Bereit für deine Freigabe: Bestellformular senden“. Als bereit zählen nur Aufgaben mit einem Entwurf oder Ergebnis, das freigegeben werden muss. Eine Aufgabe, bei der zuerst deine Antwort gebraucht wird, zählt nicht dazu;
- die Aufgaben, die in der Begrüßung gezählt werden, jeweils mit einem Link zum Öffnen, sowie alles, was heute fällig ist. Andernfalls werden höchstens drei Aufgaben angezeigt;
- bis zu fünf Aufgaben, die du selbst hinzugefügt hast und bei denen du am Zug bist, unabhängig davon, was in der Begrüßung gezählt wird;
- wie viele weitere Aufgaben warten können und wie lange du dafür in deinem Tempo brauchst, zum Beispiel „12 weitere können warten. Dauert etwa 5 Min.“ Aufgaben, bei denen deine Antwort gebraucht wird, sind in dieser Zeit nicht enthalten. Eine Aufgabe, die heute fällig ist, aber bis später zurückgestellt wurde, oder an der The Machine noch arbeitet, wird erst gezählt, wenn du am Zug bist. Die Anzahl entspricht den Aufgaben, die in deiner Liste auf dich warten;
- deine Termine in einer Zeile.

**Öffnen** zeigt die Aufgabe hervorgehoben in deiner Liste, auch wenn sie erledigt oder zurückgestellt ist. Ein Versprechen öffnet die zugehörige Aufgabe oder, wenn es noch keine gibt, die Seite des Versprechens.

Die Push-Benachrichtigung enthält dieselben Informationen, aber ohne Links. Tippe darauf oder auf den Link am Ende der E-Mail, um die Zusammenfassung unter **Aufgaben** erneut aufzurufen.

## Die abendliche Zusammenfassung

Sie kommt an Arbeitstagen einmal zur unter **Arbeitszeiten** eingestellten Uhrzeit, standardmäßig 15 Minuten vor **Bis**, über die oben in der Zeile ausgewählten Kanäle. Sie kommt nur an Tagen, an denen du da warst: Du hast das Dashboard genutzt oder dort, in Telegram, im Chat oder per Sprachbefehl eine Entscheidung zu einer Aufgabe getroffen. Wenn an dem Tag keine Aufgabe erledigt und kein Termin wahrgenommen wurde, kommt keine Zusammenfassung.

Sie beginnt mit einer Anzahl für den Tag, zum Beispiel „Guten Abend, Sam. Heute 4 Aufgaben erledigt“, gefolgt von einem Abschnitt **Arbeit** und einem Abschnitt **Privat**. Leere Abschnitte werden ausgelassen. Eine Benachrichtigung über deine Machine selbst erscheint in keinem der beiden Abschnitte. Jeder Abschnitt enthält:

- **Heute erledigt**: bis zu drei Aufgaben, die du oder deine Machine abgeschlossen habt, danach „+12 weitere“ und die Termine des Tages, zum Beispiel „+3 Termine: Preisgespräch und 2 weitere“;
- **Offen für morgen** (am Freitag für deinen nächsten Arbeitstag): die ersten Termine und alles, was fällig ist.

Am Ende steht, wie viele Aufgaben noch deine Aufmerksamkeit brauchen. Tippe auf die Push-Benachrichtigung oder den Link am Ende der E-Mail, um die Zusammenfassung erneut aufzurufen und **Arbeit kopieren** oder **Privat kopieren** auszuwählen. Deaktiviere die zugehörige Zeile, um die Zusammenfassung abzuschalten.

## Datenschutz

Push-Benachrichtigungen werden direkt von deiner Machine an dein Gerät gesendet und dafür verschlüsselt. E-Mails laufen über den Mailserver von The Machine und deinen E-Mail-Anbieter. Wenn [Sorgfältig](security-levels.md) Aufgabentexte in Benachrichtigungen ausblendet, enthalten E-Mails nur Zahlen. Deaktiviere **E-Mail** für eine Benachrichtigungsart, wenn du sie nicht per E-Mail erhalten möchtest.

Aktiviere Push-Benachrichtigungen für ein Gerät unter **Dieses Gerät** oder lies [App installieren](phone-app.md). Die [Handy-App](mobile-app.md) sendet über Apple oder Google eine einfache Zeile und fragt deine Machine anschließend nach dem Titel und dem nächsten Schritt.
