---
title: Intercom
area: connections
summary: Kundenunterhaltungen in deinem Intercom-Arbeitsbereich. Sie antwortet erst, wenn du die Nachricht in deinem Namen sendest.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 964a0a9b33dd3561
---
## Was sie liest

Kundenunterhaltungen in deinem Intercom-Arbeitsbereich: die letzten 7 Tage ab dem Zeitpunkt, an dem du die Verbindung herstellst, danach neue Unterhaltungen, sobald sie eingehen. Außerdem liest sie, zu welchem Arbeitsbereich und Teammitglied die Anmeldung gehört. Bei einer Unterhaltung, die dein Team begonnen hat, liest sie auch, an welchen Kunden sie ging, damit dessen Name angezeigt wird.

## Was sie kann

Mit deinem eigenen **Mit Intercom anmelden** kann sie in einer Unterhaltung in deinem Namen antworten, aber erst, wenn du für genau diesen Text auf **Senden** klickst. Sie weist niemals Unterhaltungen zu, schließt sie, versieht sie mit Tags oder schreibt Notizen. Ein Intercom-Zugang, der über deine Fleet mit dir geteilt wird, kann nur lesen.

## Aufgaben aus Intercom

Bei einer Aufgabe aus Intercom wird der Kunde angezeigt. Über **Nachricht lesen** öffnest du die Unterhaltung; im Menü **⋮** findest du **In Intercom öffnen**. Die Nachrichten sind nach Absender sortiert: auf der einen Seite der Kunde, auf der anderen dein Team und dessen Bot. Das gilt auch, wenn ein Teammitglied oder eine Kampagne die Unterhaltung begonnen hat. Die Antwort wird in dieser Unterhaltung gesendet, es sei denn, du bittest um eine E-Mail.

Nur Unterhaltungen, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied eine Unterhaltung in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Du kannst sie mit **Rückgängig** wieder öffnen. Bei einem Intercom-Zugang, der mit dir geteilt wird, gehören die Unterhaltungen zu dem Teammitglied, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus dem Team die Unterhaltung in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr schreibt, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du kurz vor Eingang der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, das Zurückstellen oder die Antwort eines Bots zählen nie.

Wenn deine Machine nicht in Intercom antworten kann (der Zugang ist nur zum Lesen mit dir geteilt, Antworten sind nicht aktiviert oder die Verbindung besteht nicht), wird stattdessen ein E-Mail-Entwurf erstellt. Die Aufgabe erklärt warum und fragt **Stattdessen per E-Mail senden?**. Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Anschließend wird die Aufgabe erneut als Antwort in Intercom erstellt. Es wird nichts gesendet, bevor du auf „Senden“ klickst.

Dein eigenes Intercom und ein mit dir geteilter Zugang für denselben Arbeitsbereich lesen nicht beide mit: Der geteilte Zugang pausiert, und seine Unterhaltungen werden jeweils einmal in deinen Zugang übernommen.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Klicke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Danach kehrst du dorthin zurück, wo du begonnen hast.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Schon vor Dezember 2026 verbunden? Möglicherweise kann The Machine Kontakte in Intercom noch nicht lesen. Dann wird bei einer Unterhaltung, die dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall weist eine Aufgabe darauf hin und fordert dich auf, dich einmal **Neu verbinden**, auch wenn du die Verbindung mit deinem Team teilst. Danach wird bei den bereits übernommenen Unterhaltungen nach und nach auch der Name des Kunden angezeigt.

Wird der Absender nach dem erneuten Verbinden weiterhin als unbekannt angezeigt? Dann kannst du in diesem Arbeitsbereich keine Apps genehmigen. Bitte stattdessen einen Intercom-Admin, der Apps installieren kann, sich anzumelden.

Intercom zählt immer als Arbeit und wird dem Unternehmen zugeordnet, das im Namen des Arbeitsbereichs steht.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Intercom und dann **Details**. Klicke anschließend auf **Trennen**. Die Verbindung liest dann nichts mehr. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite neben dem Zugang auf **Entfernen** klicken.

## Intercom deinstallieren

Öffne in Intercom Settings, Apps, Installed apps und entferne The Machine.
