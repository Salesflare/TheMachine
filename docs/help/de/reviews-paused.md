---
title: Keine neue Aufgabe
area: troubleshooting
summary: Prüfungen sind ausgeschaltet, warten oder wurden wegen des Nutzungslimits deines Modells angehalten. So erkennst du den Grund und weißt, was du tun kannst.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, machine/models/budget.py, machine/app/ahead_hold.py
order: 3
translated: 738650342d89de5b
---
Aufgaben entstehen durch Prüfungen: Deine Machine prüft ungefähr alle 15 Minuten, was eingegangen ist.

## Gerade erst angemeldet

Bei einer neuen gehosteten Machine starten die Prüfungen automatisch, sobald deine KI und deine Mail verbunden sind. Unter Aufgaben erscheint beim ersten Durchlauf ein Fortschrittsbalken, zunächst ohne Zähler, bis das Lesen beginnt. Sobald die Dauer absehbar ist, wird ungefähr angezeigt, wie lange es dauert: „Die ersten Aufgaben in ca. 2 Min.“ Fehlt ein Schritt, zeigt **Braucht dich** an, welcher Schritt noch fehlt, zum Beispiel **Mail verbinden**, mit einem Link dorthin.

Während die Machine liest, zeigt Aufgaben, wie weit sie gekommen ist („20 von 132 Nachrichten gelesen. Die nächsten 40 werden gelesen …“), einige der Personen und Organisationen, auf die sie gestoßen ist, und deine erste Aufgabe, sobald sie bereit ist. Die Zahl zählt die Nachrichten, die sie fertig gelesen hat. Der Balken bewegt sich weiter, während sie die nächsten Nachrichten liest. Die Namen stammen aus deinen Mails und sind nur für dich sichtbar.

Wenn der erste Durchlauf nichts für dich findet, zeigt er, was gelesen wurde, und schlägt nächste Schritte vor. Du kannst zum Beispiel einen Dienst verbinden, von dem du oft Mails bekommst, oder fragen, was sich diese Woche geändert hat. Dieser Hinweis bleibt stehen, bis deine erste Aufgabe erscheint, höchstens eine Woche lang. Er zeigt auch, wie viele Nachrichten bisher gelesen wurden.

Wenn sich aus den Mails der letzten Woche weniger als drei Aufgaben ergeben, wird die erste Prüfung einmalig mit deinen Mails aus dem letzten Monat fortgesetzt. Dabei liest deine Machine bis zu 40 dieser Mails: unbeantwortete Fragen sowie Rechnungen und Buchungen, deren Termin noch bevorsteht. Unter Aufgaben steht währenddessen, wonach sie sucht. Bei einer Aufgabe daraus steht, wie lange die Mail schon zurückliegt. Wenn [Verlauf](history.md) für ein Postfach ausgeschaltet ist, werden die Mails daraus ausgelassen.

## Prüfungen sind ausgeschaltet

Oben unter Aufgaben steht: „Prüfungen sind ausgeschaltet. Aufgaben kommen erst wieder, wenn du sie einschaltest.“ Drücke auf einer gehosteten Machine **Prüfungen einschalten**. Auf deinem eigenen Computer führe `./install.sh --activate` aus.

## Das Limit deines Modells

Damit genug Platz für deine eigenen Chats bleibt, pausieren Prüfungen bei etwa 65 % des 5-Stunden-Limits und 90 % des Wochenlimits deines KI-Tarifs. Wenn du ein Backup-Modell in einem anderen Tarif eingerichtet hast, müssen Prüfungen nicht warten. Mehr dazu unter [Modell](model.md).

Solange Prüfungen warten, steht oben im Dashboard, bis wann, zum Beispiel: „Prüfungen warten bis 07:15, damit dein ChatGPT-Wochenlimit nicht überschritten wird.“ Mit **Jetzt prüfen** startest du trotzdem eine Prüfung. Unter **Einstellungen**, **Modell** siehst du deine Limits.

Es geht nichts verloren: Sobald es wieder möglich ist, werden die eingegangenen Nachrichten geprüft. Nach einer längeren Wartezeit werden zuerst aktuelle Nachrichten von Personen geprüft, und ein Teil jeder Prüfung arbeitet sich durch die ältesten Nachrichten.

Bis alles aufgeholt ist, kommen neue Aufgaben zunächst ohne Entwurf, damit dein Kontingent zuerst für deine Nachrichten genutzt wird. Die Entwürfe folgen später, dringende Aufgaben warten nicht darauf. Drücke auf **Ausführen**, um eine Aufgabe sofort zu erledigen.

## Nachts

Von 00:00 bis 06:30 pausieren die Prüfungen, und neue Nachrichten warten. Um 06:30 werden sie alle zusammen geprüft, bevor deine morgendliche Zusammenfassung erstellt wird. Unter **Prüfungen** steht: „Nachts pausiert. Wird ab 06:30 nachgeholt.“ Wenn du die App verwendest, im Chat schreibst oder auf eine Aufgabe tippst, laufen die Prüfungen wieder, bis du eine Stunde lang abwesend bist. Mit **Jetzt prüfen** wird sofort geprüft.

## Ein Durchlauf ist fehlgeschlagen

Unter **Verbindungen**, **Prüfungen** zeigt **Letzte Durchläufe** jeden Durchlauf an. Ein fehlgeschlagener Durchlauf wird automatisch erneut gestartet. Wenn deine KI nicht mehr antwortet, zum Beispiel weil deine Anmeldung abgelaufen ist, melde dich erneut unter **Einstellungen**, **Modell** an. Die Prüfungen starten direkt danach wieder.

Ein Durchlauf, der wegen des Nutzungslimits deines KI-Tarifs angehalten wurde, zeigt **Das Nutzungslimit der KI wurde erreicht.** und an, wann das Limit zurückgesetzt wird. Das ist eine Pause, kein Fehler: Die Nachrichten warten und werden nach dem Zurücksetzen geprüft. Nichts wird an [Fehlerberichte](error-reports.md) gesendet.

## Beiseitegelegt

Wenn eine Prüfung eine Nachricht zweimal zurückstellt, wird sie beiseitegelegt. Unter **Verbindungen**, **Prüfungen** siehst du, wie viele es sind. Unter **Beiseitegelegt** findest du sie.

Eine Nachricht, bei der jede Prüfung fehlschlägt, obwohl deine KI funktioniert, wird genauso beiseitegelegt, damit der Rest geprüft werden kann.

Eine Nachricht von jemandem, der dir schreibt, den du kennst oder der Kunde ist, wird etwa 3 Tage nach Eingang noch einmal geprüft. Dabei wird eine Aufgabe erstellt oder die Nachricht geschlossen. Was du verworfen oder zurückgestellt hast, bleibt so.
