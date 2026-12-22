---
title: Experimente
area: cards
summary: Teste, wodurch du in Antworten von KI-Assistentinnen öfter genannt wirst. The Machine findet die Themen und schreibt die Seiten. Du startest jeden Test, und The Machine sagt dir ehrlich, was dabei herausgekommen ist.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 88d588fcb945aa4b
---
Ein Ziel kann Experimente ausführen: kleine Tests, die zeigen, was etwas bewirkt. Im Moment funktioniert das für eine Art von Ziel: häufiger in Antworten von KI-Assistentinnen wie ChatGPT genannt zu werden, wenn [Rankshift](rankshift.md) oder [Trakkr](trakkr.md) verbunden ist.

Experimente werden zuerst auf einigen Machines getestet. Deshalb siehst du sie vielleicht noch nicht.

## Aktivieren

Öffne **Gelernt** und dann **Ziele**. Wähle bei einem Ziel **Bearbeiten**, aktiviere **Experimente starten** und speichere. Mit **KI, die sie nutzen kann** legst du fest, wie viel deines KI-Modells sie pro Woche nutzen darf: **Ein wenig**, **Normal** oder **Viel**.

Etwa einmal pro Woche prüft The Machine deine Zahlen auf Themen, bei denen Mitbewerber genannt werden und du kaum. Wenn sich daraus etwas lernen lässt, erhältst du eine Aufgabe mit den Seiten, die The Machine geschrieben hat, und zwar ausschließlich anhand der Inhalte deiner eigenen Website.

## Einen Test starten

Die Aufgabe zeigt den ganzen Test: Was sich ändern würde, was The Machine festgestellt hat und wie das Ergebnis bewertet wird. Per Zufall wird entschieden, welche Themen eine Seite bekommen. Die übrigen bleiben unverändert und dienen zum Vergleich.

1. Öffne jede Seite, wähle **Kopieren** und füge sie auf deiner Website ein. Überschriften und fett formatierter Text werden mitkopiert.
2. Wähle **Live**. Damit beginnt nur die Messung. The Machine veröffentlicht und versendet nichts.

**Anderes vorschlagen** legt den Vorschlag beiseite und schlägt einen anderen vor. **Nicht nötig** legt ihn dauerhaft beiseite: Derselbe Test kommt erst wieder, wenn sich das Ziel oder die Zahlen deutlich ändern. Einen Vorschlag, den du nicht bearbeitest, wird nach zwei Wochen entfernt.

Jeder Start erscheint unter [Aktivität](activity.md) und löst eine Benachrichtigung aus. So würdest du bemerken, wenn du einen Test nicht selbst gestartet hast.

## Ergebnisse

Nach sechs Wochen informiert dich eine Aufgabe darüber, ob der Test funktioniert hat, nichts gebracht hat oder sich kein Ergebnis feststellen lässt. Die ersten zwei Wochen zählen nicht, denn eine Seite muss erst gefunden werden. Der Test endet vorzeitig, wenn die Werte der Themen mit einer neuen Seite deutlich sinken. **Was ich gelernt habe** beim Ziel speichert alle Ergebnisse, und der nächste Vorschlag baut darauf auf.

Bei wenigen Themen kann The Machine einen kleineren Test anbieten. Dieser kann zeigen, dass deine Themen besser abgeschnitten haben als die anderen, aber nicht, dass die Seiten dafür verantwortlich waren.

## Wenn kein Test verfügbar ist

Beim Ziel steht der Grund: Es ist nichts verbunden, das die Ergebnisse erfasst, es gibt zu wenig frühere Daten, du erfasst zu wenige Fragen oder The Machine kennt die Website deiner Marke nicht. Füge dann die Adresse zum Ziel hinzu. Wenn es zu wenige Fragen gibt, zeigt **Fragen, die zuerst erfasst werden sollen**, welche du in Rankshift oder Trakkr hinzufügen solltest.

## Pausieren oder stoppen

Mit **Pausieren** beim Ziel werden keine neuen Tests gestartet. Laufende Tests werden weiter gemessen. **Stoppen** beendet einen einzelnen Test. Deaktiviere **Experimente starten** unter **Bearbeiten**, um alle Tests zu beenden. So deaktivierst du die Funktion auch bei einem Ziel, für das noch kein Test möglich ist. Dort gibt es nichts zu pausieren.

## Was nicht möglich ist

Ein Experiment kann nichts versenden, veröffentlichen, zusammenführen oder ausgeben. Auch eine andere KI oder ein anderer Agent kann über The Machine keinen Test starten. Auf deinem eigenen Computer gibt es eine Einschränkung: Ein normaler [Ausführen](do-it.md)-Vorgang oder eine Übergabe an einen Programmieragenten läuft in deinem Namen. Der Agent könnte also für dich darauf klicken, genauso wie er ohnehin schon deine Dateien ändern könnte. Dafür gibt es die Benachrichtigung.
