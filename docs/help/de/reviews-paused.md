---
title: Keine neue Aufgabe
area: troubleshooting
summary: Prüfungen sind deaktiviert, warten oder wurden wegen des Nutzungslimits deines Modells angehalten. So erkennst du den Grund und weißt, was du tun kannst.
covers:
code: dashboard.html, assistant.py, machine/app/review.py, machine/night_pause.py, model_budget.py, machine/app/ahead_hold.py
order: 3
translated: 8278a00d7cf9890a
---
Aufgaben entstehen durch Prüfungen: Deine Machine prüft, was in den letzten etwa 15 Minuten eingegangen ist.

## Gerade erst angemeldet

Auf einer neuen gehosteten Machine starten die Prüfungen automatisch, sobald deine KI und deine Mail verbunden sind. Unter „Aufgaben“ siehst du beim ersten Durchlauf einen Fortschrittsbalken. Eine Anzahl wird erst angezeigt, wenn das Lesen beginnt. Sobald die Dauer feststeht, siehst du eine ungefähre Zeitangabe, zum Beispiel: „Die ersten Aufgaben in etwa 2 Min.“ Fehlt noch ein Schritt, steht unter „**Braucht dich**“, was zu tun ist, zum Beispiel „**Mail verbinden**“, mit einem Link zu diesem Schritt.

Während des Lesens zeigt „Aufgaben“, wie weit die Prüfung ist („20 von 132 Nachrichten gelesen. Die nächsten 40 werden gelesen …“), einige Personen und Organisationen, auf die deine Machine gestoßen ist, und deine erste Aufgabe, sobald sie gefunden wurde. Die Zahl gibt an, wie viele Nachrichten sie vollständig gelesen hat. Der Balken bewegt sich weiter, während sie die nächsten Nachrichten liest. Die Namen stammen aus deinen Mails und sind nur für dich sichtbar.

Wenn beim ersten Durchlauf nichts für dich dabei ist, steht dort, was gelesen wurde, und du bekommst nächste Schritte vorgeschlagen. Du kannst zum Beispiel einen Dienst verbinden, von dem du oft Mails bekommst, oder fragen, was sich diese Woche geändert hat.

## Prüfungen sind deaktiviert

Oben unter „Aufgaben“ steht: „Prüfungen sind deaktiviert. Es kommen daher noch keine Aufgaben an.“ Auf einer gehosteten Machine kannst du „**Prüfungen einschalten**“ auswählen. Auf deinem eigenen Computer führst du `./install.sh --activate` aus.

## Das Nutzungslimit deines Modells

Damit genug Spielraum für deine eigenen Chats bleibt, pausieren die Prüfungen bei etwa 65 % des 5-Stunden-Limits und bei 90 % des Wochenlimits deines KI-Tarifs. Wenn du ein Ersatzmodell mit einem anderen Tarif hast, müssen die Prüfungen nicht warten. Mehr dazu unter [Modell](model.md).

Während die Prüfungen warten, steht oben im Dashboard, bis wann, zum Beispiel: „Prüfungen warten bis 07:15, damit dein ChatGPT-Wochenlimit geschont wird.“ „**Jetzt prüfen**“ startet trotzdem eine Prüfung. Unter „**Einstellungen**“ > „**Modell**“ siehst du deine Limits.

Es geht nichts verloren: Sobald es möglich ist, werden die eingegangenen Nachrichten geprüft. Nach einer längeren Wartezeit werden zuerst die neuesten Nachrichten von Personen geprüft. Bei jeder Prüfung wird außerdem ein Teil der ältesten Nachrichten bearbeitet.

Bis alles aufgeholt ist, kommen neue Aufgaben zunächst ohne Entwurf an, damit dein Kontingent zuerst für deine Nachrichten genutzt wird. Die Entwürfe folgen später. Dringende Aufgaben warten nicht darauf. Wähle „**Ausführen**“, um sofort einen Entwurf zu erhalten.

## Nachts

Von 00:00 bis 06:30 pausieren die Prüfungen und neue Nachrichten warten. Um 06:30 werden sie gemeinsam geprüft, bevor deine morgendliche Zusammenfassung erstellt wird. Unter „**Prüfungen**“ steht: „Nachts pausiert. Aufholen ab 06:30.“ Nutze die App, schreib im Chat oder tippe auf eine Aufgabe, damit die Prüfungen wieder starten. Sie laufen weiter, bis du eine Stunde lang nicht aktiv warst. „**Jetzt prüfen**“ startet sofort eine Prüfung.

## Ein Durchlauf ist fehlgeschlagen

Unter „**Verbindungen**“ > „**Prüfungen**“ > „**Letzte Durchläufe**“ siehst du jeden Durchlauf. Fehlgeschlagene Durchläufe werden automatisch erneut gestartet. Wenn deine KI nicht mehr antwortet, zum Beispiel weil deine Anmeldung abgelaufen ist, melde dich wieder unter „**Einstellungen**“ > „**Modell**“ an. Die Prüfungen starten direkt danach wieder.

Wenn ein Durchlauf wegen des Nutzungslimits deines KI-Tarifs angehalten wurde, steht dort **„Das KI-Nutzungslimit wurde erreicht.“** sowie, wann das Limit wieder aufgehoben wird. Das ist eine Pause, kein Fehler. Die Nachrichten warten und werden nach der Zurücksetzung geprüft. Es wird nichts an die [Fehlerberichte](error-reports.md) gesendet.

## Beiseitegelegt

Wenn eine Prüfung eine Nachricht zweimal zurückstellt, wird sie beiseitegelegt. Unter „**Verbindungen**“ > „**Prüfungen**“ siehst du, wie viele es sind. Unter „**Beiseitegelegt**“ findest du diese Nachrichten.

Eine Nachricht, wegen der jede Prüfung fehlschlägt, obwohl deine KI funktioniert, wird genauso beiseitegelegt. So können die übrigen Nachrichten geprüft werden.

Bei einer Nachricht von einer Person, die dir schreibt, die du kennst oder die Kundin oder Kunde ist, wird etwa 3 Tage nach Eingang noch einmal geprüft. Dabei wird entweder eine Aufgabe erstellt oder die Nachricht geschlossen. Was du verworfen oder zurückgestellt hast, bleibt so.
