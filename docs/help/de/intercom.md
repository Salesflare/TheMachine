---
title: Intercom
area: connections
summary: Kundengespräche in deinem Intercom-Arbeitsbereich. Sie antwortet erst, wenn du sendest, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 9a2a6697452ff12d
---
## Was gelesen wird

Kundengespräche in deinem Intercom-Arbeitsbereich: die letzten 7 Tage zum Zeitpunkt der Verbindung und danach neue Gespräche, sobald sie eingehen. Außerdem liest sie, zu welchem Arbeitsbereich und zu welchem Teammitglied die Anmeldung gehört. Wenn dein Team ein Gespräch gestartet hat, liest sie auch, an welchen Kunden es ging, damit dessen Name angezeigt wird.

## Was sie kann

Mit deinem eigenen **Mit Intercom anmelden** kann sie in einem Gespräch in deinem Namen antworten, aber erst, wenn du für genau diesen Text auf **Senden** drückst. Sie weist niemals Gespräche zu, schließt sie, versieht sie mit Tags oder schreibt Notizen. Wenn du dein eigenes Intercom mit deiner Fleet teilst, bleiben deine Antworten erhalten. Ein Intercom, das über deine Fleet mit dir geteilt wurde, kann nur lesen.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden an. Über **Nachricht lesen** öffnest du das Gespräch; im Menü **⋮** findest du **In Intercom öffnen**. Jede Nachricht steht unter dem Namen der Person, die sie geschrieben hat: der Kunde auf der einen Seite, dein Team und sein Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne das Gespräch gestartet hat. Deine Antwort wird in diesem Gespräch gesendet, es sei denn, du bittest um eine E-Mail.

Nur Gespräche, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied ein Gespräch in Intercom übernimmt, wird die Aufgabe automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Bei einem Intercom, das mit dir geteilt wurde, sind deine Gespräche diejenigen, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, sobald jemand aus dem Team das Gespräch in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangte. Das gilt auch, wenn du kurz vor dem Erscheinen der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, ein Zurückstellen oder die Antwort eines Bots zählen nicht.

Wenn deine Machine nicht in Intercom antworten kann (weil das Intercom nur zum Lesen mit dir geteilt wurde, Antworten nicht aktiviert sind oder keine Verbindung besteht), wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht der Grund und du wirst gefragt: **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Anschließend wird die Aufgabe erneut als Antwort in Intercom erstellt. Nichts wird gesendet, bevor du es abschickst.

Dein eigenes Intercom und ein mit dir geteilter Intercom-Zugang für denselben Arbeitsbereich lesen nicht beide mit: Der geteilte Zugang pausiert, und seine Gespräche werden zu deinem eigenen verschoben, jeweils nur einmal.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto koppeln.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Danach kehrst du dorthin zurück, wo du begonnen hast.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Hast du die Verbindung vor Dezember 2026 hergestellt? Möglicherweise erlaubt Intercom The Machine noch nicht, Kontakte zu lesen. Dann wird bei einem Gespräch, das dein Team gestartet hat, „Unbekannter Absender“ angezeigt. In diesem Fall weist eine Aufgabe darauf hin und fordert dich auf, einmal **Neu verbinden** zu wählen. Das gilt auch, wenn du die Verbindung mit deinem Team teilst. Danach wird bei den bereits importierten Gesprächen nach und nach auch der Name des Kunden angezeigt.

Wird das Problem nach dem erneuten Verbinden weiterhin angezeigt? Dann kannst du in diesem Arbeitsbereich keine Apps genehmigen. Bitte stattdessen einen Intercom-Administrator, der Apps installieren darf, sich anzumelden.

Intercom zählt immer als Arbeit, und zwar für das Unternehmen, das im Namen des Arbeitsbereichs steht.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Intercom und wähle **Details** und dann **Trennen**. Die Verbindung liest dann nichts mehr. Bereits importierte Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du es auch auf der Einrichtungsseite neben Intercom mit **Entfernen** entfernen.

## Intercom deinstallieren

Öffne in Intercom **Einstellungen**, **Apps**, **Installierte Apps** und entferne The Machine.
