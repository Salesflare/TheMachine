---
title: Intercom
area: connections
summary: Unterhaltungen mit Kunden in deinem Intercom-Arbeitsbereich. Die Antwort wird erst gesendet, wenn du sie abschickst, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## Was gelesen wird

Unterhaltungen mit Kunden in deinem Intercom-Arbeitsbereich: die letzten 7 Tage beim Verbinden und danach neue Unterhaltungen, sobald sie eingehen. Außerdem werden der Arbeitsbereich und die Teammitglieder gelesen, zu denen die Anmeldung gehört. Bei einer Unterhaltung, die dein Team gestartet hat, wird auch der eine Kunde erfasst, an den sie ging, damit sein Name angezeigt wird.

## Was möglich ist

Mit deinem eigenen **Mit Intercom anmelden** kann deine Machine in einer Unterhaltung in deinem Namen antworten, aber erst, nachdem du bei genau diesem Text auf „**Senden**“ drückst. Sie weist nichts zu, schließt nichts, fügt keine Tags hinzu und schreibt keine Notizen. Ein Intercom-Zugang, der über deine Fleet mit dir geteilt wird, wird nur gelesen.

## Aufgaben aus Intercom

Eine Intercom-Aufgabe zeigt den Kunden an. Mit „**Nachricht lesen**“ öffnest du die Unterhaltung samt Link zu ihr in Intercom. Jede Nachricht wird unter dem Namen der Person angezeigt, die sie geschrieben hat: der Kunde auf der einen Seite, dein Team und sein Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne die Unterhaltung gestartet hat. Die Antwort wird in dieser Unterhaltung gesendet, sofern du nicht um eine E-Mail bittest.

Nur Unterhaltungen, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied eine Unterhaltung in Intercom übernimmt, wird die Aufgabe automatisch geschlossen. Mit „**Rückgängig**“ kannst du das rückgängig machen. Bei einem Intercom-Zugang, der mit dir geteilt wird, sind deine Unterhaltungen die, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus dem Team die Unterhaltung in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du kurz vor dem Erstellen der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nie.

Wenn deine Machine nicht in Intercom antworten kann (der Zugang ist nur zum Lesen mit dir geteilt, Antworten sind nicht aktiviert oder es besteht keine Verbindung), wird stattdessen ein E-Mail-Entwurf erstellt. In der Aufgabe steht der Grund und du wirst gefragt: „**Stattdessen per E-Mail senden?**“ Um in Intercom zu antworten, tippe in der Aufgabe auf „**Eigenes Intercom verbinden**“ und melde dich an. Danach wird die Aufgabe erneut als Antwort in Intercom erstellt. Es wird nichts gesendet, bevor du es abschickst.

Dein eigenes Intercom und ein mit dir geteilter Zugang für denselben Arbeitsbereich lesen nicht beide gleichzeitig: Der geteilte Zugang pausiert und seine Unterhaltungen werden in deinen Zugang verschoben, jeweils nur einmal.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, **Kunden** und dann Intercom. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und dann Intercom. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Du kehrst dorthin zurück, wo du gestartet bist.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Schon vor Dezember 2026 verbunden? Bei einer Unterhaltung, die dein Team gestartet hat, wird möglicherweise kein Kunde angezeigt, bis du dich erneut anmeldest. In diesem Fall wirst du in einer Aufgabe einmalig aufgefordert, „**Neu verbinden**“. Danach wird bei den bereits übernommenen Unterhaltungen nach und nach auch der Kundenname ergänzt.

Intercom zählt immer als Arbeit und wird dem Unternehmen zugeordnet, das im Namen des Arbeitsbereichs steht.

## Entfernen

- Öffne im Dashboard **Verbindungen**, dann Intercom und **Details**, und wähle **Trennen**. Die Unterhaltung wird nicht mehr gelesen. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## In Intercom deinstallieren

Öffne in Intercom Einstellungen, Apps und Installierte Apps und entferne The Machine.
