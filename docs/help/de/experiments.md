---
title: Experimente
area: cards
summary: Teste, wodurch du in KI-Antworten häufiger genannt wirst. The Machine findet die Themen und schreibt die Seiten. Du startest jeden Test und erfährst ehrlich, was dabei herauskommt.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
translated: c2e117f1fb039430
---
Ein Ziel kann Experimente durchführen: kleine Tests, die zeigen, was es voranbringt. Bisher funktioniert das für eine Art von Ziel: häufiger in Antworten von KI-Assistentinnen wie ChatGPT genannt zu werden, wenn [Rankshift](rankshift.md) oder [Trakkr](trakkr.md) verbunden ist.

Experimente werden zunächst mit einigen Machines ausprobiert. Deshalb sind sie bei dir vielleicht noch nicht verfügbar.

## Aktivieren

Öffne unter „**Lernen**“ den Bereich „**Was ich gelernt habe**“. Tippe unter „**Ziele**“ bei einem Ziel auf „**Bearbeiten**“, aktiviere „**Experimente starten**“ und speichere die Änderungen. Unter „**KI, die sie nutzen kann**“ legst du fest, wie viel sie dein KI-Modell pro Woche nutzen darf: „**Ein wenig**“, „**Normal**“ oder „**Viel**“.

Etwa einmal pro Woche prüft The Machine deine Zahlen auf Themen, bei denen Konkurrenten genannt werden, du selbst aber kaum. Wenn ein Test sinnvoll ist, erscheint eine Aufgabe mit den Seiten, die sie geschrieben hat. Diese basieren ausschließlich auf den Inhalten deiner Website.

## Einen Test starten

Die Aufgabe zeigt den gesamten Test: was geändert würde, was The Machine herausgefunden hat und wie der Erfolg bewertet wird. Welche Themen eine Seite bekommen, wird ausgelost. Die anderen bleiben unverändert und dienen zum Vergleich.

1. Öffne jede Seite, drücke **Kopieren** und füge sie auf deiner Website ein. Überschriften und fett formatierter Text werden übernommen.
2. Drücke **Ist online**. Damit beginnt nur die Messung. The Machine veröffentlicht die Seiten nicht für dich.

## Wenn deine Website auf GitHub liegt

Wenn GitHub verbunden ist und Claude auf deinem eigenen Linux-Rechner als KI eingerichtet ist, fragt **Bearbeiten** beim Ziel auch nach dem **GitHub-Repository der Website**. Bei neuen Tests wird die Änderung dann für den Code deiner Website vorbereitet und kann zusammengeführt werden.

Geändert werden können nur Seitendateien wie Texte, Styles und Vorlagen, niemals Pakete, Skripte oder Einstellungen. Dateien mit Schlüsseln werden nicht gelesen.

Unter **Code für** in der Aufgabe wird jede Zeile angezeigt. **Zusammenführen und starten** erstellt einen Pull Request mit genau diesem Code und führt ihn zusammen, sobald alle Prüfungen bestanden sind, sofern dein Repository das zulässt. Ist eine Überprüfung nötig, wartet der Pull Request darauf. Verwendet dein Repository eine Merge-Warteschlange, musst du den Pull Request selbst zusammenführen. Schlägt eine Prüfung fehl, wird nichts zusammengeführt und eine Aufgabe erklärt warum.

Der Code wird auf die neueste Version deiner Website aufgesetzt. Wurde eine der gleichen Dateien seitdem geändert, umbenannt oder gelöscht, wird nichts zusammengeführt und ein neuer Vorschlag erstellt. Im seltenen Fall, dass das genau während des Zusammenführens passiert, informiert dich eine Aufgabe darüber und es wird nichts gemessen.

Durch das Zusammenführen wird die Änderung auch veröffentlicht, wenn dein Repository das so handhabt. Die Messung beginnt, sobald GitHub meldet, dass deine Website aktualisiert wurde, oder wenn du **Ist online** drückst.

## Einen Test beiseitelegen

**Anderes vorschlagen** legt den Test beiseite und schlägt einen anderen vor. **Nicht nötig** legt ihn endgültig beiseite: Derselbe Test kommt erst wieder, wenn sich das Ziel oder die Zahlen deutlich ändern. Vorschläge, die du nicht bearbeitest, verschwinden nach zwei Wochen.

Jeder gestartete Test erscheint in [Aktivität](activity.md) und löst eine Benachrichtigung aus. So würdest du mitbekommen, wenn du einen Test nicht selbst gestartet hast.

## Ergebnisse

Nach sechs Wochen erscheint eine Aufgabe mit dem Ergebnis: Der Test hat funktioniert, nichts gebracht oder das Ergebnis ist unklar. Die ersten zwei Wochen zählen nicht, denn die Seite muss erst gefunden werden. Der Test endet früher, wenn die Zahlen für Themen mit einer neuen Seite deutlich sinken. **Was ich gelernt habe** beim Ziel speichert alle Ergebnisse. Der nächste Vorschlag baut darauf auf.

Bei wenigen Themen kann The Machine einen kleineren Test vorschlagen. Dabei lässt sich feststellen, ob deine Themen stärker gestiegen sind als die anderen, aber nicht, ob die Seiten dafür verantwortlich waren.

## Wenn es keinen Test gibt

Beim Ziel steht der Grund: Keine verbundene Quelle erfasst die Zahlen, es gibt zu wenig Verlauf, du erfasst zu wenige Fragen oder The Machine kennt die Website deiner Marke nicht. Füge dann die Adresse beim Ziel hinzu. Bei zu wenigen Fragen zeigt **Fragen, die zuerst erfasst werden sollen**, welche Fragen du in Rankshift oder Trakkr hinzufügen kannst.

## Pausieren oder stoppen

Mit **Pausieren** beim Ziel starten keine neuen Tests, laufende Tests werden aber weiterhin gemessen. **Stoppen** beendet einen einzelnen Test. Wird genau in diesem Moment eine Änderung zusammengeführt, informiert The Machine dich darüber, denn der Test lässt sich dann nicht mehr stoppen. Deaktiviere **Experimente starten** unter **Bearbeiten**, um alle Tests zu beenden. So schaltest du Experimente auch bei einem Ziel aus, bei dem noch nichts laufen kann: Dort gibt es nichts zu pausieren.

## Was nicht möglich ist

Ein Experiment kann nichts versenden oder ausgeben. Es führt nur den Code zusammen, den du genehmigt hast. Keine andere KI und kein anderer Agent kann über The Machine einen Test starten. Auf deinem eigenen Computer gibt es eine Einschränkung: Eine normale [Ausführen](do-it.md)-Aufgabe oder eine Übergabe an einen Coding-Agenten wird in deinem Namen ausgeführt. Deshalb könnte sie den Test für dich starten, genauso wie sie bereits deine Dateien ändern könnte. Genau dafür gibt es die Benachrichtigung.
