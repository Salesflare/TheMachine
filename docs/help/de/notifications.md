---
title: Benachrichtigungen
area: settings
summary: Was dich wo und wann erreicht: Nur was nicht warten kann, macht sich bemerkbar. Alles andere findest du in einer morgendlichen Zusammenfassung.
covers: settings:notify
code: machine/notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: f07255d7a30493de
---
Weniger Benachrichtigungen oder andere? Wähle unter **Einstellungen** und **Benachrichtigungen** aus, wo dich die einzelnen Arten erreichen:

- **Neue Aufgaben**: nur was nicht warten kann, zum Beispiel etwas, das heute fällig oder dringend ist.
- **Ergebnisse und Fragen**: eine Antwort, die zum Senden bereit ist, eine erforderliche Anmeldung oder eine Frage zu einer Fleet.
- **Erinnerungen**: zurückgestellte Aufgaben und ausstehende Antworten, die wieder anstehen.
- **Morgendliche Zusammenfassung**: eine kurze Zusammenfassung deines Tages. Mehr dazu weiter unten.
- **Abendliche Zusammenfassung**: was heute erledigt wurde und was für morgen offen ist. Mehr dazu weiter unten.

Für jede Art gibt es Schalter für **Telefon** (die Handy-App oder Benachrichtigungen im Browser deines Handys), **Desktop** (die Desktop-App oder Benachrichtigungen im Browser deines Computers), **Telegram**, sobald es eingerichtet ist, und **E-Mail** auf einer gehosteten Machine oder einer im The Machine Network. Alle sind aktiviert, außer die Zusammenfassungen für Telegram. Die Einstellungen für Telefon und Desktop richten sich danach, wie dein bisheriger Schalter für **Push** eingestellt war.

In einer Spalte ohne eingerichtetes Gerät steht **Noch keine**. Ihre Schalter bleiben inaktiv, bis für mindestens ein Gerät Benachrichtigungen aktiviert sind. Unter der Tabelle steht bei jedem Gerät, ob es ein Handy oder ein Desktop ist.

Deine **Arbeitszeiten** findest du im selben Tab: Arbeitstage, Zeiten, zu denen Benachrichtigungen gesendet werden dürfen, wann Zurückgestelltes wieder ansteht, die Zeiten der Zusammenfassungen und deine Zeitzone. Mehr dazu unter [Arbeitszeiten](work-hours.md).

## Nur was nicht warten kann

Eine Push-Benachrichtigung, ein Signalton von Telegram oder eine E-Mail gibt es nur bei:

- einer Aufgabe, die heute fällig oder als dringend markiert ist;
- einer Antwort, auf die jemand wartet und die als Entwurf bereit zum Senden ist;
- einer Aufgabe, für die du dich anmelden musst;
- einer zurückgestellten Aufgabe, die zum ausgewählten Zeitpunkt wieder ansteht.

Auch die allererste Aufgabe erhält einmal eine Benachrichtigung, lautlos, wenn der erste Blick deiner Machine nichts für dich ergeben hat.

Alles andere erscheint unauffällig im Dashboard (und lautlos in Telegram) und wartet auf die morgendliche Zusammenfassung. An einem freien Tag macht sich nur bemerkbar, was dringend oder heute fällig ist. Pro Tag gibt es höchstens 8 Push-Benachrichtigungen. Wenn du das Dashboard 3 Tage lang nicht öffnest, erhältst du nur die morgendliche Zusammenfassung, bis du wieder da bist.

## Wann Benachrichtigungen kommen

Es wird geprüft, ob du das Dashboard tatsächlich verwendest, nicht nur, ob es geöffnet ist:

- Wenn du es gerade verwendest (es ist im Vordergrund und du hast in den letzten 10 Minuten geklickt, getippt oder gescrollt), gibt es keine Signale. Telegram-Nachrichten kommen lautlos an. Das Dashboard nur zu öffnen oder neu zu laden zählt nicht.
- Wenn du nicht da bist (das Dashboard ist im Hintergrund, geschlossen oder du warst 10 Minuten inaktiv), wird eine Minute nach deinem Weggehen eine Push-Benachrichtigung gesendet, sofern du nicht zurückgekommen bist und sie gesehen hast. Sie geht an dein Handy, deine Computer oder beides, je nach Zeile der jeweiligen Art.
- Wenn dich 15 Minuten später noch nichts erreicht hat und die Nachricht nicht warten kann, erhältst du dafür eine E-Mail, höchstens eine pro Stunde. Was du bereits gesehen oder bearbeitet hast, bleibt außen vor. Jede Aufgabe wird nur einmal aufgenommen, mit ihrem aktuellen Stand. An den meisten Tagen ist die morgendliche Zusammenfassung die einzige E-Mail.
- Als zugestellt gilt eine Benachrichtigung, wenn sie auf deinem Handy oder im Browser angezeigt wurde oder Telegram die Nachricht angenommen hat. Ein ausgeschaltetes, offline befindliches Handy oder eines mit deaktivierten Benachrichtigungen zählt nicht. Dasselbe gilt für Telegram, während du das Dashboard verwendest. Wird eine Benachrichtigung nur auf einem Computer angezeigt, erhältst du zu Dringendem oder heute Fälligem trotzdem eine E-Mail: Vielleicht bist du gerade nicht da.
- Hast du weder die Handy-App noch Browser-Benachrichtigungen noch Telegram, kommt zu allem oben eine E-Mail.
- Telegram ist nicht erreichbar: Die Push-Benachrichtigung wird trotzdem einmal gesendet und Telegram später automatisch erneut versucht.
- Gibt dir ein Teammitglied eine Aufgabe und deine Machine kann dich weder per Handy noch über Telegram erreichen, erhältst du eine E-Mail mit dem Titel und einem Link. Sie kommt nach 15 Minuten, wenn du die Aufgabe dann noch nicht gesehen hast. Deaktiviere **E-Mail** für **Ergebnisse und Fragen**, um das auszuschalten.
- Deine KI-Anmeldung läuft ab: Während deiner Arbeitszeiten kommt eine Benachrichtigung über die Kanäle, die du für **Ergebnisse und Fragen** ausgewählt hast. Die Push-Benachrichtigung erklärt, was pausiert wird. Wenn deine Machine eine Einrichtungsseite oder einen Dashboard-Link hat, enthält die E-Mail die Schaltfläche **Erneut anmelden**. Ist ein bekanntes Ablaufdatum für deine Claude-Anmeldung hinterlegt, kann die einmalige E-Mail bis zu 3 Tage früher kommen.
- Eine Quelle wird angehalten, bis du dich erneut anmeldest, oder ihr Zugriff wurde entzogen: Eine Stunde später kommt eine Benachrichtigung über dieselben Kanäle. Sie nennt den Zeitpunkt, seit dem nichts Neues mehr eingegangen ist. Drei Tage später folgt eine Erinnerung. Mehr dazu unter [Verbindungen](connections.md).
- Eine LinkedIn-Sequenz wird automatisch angehalten: Du erhältst eine Benachrichtigung, die die zugehörige Aufgabe öffnet, und drei Arbeitstage später eine Erinnerung. Mehr dazu unter [LinkedIn](linkedin.md).
- Sonstiges, das sich selbst abgeschaltet hat: LinkedIn-Verbindungen oder ältere Nachrichten, die seit mehr als zwei Tagen ungelesen sind, ein erlernter Skill, der sich selbst deaktiviert hat, oder ein Handy oder Mac, das drei Tage lang keine Nachrichten mehr abgerufen hat. Eine Benachrichtigung an einem Arbeitstag und drei Arbeitstage später eine Erinnerung.
- Eine Routine, deren letzter Tag vorbei ist, erscheint am nächsten Morgen als einzelne Zeile in der Zusammenfassung.

Wenn die Benachrichtigungen eines Handys von selbst aussetzen, bleibt das Handy unter **Einstellungen**, **Benachrichtigungen** in der Liste. Dort steht, seit wann sie ausbleiben und wie du sie wieder aktivierst.
- Außerhalb deiner Arbeitszeiten passiert nichts. Die morgendliche Zusammenfassung enthält die Information.
- Eine neue Aufgabe für die Arbeit an einem freien Tag wartet bis zur Uhrzeit deiner Zusammenfassung am nächsten Arbeitstag. Bei der Aufgabe steht, wann sie dich erreicht, zum Beispiel „Benachrichtigung Mo., 2. Nov. · 08:30“.

Fortschritte und Änderungen lösen keine Benachrichtigungen aus. Ein neueres Ergebnis für eine Aufgabe, die du noch nicht gesehen hast, wird ohne neue Benachrichtigung aktualisiert. Bei mehreren Benachrichtigungen kurz hintereinander gibt es nur ein Signal. Das App-Symbol zeigt, wie viele Aufgaben deine Aufmerksamkeit brauchen.

## Der Roboter hebt die Hand

Das wird gerade getestet und ist noch nicht für alle verfügbar. Wenn eine Aufgabe, die du angefordert hast, bereit ist oder auf eine Frage wartet, hebt der Desktop-Roboter lautlos die Hand statt eine Benachrichtigung zu senden. Daneben steht, was er herausgefunden hat oder welche Frage offen ist. Das gilt auch für etwas, das du nicht angefordert hast, wenn es nicht warten kann.

Auch Aufgaben, die warten können, melden sich vielleicht mit erhobener Hand, aber nur während deiner Arbeitszeiten. Aufgaben, bei denen nichts herausgekommen ist, bleiben als unauffällige Zeile in deiner Liste. Was du auf diesem Weg geöffnet hast, erscheint nicht noch einmal in der nächsten morgendlichen Zusammenfassung, es sei denn, es ist an diesem Tag fällig.

**Ansehen** öffnet [Chat](main-chat.md) mit der Antwort und dem nächsten Schritt. **Später** stellt die Aufgabe für zwei Stunden zurück. Wenn du nichts tust, senkt der Roboter die Hand und die Aufgabe bleibt in deiner Liste.

Das passiert nur auf dem Computer, an dem du gerade bist, während deiner Arbeitszeiten und nie während eines Sprachchats oder wenn du das Dashboard verwendest. Bei gesperrtem Bildschirm oder Vollbild, während du präsentierst oder wenn die App geschlossen ist, gilt der übliche Ablauf. Das gilt auch für Aufgaben, deren Text in Benachrichtigungen nicht angezeigt werden darf.

Höchstens drei pro Tag, danach kommen wieder normale Benachrichtigungen. Ignorierst du drei hintereinander, hebt der Roboter eine Woche lang nicht mehr die Hand.

## Schaltflächen für Benachrichtigungen

Jede Benachrichtigung hat Schaltflächen für den nächsten Schritt. In der Handy-App:

- Neue Aufgabe: **Ausführen**, **Zurückstellen**, **Erledigt**.
- Entwurf bereit: **Entwurf öffnen**, **Zurückstellen**, **Erledigt**.
- Ergebnis bereit: **Öffnen**, **Erledigt**, **Zurückstellen**.
- Deine Antwort oder Anmeldung ist erforderlich, oder etwas hängt fest: **Antworten**, **Öffnen** oder **Anmelden**, dann **Zurückstellen** und **Erledigt**.
- Erinnerung: **Erledigt**, **Zurückstellen**, **Öffnen**.
- Jemand hat noch nicht geantwortet: **Zum Erinnern schreiben**, **Zurückstellen**, **Erledigt**. Auf dem iPhone heißt die erste Schaltfläche **Ausführen**.
- Morgendliche Zusammenfassung: Tippe darauf, um sie zu öffnen.

Im Browser und in Telegram werden jeweils zwei dieser Schaltflächen angezeigt. Bei Fleet-Fragen gibt es weiterhin **Antworten** und **Ablehnen**.

Über eine Benachrichtigung wird nichts gesendet, bezahlt oder eingereicht. Ein Entwurf wird immer zuerst geöffnet, damit du ihn vor dem Senden sehen kannst. **Entwurf öffnen** zeigt die Aufgabe in deiner Liste mit dem vollständigen Entwurf. **Ausführen** startet nur die Arbeit an einer neuen Aufgabe, und **Zum Erinnern schreiben** erstellt nur einen Entwurf.

In der Handy-App musst du dein Handy erst entsperren, bevor du **Zurückstellen** oder **Erledigt** auswählst. Im Browser öffnen die Schaltflächen das Dashboard, wo die Aktion ausgeführt wird. **Zurückstellen** lässt die Aufgabe in zwei Stunden wieder auftauchen, bei einer Erinnerung am nächsten Morgen.

E-Mails enthalten Links zum Öffnen (und zum Zurückstellen, wenn etwas noch aussteht). Sie öffnen nur das Dashboard.

Wenn du auf eine Benachrichtigung oder in einer E-Mail oder auf Telegram auf **Öffnen** tippst, wird die Aufgabe hervorgehoben in deiner Liste angezeigt, egal wo sie gerade steht: **Gerade erledigt**, **Erledigt**, **Kommt später zurück** oder in einer anderen Ansicht. Der Chat wird nie geöffnet. Wenn die Seite noch nicht aktualisiert war, folgt sie der Aufgabe, sobald sie es ist. Eine Benachrichtigung zu etwas anderem öffnet das entsprechende Element: eine fertige Seite, eine Routine oder eine Verbindung, bei der du dich erneut anmelden musst.

## Die morgendliche Zusammenfassung

Sie kommt an Arbeitstagen zur eingestellten Zeit für **Morgendliche Zusammenfassung**, sofern es etwas zu berichten gibt. Liegt diese Zeit vor **Zurückgestelltes kommt zurück um**, wartet die Zusammenfassung bis 5 Minuten danach, damit die Aufgaben enthalten sind, die an diesem Morgen wieder anstehen. Mit **Vorschau** kannst du sie dir ansehen, ohne sie zu senden.

Wenn sie dich nirgends erreichen kann, zum Beispiel weil dein Computer noch nicht wieder online ist, wird alle 5 Minuten erneut versucht, sie zuzustellen. Das geht bis zu 3 Stunden lang und nur innerhalb deiner Arbeitszeiten. Für die abendliche Zusammenfassung gilt dasselbe.

Standardmäßig kommt sie als Push-Benachrichtigung und per E-Mail. Sie ist so kurz, dass du sie auf einen Blick lesen kannst:

- eine Begrüßung mit dem Wichtigsten für heute, zum Beispiel „Guten Morgen, Sam. 2 Antworten können gesendet werden“ oder, bei einer Aufgabe, „Guten Morgen, Sam. Bereit für deine Freigabe: Bestellformular senden“. Als bereit zählen nur Aufgaben mit einem Entwurf oder einem Ergebnis, das du freigeben musst. Aufgaben, bei denen erst deine Antwort nötig ist, zählen nicht dazu;
- die Aufgaben, die in der Begrüßung gezählt werden, jeweils mit einem Link zum Öffnen, und die Aufgaben, die heute fällig sind. Andernfalls werden höchstens drei Aufgaben angezeigt;
- bis zu fünf Aufgaben, die du selbst hinzugefügt hast und die noch auf dich warten, unabhängig davon, was in der Begrüßung gezählt wird;
- wie viele weitere Aufgaben warten können und wie lange du in deinem Tempo dafür brauchst, zum Beispiel „12 weitere können warten, etwa 5 Min. zum Erledigen.“ Aufgaben, die auf deine Antwort warten, sind bei dieser Zeit nicht eingerechnet. Eine heute fällige Aufgabe, die bis später zurückgestellt wurde, oder an der The Machine noch arbeitet, zählt erst, wenn sie auf dich wartet. Die Anzahl entspricht den Aufgaben, die in deiner Liste auf dich warten.
- deine Termine in einer Zeile.

**Öffnen** zeigt die Aufgabe hervorgehoben in deiner Liste, auch wenn sie erledigt oder zurückgestellt ist. Bei einem Versprechen wird die zugehörige Aufgabe geöffnet oder, wenn es noch keine gibt, die eigene Seite des Versprechens.

Die Push-Benachrichtigung enthält dasselbe, aber ohne Links. Tippe darauf oder auf den Link am Ende der E-Mail, um die Zusammenfassung unter **Aufgaben** erneut zu lesen. In Telegram enthält sie eine Begrüßung und eine Schlusszeile. **Öffnen** darunter bewirkt dasselbe.

### Als Geschichte

Das wird gerade getestet und ist noch nicht für alle verfügbar. Wenn unter **Einstellungen** > **Benachrichtigungen** bei **Morgendliche Zusammenfassung** die Option **Als Geschichte schreiben** aktiviert ist, beginnt die Zusammenfassung, die du unter **Aufgaben** öffnest, mit einer kurzen Geschichte über deinen Tag: den ein oder zwei wichtigsten Dingen und warum sie wichtig sind, was sich seit deinem letzten Arbeitstag getan hat und was ansteht. Jeder erwähnte Punkt ist ein Link.

Es wird nicht alles erwähnt. Darunter steht wie gewohnt die Aufgabenliste. An den Benachrichtigungen und E-Mails ändert sich nichts.

**Arbeit** und **Privat** haben jeweils einen eigenen Abschnitt, der nur die dazugehörigen Aufgaben enthält. So ist in **Arbeit kopieren** nie etwas aus **Privat** enthalten. Wenn der Filter **Arbeit** oder **Privat** aktiviert ist, siehst und kopierst du nur diesen Abschnitt.

Mit **Anhören** wird die Zusammenfassung mit der Stimme deines Geräts vorgelesen. Dafür wird nichts irgendwohin gesendet. Mit **Stoppen** beendest du die Wiedergabe. Auf Geräten, die keine Stimme für deine Sprache haben, wird die Schaltfläche nicht angezeigt.

Deine Machine prüft jeden Satz anhand der Aufgaben und Meetings, auf die er sich bezieht, und lässt weg, was sich nicht belegen lässt. Wenn danach zu wenig übrig bleibt oder die Geschichte nicht rechtzeitig fertig wird, erhältst du die Zusammenfassung ohne Geschichte. Das gilt auch an Tagen, an denen es nur eine Sache zu berichten gibt, und wenn [Vorsichtig](security-levels.md) oder **Text in Benachrichtigungen** Aufgabentexte ausblendet.

## Die abendliche Zusammenfassung

Sie kommt an Arbeitstagen einmal zur dafür unter **Arbeitszeiten** festgelegten Zeit, standardmäßig 15 Minuten vor **Bis**, über die oben in der Zeile ausgewählten Kanäle. Sie kommt nur an einem Tag, an dem du da warst: Du hast das Dashboard verwendet oder dort, in Telegram, im Chat oder per Sprachbefehl eine Entscheidung zu einer Aufgabe getroffen. An einem Tag ohne erledigte Aufgaben oder stattgefundene Termine kommt keine Zusammenfassung.

Sie beginnt mit einer Tagesbilanz, zum Beispiel „Guten Abend, Sam. Heute 4 Aufgaben erledigt“, gefolgt von einem Bereich für **Arbeit** und einem für **Privat**. Bereiche ohne Einträge werden ausgelassen. Eine Meldung über deine Machine selbst erscheint in keinem der beiden Bereiche. Jeder Bereich enthält:

- **Heute erledigt**: bis zu drei Aufgaben, die du oder deine Machine abgeschlossen habt, danach „+12 weitere“ und die heutigen Termine, zum Beispiel „+3 Termine: Preisgespräch und 2 weitere“;
- **Offen für morgen** (am Freitag für deinen nächsten Arbeitstag): die ersten Termine und alles, was fällig ist.

Am Ende steht, wie viele Aufgaben noch deine Aufmerksamkeit brauchen. Tippe auf die Push-Benachrichtigung oder auf den Link am Ende der E-Mail, um sie erneut zu lesen. Dort findest du **Arbeit kopieren** und **Privat kopieren**. Um sie nicht mehr zu erhalten, deaktiviere die entsprechende Zeile.

## Datenschutz

Push-Benachrichtigungen werden direkt von deiner Machine an dein Gerät gesendet und dafür verschlüsselt. E-Mails laufen über den Mailserver von The Machine und deinen E-Mail-Anbieter. Wenn [Sorgfältig](security-levels.md) Aufgabentexte in Benachrichtigungen ausblendet, enthalten E-Mails nur die Anzahlen. Deaktiviere **E-Mail** für eine Art, wenn du sie nicht per E-Mail erhalten möchtest.

Aktiviere Push für ein Gerät unter **Dieses Gerät** oder lies [App installieren](phone-app.md). Die [Handy-App](mobile-app.md) erhält eine einfache Benachrichtigung über Apple oder Google und fragt dann deine Machine nach dem Titel und dem nächsten Schritt.
