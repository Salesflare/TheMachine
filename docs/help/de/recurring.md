---
title: Wiederkehrende Aufgaben
area: cards
summary: Aufgaben, die regelmäßig wiederkommen, zum Beispiel die Lohnabrechnung am ersten Montag im Monat. Immer nur eine Aufgabe ist offen.
covers: recurring
code: machine/todos/recurring.py, machine/app/recurring.py, dashboard/todos-repeat.js, dashboard/todos-repeat-pick.js
order: 9
keywords: repeat, recurring, every week, every month, workday, business day, routine
translated: 430e3aaeaf04fea6
---
## Aufgabe erstellen

Wähle unter **Neue Aufgabe** **Wiederholt sich** und einen Rhythmus aus: **Täglich**, **Werktags**, wöchentlich, monatlich an einem Datum oder Wochentag wie dem ersten Montag oder jährlich. Mit **Eigene…** kannst du den Rhythmus in deinen eigenen Worten und deiner Sprache angeben, zum Beispiel alle 2 Wochen oder jeden letzten Freitag.

Oder sag einfach „jeden ersten Montag im Monat die Lohnabrechnung machen“ unter „Neue Aufgabe“ oder in „Talk“, dann wird eine wiederkehrende Aufgabe erstellt.

„Jeden Monat den 31.“ bleibt beim 31. In Monaten ohne 31. gilt der letzte Tag des Monats.

Auch Arbeitstage werden berücksichtigt: „Rechnungen jeden zweiten Arbeitstag im Monat verschicken“ oder „Bücher am letzten Arbeitstag des Monats abschließen“. Arbeitstage sind Montag bis Freitag, ohne die gesetzlichen Feiertage deines Landes.

Wenn die Formulierung nicht eindeutig ist, etwa bei „jeden 2. Werktag“ (dem 2. des Monats oder jeden zweiten Tag?), behält die Aufgabe deine Formulierung bei und wird nicht wiederholt. Wähle **Wiederholt sich**, um den Rhythmus festzulegen.

Für eine bestehende Aufgabe wählst du unter **…** die Option **Wiederholen…** oder schreibst im Chat der Aufgabe: „Das muss ich jede Woche machen“. Wenn The Machine die Arbeit jedes Mal erledigt, wird stattdessen eine [Routine](routines.md) erstellt.

## So funktioniert die Wiederholung

Bei der Aufgabe steht eine kurze Angabe wie „Wiederholt sich wöchentlich am Montag“ oder einfach „Wöchentlich“ neben dem Fälligkeitstag. Unter **Details** findest du den vollständigen Rhythmus. Es ist immer nur eine Aufgabe offen: Die nächste erscheint am Fälligkeitstag, sobald diese erledigt oder nicht nötig ist.

Eine verpasste Aufgabe wird nicht mehrfach angehäuft. Sie bleibt offen und zeigt, wie viele Termine verpasst wurden. Wenn du sie erledigst, erscheint die nächste Aufgabe am nächsten Termin ab heute.

Wenn du den Termin verschiebst, betrifft das nur diese Aufgabe. Der Rhythmus bleibt gleich.

Schon vor dem Fälligkeitstag erledigt? Das zählt für den aktuellen Termin. Der nächste Termin bleibt trotzdem bestehen.

Jede Aufgabe wird wie jede andere vorbereitet und berücksichtigt, wie die letzte gelaufen ist.

Auch die Vorgehensweise bleibt gespeichert: die erarbeiteten Schritte und deine Korrekturen. So muss die nächste Aufgabe nicht von vorn beginnen. Im Chat steht **Gespeichert, wie das nächstes Mal geht**, daneben findest du **Bearbeiten** und **Rückgängig**. Die Aufgabe verschickt niemals selbst etwas.

## Ändern oder beenden

Im Chat kannst du auch ein Enddatum angeben, zum Beispiel: „bis zum 15.“. Tippe in der Aufgabe auf die Zeile „Wiederholt sich“, um einen anderen Rhythmus auszuwählen, **Diese überspringen** (dadurch wird diese Aufgabe geschlossen und die nächste erscheint am vorgesehenen Termin) oder **Nicht mehr wiederholen**. Auch „Nicht mehr wiederholen“ im Chat funktioniert. Wenn du die Wiederholung beendest, bleibt die offene Aufgabe bestehen. Nur die nächsten Aufgaben erscheinen nicht mehr.

## Vorschläge

Wenn deine Machine mitbekommt, dass du etwas regelmäßig selbst machst oder dieselbe Aufgabe regelmäßig erledigt wird, fragt sie einmal: **Eine wiederkehrende Aufgabe daraus machen?** **Wiederkehrend machen** oder **Nein danke**.

Sie fragt nur bei Aufgaben nach, die du vergessen und später abhaken könntest, etwa **Die Reinigungskraft bezahlen**. Eine Gewohnheit, der Arbeitsweg, ein Termin oder ein Kurs zählen nicht dazu. Ebenso wenig die Bedingungen eines Vertrags, eine automatisch wiederkehrende Abbuchung oder ein Abo oder etwas, das jemand anderes erledigt. Sie richtet nie selbst eine Wiederholung ein, und es wird nichts automatisch verschickt.
