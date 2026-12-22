---
title: Experimente
area: cards
summary: Teste, wodurch du in Antworten von KI-Assistentinnen häufiger genannt wirst. The Machine findet die Themen und schreibt die Seiten. Du startest jeden Test und erfährst ehrlich, was dabei herausgekommen ist.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 93c57416947f94d6
---
Mit einem Ziel lassen sich Experimente durchführen: kleine Tests, die zeigen, was das Ziel voranbringt. Aktuell gibt es das für eine Art von Ziel: in Antworten von KI-Assistentinnen wie ChatGPT häufiger genannt zu werden, wenn [Rankshift](rankshift.md) oder [Trakkr](trakkr.md) verbunden ist.

Experimente werden zuerst auf einigen Machines erprobt. Es kann also sein, dass du sie noch nicht siehst.

## Aktivieren

Öffne **Gelernt** und dann **Ziele**. Wähle bei einem Ziel **Bearbeiten**, aktiviere **Experimente starten** und speichere. Unter **KI, die sie nutzen kann** legst du fest, wie viel deines KI-Modells sie pro Woche nutzen darf: **Ein wenig**, **Normal** oder **Viel**.

Etwa einmal pro Woche prüft sie deine Zahlen auf Themen, bei denen Mitbewerber genannt werden und du kaum. Wenn sich daraus etwas lernen lässt, bekommst du eine Aufgabe mit den Seiten, die sie geschrieben hat. Dabei stützt sie sich ausschließlich auf die Inhalte deiner eigenen Website.

## Einen Test starten

Die Aufgabe zeigt den ganzen Test: was sich ändern würde, was sie herausgefunden hat und wie das Ergebnis bewertet wird. Per Los wird entschieden, welche Themen eine neue Seite bekommen. Die anderen bleiben unverändert und dienen zum Vergleich.

1. Öffne jede Seite, wähle **Kopieren** und füge sie auf deiner Website ein. Überschriften und fett formatierter Text werden übernommen.
2. Wähle **Live**. Damit beginnt nur die Messung. The Machine veröffentlicht die Seiten nicht für dich.

## Wenn deine Website in GitHub liegt

Wenn GitHub verbunden ist und Claude als KI auf deinem eigenen Linux-Computer läuft, fragt **Bearbeiten** beim Ziel auch nach dem **GitHub-Repository der Website**. Bei neuen Tests wird die Änderung dann in den Code deiner Website übernommen und ist bereit zum Zusammenführen.

Geändert werden können nur Seitendateien wie Texte, Formatvorlagen und Vorlagen, niemals Pakete, Skripte oder Einstellungen. Dateien mit Schlüsseln werden nicht gelesen.

Unter **Code für** in der Aufgabe siehst du jede Zeile. Mit **Zusammenführen und starten** wird ein Pull Request mit genau diesem Code erstellt und zusammengeführt, sobald alle Prüfungen bestanden sind, sofern dein Repository das zulässt. Ist eine Überprüfung erforderlich, wartet der Pull Request darauf. Verwendet dein Repository eine Merge Queue, musst du den Pull Request selbst zusammenführen. Schlägt eine Prüfung fehl, wird nichts zusammengeführt und eine Aufgabe erklärt warum.

Der Code wird auf die neueste Version deiner Website aufgesetzt. Wurde seitdem eine der betroffenen Dateien geändert, umbenannt oder gelöscht, wird nichts zusammengeführt und es gibt einen neuen Vorschlag. Sollte das im seltenen Fall genau während des Zusammenführens passieren, informiert dich eine Aufgabe darüber. Es wird nichts gemessen.

Durch das Zusammenführen wird die Änderung auch veröffentlicht, sofern dein Repository das so handhabt. Die Messung beginnt, sobald GitHub meldet, dass deine Website aktualisiert wurde, oder wenn du **Live** auswählst.

## Beiseitelegen

Mit **Anderes vorschlagen** legst du den Test beiseite und bekommst einen anderen. Mit **Nicht nötig** legst du ihn endgültig beiseite: Derselbe Test kommt erst wieder, wenn sich das Ziel oder die Zahlen deutlich ändern. Ein Vorschlag, den du nicht bearbeitest, verschwindet nach zwei Wochen.

Jeder gestartete Test wird in [Aktivität](activity.md) angezeigt und löst eine Benachrichtigung aus. So würdest du sehen, wenn jemand einen Test startet, den du nicht gestartet hast.

## Ergebnisse

Nach sechs Wochen erhältst du eine Aufgabe mit dem Ergebnis: Der Test hat funktioniert, nicht geholfen oder es lässt sich nicht feststellen. Die ersten zwei Wochen zählen nicht, weil eine Seite erst einmal gefunden werden muss. Der Test endet früher, wenn die Themen mit einer neuen Seite deutlich zurückgehen. **Was ich gelernt habe** beim Ziel enthält alle Ergebnisse. Der nächste Vorschlag baut darauf auf.

Bei wenigen Themen kann ein kleinerer Test vorgeschlagen werden. Dabei lässt sich feststellen, ob deine Themen stärker gestiegen sind als die anderen, aber nicht, ob die Seiten dafür verantwortlich waren.

## Wenn es keinen Test gibt

Das Ziel erklärt warum: Es ist nichts verbunden, das die Ergebnisse erfasst, es gibt zu wenig Daten aus der Vergangenheit, du erfasst zu wenige Fragen oder The Machine kennt die Website deiner Marke nicht. Füge dann die Website-Adresse beim Ziel hinzu. Bei zu wenigen Fragen zeigt **Fragen, die zuerst erfasst werden sollen**, welche du in Rankshift oder Trakkr hinzufügen kannst.

## Pausieren oder stoppen

Mit **Pausieren** beim Ziel starten keine neuen Tests, laufende werden aber weiterhin gemessen. **Stoppen** beendet einen einzelnen Test. Wird gerade eine Änderung zusammengeführt, wirst du darauf hingewiesen, denn dann lässt sich der Test nicht mehr stoppen. Deaktiviere **Experimente starten** unter **Bearbeiten**, um alle Tests zu beenden. So kannst du die Funktion auch bei einem Ziel ausschalten, bei dem noch nichts laufen kann. Dort gibt es nichts zu pausieren.

## Was nicht möglich ist

Ein Experiment kann nichts senden oder ausgeben. Es führt nur den Code zusammen, den du genehmigt hast. Kein anderer KI-Assistent und kein anderer Agent kann über The Machine einen Test starten. Auf deinem eigenen Computer gibt es eine Einschränkung: Eine normale [Ausführen](do-it.md)-Aufgabe oder eine Übergabe an einen Coding-Agenten läuft unter deinem Namen. Der Agent könnte also für dich auf die Schaltfläche klicken, genauso wie er bereits deine Dateien ändern könnte. Dafür gibt es die Benachrichtigung.
