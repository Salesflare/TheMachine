---
title: Benachrichtigungen
area: settings
summary: Was dich wo und wann erreicht: Nur was nicht warten kann, löst einen Hinweis aus. Alles andere steht in einer morgendlichen Zusammenfassung.
covers: settings:notify
code: notify.py, dashboard.html, assistant.py, sw.js
order: 2
keywords: alerts, notify, ping, buzz, quiet, too many, push, sound, interrupt
translated: 74dfa8bfec3d411e
---
Weniger Benachrichtigungen oder andere? Wähle unter **Einstellungen** > **Benachrichtigungen** aus, wo dich welche Art erreicht:

- **Neue Aufgaben**: nur was nicht warten kann, zum Beispiel etwas, das heute fällig oder dringend ist.
- **Ergebnisse und Fragen**: eine Antwort, die zum Senden bereit ist, eine Anmeldung, die für eine Aufgabe nötig ist, oder eine Frage zu einer Fleet.
- **Erinnerungen**: zurückgestellte Aufgaben und Antworten, auf die du wartest und die wieder anstehen.
- **Morgendliche Zusammenfassung**: eine kurze Zusammenfassung deines Tages. Mehr dazu weiter unten.
- **Abendliche Zusammenfassung**: was du heute erledigt hast und was morgen noch offen ist. Mehr dazu weiter unten.

Für jede Art gibt es einen Schalter für **Telefon** (die Handy-App oder Benachrichtigungen im Browser deines Handys), **Desktop** (die Desktop-App oder Benachrichtigungen im Browser deines Computers), **Telegram**, sobald es eingerichtet ist, und **E-Mail** auf einer gehosteten Machine oder einer Machine im The Machine Network. Alles ist eingeschaltet, außer den Zusammenfassungen auf Telegram. Für Telefon und Desktop gilt anfangs dieselbe Einstellung wie für deinen bisherigen **Push**-Schalter.

In einer Spalte ohne Gerät steht **Noch keine**. Ihre Schalter bleiben inaktiv, bis ein Gerät Benachrichtigungen aktiviert hat. Unter der Tabelle steht bei jedem Gerät, ob es ein Handy oder ein Desktop ist.

Deine **Arbeitszeiten** findest du im selben Tab: Arbeitstage, wann Benachrichtigungen gesendet werden dürfen, wann zurückgestellte Aufgaben wieder anstehen, die Zeiten für Zusammenfassungen und deine Zeitzone. Mehr dazu unter [Arbeitszeiten](work-hours.md).

## Nur was nicht warten kann

Ein Push, ein Signalton von Telegram oder eine E-Mail kommt nur bei:

- einer Aufgabe, die heute fällig oder als dringend markiert ist;
- einer Antwort, auf die jemand wartet und die als Entwurf zum Senden bereit ist;
- einer Aufgabe, bei der du dich anmelden musst;
- einer zurückgestellten Aufgabe, die zum von dir gewählten Zeitpunkt wieder ansteht.

Alles andere erscheint still auf dem Dashboard und ohne Ton in Telegram und wartet auf die morgendliche Zusammenfassung. An einem freien Tag gibt es nur bei Dringendem oder heute Fälligem einen Hinweis. Höchstens 8 Pushs am Tag. Wenn du das Dashboard 3 Tage lang nicht öffnest, kommt nur die morgendliche Zusammenfassung, bis du wieder da bist.

## Wann Benachrichtigungen gesendet werden

Es wird geprüft, ob du das Dashboard tatsächlich nutzt, nicht nur, ob es geöffnet ist:

- Du nutzt es (es ist im Vordergrund und du hast in den letzten 10 Minuten geklickt, getippt oder gescrollt): Es gibt keinen Signalton. Telegram kommt ohne Ton an. Es zählt nicht, wenn du das Dashboard nur öffnest oder neu lädst.
- Du bist nicht da (das Dashboard läuft im Hintergrund, ist geschlossen oder war 10 Minuten inaktiv): Eine Minute, nachdem du gegangen bist, wird ein Push gesendet, sofern du nicht zurückgekommen bist und ihn gesehen hast. Er geht an deine Handys, deine Computer oder beide, je nachdem, was in der Zeile für diese Art steht.
- Du hast 15 Minuten später noch nichts davon erhalten und es kann nicht warten: Du bekommst eine E-Mail dazu, höchstens eine pro Stunde. Was du bereits gesehen oder erledigt hast, wird ausgelassen. Jede Aufgabe erscheint nur einmal und mit ihrem aktuellen Stand. An den meisten Tagen ist die morgendliche Zusammenfassung die einzige E-Mail.
- Als erhalten gilt eine Benachrichtigung, wenn sie auf deinem Handy oder im Browser angezeigt wurde oder Telegram die Nachricht angenommen hat. Ein ausgeschaltetes, offline befindliches Handy oder ein Handy mit deaktivierten Benachrichtigungen zählt nicht. Dasselbe gilt für Telegram, während du das Dashboard nutzt. Wird etwas nur auf einem Computer angezeigt, wird Dringendes oder heute Fälliges trotzdem per E-Mail gesendet: Vielleicht bist du gerade nicht da.
- Hast du keine Handy-App, keine Browserbenachrichtigungen und kein Telegram? Dann kommt zu allem oben eine E-Mail.
- Telegram ist nicht erreichbar: Der Push wird trotzdem einmal gesendet. Telegram wird automatisch erneut versucht.
- Ein Teammitglied weist dir eine Aufgabe zu und deine Machine kann dich weder per Handy noch per Telegram erreichen: Nach 15 Minuten bekommst du eine E-Mail mit dem Titel der Aufgabe und einem Link, falls du sie noch nicht gesehen hast. Mit **E-Mail** für **Ergebnisse und Fragen** kannst du das ausschalten.
- Deine KI-Anmeldung läuft ab: Während deiner Arbeitszeiten erhältst du eine Benachrichtigung über die Kanäle, die du für **Ergebnisse und Fragen** ausgewählt hast. Der Push erklärt, was pausiert wird. Wenn deine Machine eine Einrichtungsseite oder einen Dashboard-Link hat, enthält die E-Mail die Schaltfläche **Erneut anmelden**. Wenn das bekannte Ablaufdatum deiner Claude-Anmeldung bevorsteht, kann die eine E-Mail bis zu 3 Tage früher kommen.
- Außerhalb deiner Arbeitszeiten: keine Benachrichtigungen. Die morgendliche Zusammenfassung enthält die Informationen.
- Eine neue Aufgabe für die Arbeit an einem freien Tag wartet bis zur Zeit deiner Zusammenfassung am nächsten Arbeitstag. Bei der Aufgabe steht, wann sie dich erreicht, zum Beispiel: „Benachrichtigung Mo., 2. Nov. · 08:30“.

Fortschritte und Änderungen lösen keine Benachrichtigungen aus. Gibt es ein neueres Ergebnis für eine Aufgabe, die du noch nicht gesehen hast, wird es aktualisiert, ohne eine neue Benachrichtigung zu senden. Mehrere Hinweise auf einmal lösen nur einen Signalton aus. Das App-Symbol zeigt, wie viele Aufgaben deine Aufmerksamkeit brauchen.

## Schaltflächen in Benachrichtigungen

Jede Benachrichtigung hat Schaltflächen für den nächsten Schritt. In der Handy-App:

- Neue Aufgabe: Ausführen, Zurückstellen, Als erledigt markieren.
- Entwurf bereit: Entwurf öffnen, Zurückstellen, Als erledigt markieren.
- Ergebnis bereit: Öffnen, Als erledigt markieren, Zurückstellen.
- Deine Antwort oder Anmeldung wird gebraucht oder etwas hängt fest: Antworten, Öffnen oder Anmelden, danach Zurückstellen und Als erledigt markieren.
- Erinnerung: Als erledigt markieren, Zurückstellen, Öffnen.
- Jemand hat noch nicht geantwortet: Nachfassnachricht schreiben, Zurückstellen, Als erledigt markieren. Auf dem iPhone heißt die erste Schaltfläche „Ausführen“.
- Morgendliche Zusammenfassung: Tippe darauf, um sie zu öffnen.

Im Browser und auf Telegram werden jeweils zwei Schaltflächen angezeigt. Bei Fragen zu einer Fleet gibt es weiterhin die Optionen „Antworten“ und „Ablehnen“.

Über eine Benachrichtigung wird nichts gesendet, bezahlt oder abgeschickt. Ein Entwurf wird immer zuerst geöffnet, damit du ihn vor dem Senden sehen kannst. „Entwurf öffnen“ zeigt die Aufgabe mit dem vollständigen Entwurf in deiner Liste. „Ausführen“ startet nur die Arbeit an einer neuen Aufgabe. „Nachfassnachricht schreiben“ erstellt nur einen Entwurf.

In der Handy-App musst du dein Gerät zuerst entsperren, um „Zurückstellen“ oder „Als erledigt markieren“ auszuwählen. Im Browser öffnen die Schaltflächen das Dashboard, wo die Aktion ausgeführt wird. Mit „Zurückstellen“ steht die Aufgabe in zwei Stunden wieder an oder, bei einer Erinnerung, morgen früh.

E-Mails enthalten Links zum Öffnen und bei Aufgaben, die warten, auch zum Zurückstellen. Die Links öffnen nur das Dashboard.

Wenn du auf eine Benachrichtigung oder in einer E-Mail oder auf Telegram auf „Öffnen“ tippst, wird die Aufgabe in deiner Liste hervorgehoben, egal wo sie sich gerade befindet: **Gerade erledigt**, **Erledigt**, **Kommt später zurück** oder eine andere Ansicht. Der Chat wird nie geöffnet. Falls die Seite noch nicht auf dem neuesten Stand war, folgt sie der Aufgabe, sobald die Aktualisierung da ist.

## Die morgendliche Zusammenfassung

Sie kommt an Arbeitstagen zur Zeit deiner **Morgendliche Zusammenfassung**, sofern es etwas zu berichten gibt. Liegt diese Zeit vor **Zurückgestelltes kommt um**, wartet sie bis 5 Minuten danach. So sind die Aufgaben enthalten, die an diesem Morgen wieder anstehen. Mit **Vorschau** kannst du sie ansehen, ohne sie zu senden.

Wenn dich kein Gerät erreichen kann, zum Beispiel weil dein Computer noch nicht wieder online ist, wird es bis zu 3 Stunden lang alle 5 Minuten erneut versucht, innerhalb deiner Arbeitszeiten. Bei der abendlichen Zusammenfassung ist es genauso.

Standardmäßig kommt sie als Push und E-Mail und ist so kurz, dass du sie auf einen Blick lesen kannst:

- eine Begrüßung mit dem Wichtigsten für heute, zum Beispiel „Guten Morgen Sam, 2 Antworten können gesendet werden“ oder, wenn es nur um eine Aufgabe geht, „Guten Morgen Sam, wartet auf dein OK: Bestellformular senden“. Als bereit zählen nur Aufgaben mit einem Entwurf oder Ergebnis, das du freigeben musst. Eine Aufgabe, bei der zuerst deine Antwort gebraucht wird, zählt nicht dazu;
- die Aufgaben, die in der Begrüßung gezählt werden, jeweils mit einem Link zum Öffnen, sowie alles, was heute fällig ist. Andernfalls höchstens drei Aufgaben;
- bis zu fünf Aufgaben, die du selbst hinzugefügt hast und bei denen du am Zug bist, unabhängig davon, was in der Begrüßung gezählt wird;
- wie viele weitere Aufgaben warten können und wie lange du bei deinem Tempo dafür brauchst, zum Beispiel „12 weitere können warten, dauert etwa 5 Min.“ Aufgaben, bei denen deine Antwort fehlt, zählen nicht zu dieser Zeit. Eine heute fällige Aufgabe, die bis später zurückgestellt ist, oder eine, an der The Machine noch arbeitet, wird erst gezählt, wenn du am Zug bist. Die Anzahl entspricht den Aufgaben, die in deiner Liste warten;
- deine Besprechungen in einer Zeile.

„Öffnen“ zeigt die Aufgabe hervorgehoben in deiner Liste, auch wenn sie erledigt oder zurückgestellt ist. Ein Versprechen öffnet die zugehörige Aufgabe oder, falls es noch keine gibt, die Seite des Versprechens.

Der Push enthält dieselben Informationen, aber ohne Links. Tippe darauf oder auf den Link am Ende der E-Mail, um die Zusammenfassung unter **Aufgaben** erneut zu lesen.

## Die abendliche Zusammenfassung

Sie kommt an Arbeitstagen einmal zur dafür festgelegten Zeit unter **Arbeitszeiten**, standardmäßig 15 Minuten vor **Bis**, über die oben in der entsprechenden Zeile ausgewählten Kanäle. Sie kommt nur an Tagen, an denen du da warst: Du hast das Dashboard genutzt oder dort, in Telegram, im Chat oder per Sprache eine Aufgabe bearbeitet. An einem Tag, an dem du keine Aufgabe erledigt und keine Besprechung abgehalten hast, kommt keine Zusammenfassung.

Sie beginnt mit einer Zahl für den Tag, zum Beispiel „Guten Abend Sam, heute 4 Aufgaben erledigt“. Danach folgen die Bereiche **Arbeit** und **Privat**. Ein leerer Bereich wird ausgelassen. Eine Meldung zu deiner Machine gehört zu keinem der beiden Bereiche. Jeder Bereich enthält:

- **Heute erledigt**: bis zu drei Aufgaben, die du oder deine Machine abgeschlossen haben, gefolgt von „+12 weitere“ und den Besprechungen des Tages, zum Beispiel „+3 Besprechungen: Preisgespräch und 2 weitere“;
- **Offen für morgen** (am Freitag für deinen nächsten Arbeitstag): die ersten Besprechungen und alles, was fällig ist.

Am Ende steht, wie viele Aufgaben noch deine Aufmerksamkeit brauchen. Tippe auf den Push oder auf den Link am Ende der E-Mail, um die Zusammenfassung erneut zu lesen und **Arbeit kopieren** oder **Privat kopieren** auszuwählen. Schalte zum Beenden die entsprechende Zeile aus.

## Datenschutz

Push-Benachrichtigungen werden verschlüsselt direkt von deiner Machine an dein Gerät gesendet. E-Mails werden über den Mailserver von The Machine und deinen E-Mail-Anbieter verschickt. Wenn [Vorsichtig](security-levels.md) Aufgabentext in Benachrichtigungen ausblendet, enthalten E-Mails nur Zahlen. Schalte **E-Mail** für eine Art aus, wenn du dazu keine E-Mails erhalten möchtest.

Aktiviere Push-Benachrichtigungen für ein Gerät unter **Dieses Gerät** oder lies [App installieren](phone-app.md). Die [Handy-App](mobile-app.md) sendet eine einfache Textzeile über Apple oder Google und fragt deine Machine anschließend nach dem Titel und dem nächsten Schritt.
