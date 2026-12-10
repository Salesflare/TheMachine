---
title: Intercom
area: connections
summary: Unterhaltungen mit Kunden in deinem Intercom-Workspace. Deine Machine antwortet erst, wenn du sendest, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 1d52ea0388eb30f0
---
## Was deine Machine liest

Unterhaltungen mit Kunden in deinem Intercom-Workspace: die letzten 7 Tage beim Verbinden und danach neue Unterhaltungen, sobald sie eingehen. Deine Machine liest auch, zu welchem Workspace und Teammitglied die Anmeldung gehört. Bei einer Unterhaltung, die dein Team begonnen hat, liest sie außerdem, an welchen Kunden sie ging, damit dessen Name angezeigt wird.

## Was deine Machine kann

Mit deinem eigenen **Mit Intercom anmelden** kann deine Machine in einer Unterhaltung in deinem Namen antworten, aber erst, nachdem du bei genau diesem Text auf **Senden** drückst. Sie weist nichts zu, schließt nichts, versieht nichts mit Tags und schreibt keine Notizen. Eine Intercom-Verbindung, die über deine Fleet mit dir geteilt wurde, liest nur mit.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden an. Über **Nachricht lesen** öffnest du die Unterhaltung mit einem Link zu ihr in Intercom. Jede Nachricht ist unter dem Namen der Person zu sehen, die sie geschrieben hat: der Kunde auf der einen Seite, dein Team und dessen Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne die Unterhaltung begonnen hat. Deine Antwort wird in dieser Unterhaltung gesendet, es sei denn, du bittest um eine E-Mail.

Nur Unterhaltungen, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied eine Unterhaltung in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Du kannst sie mit **Rückgängig** wiederherstellen. Bei einer Intercom-Verbindung, die mit dir geteilt wurde, gehören dir die Unterhaltungen, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus dem Team die Unterhaltung in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangte. Das gilt auch, wenn du geantwortet hast, kurz bevor die Aufgabe eingegangen ist und bevor The Machine deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nicht.

Wenn deine Machine nicht in Intercom antworten kann (die Verbindung wurde nur zum Lesen mit dir geteilt, Antworten sind nicht aktiviert oder die Verbindung besteht nicht), wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht, warum, und du wirst gefragt: **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Anschließend wird die Aufgabe erneut als Antwort in Intercom erstellt. Nichts wird gesendet, bevor du es abschickst.

Dein eigenes Intercom und eine mit dir geteilte Verbindung für denselben Workspace lesen nicht beide mit: Die geteilte Verbindung pausiert und ihre Unterhaltungen werden in deine Verbindung übernommen, jeweils nur einmal.

## Intercom verbinden

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Du kehrst dorthin zurück, wo du angefangen hast.

Wenn du dich bei einem anderen Workspace anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Schon vor Dezember 2026 verbunden? Intercom erlaubt The Machine möglicherweise noch nicht, Kontakte zu lesen. Dann wird bei einer Unterhaltung, die dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall steht es in einer Aufgabe und du wirst einmalig gebeten, auf **Neu verbinden** zu drücken. Das gilt auch, wenn du die Verbindung mit deinem Team teilst. Danach wird bei den Unterhaltungen, die deine Machine bereits importiert hat, nach und nach auch der Name des Kunden angezeigt.

Wird der Absender nach dem erneuten Verbinden immer noch als unbekannt angezeigt? Dann kannst du in diesem Workspace keine Apps genehmigen. Bitte einen Intercom-Admin, der Apps installieren kann, sich stattdessen anzumelden.

Intercom zählt immer als Arbeit und wird dem Unternehmen zugeordnet, das im Namen des Workspaces steht.

## Intercom entfernen

- Öffne im Dashboard **Verbindungen**, dann Intercom und **Details**, und drücke anschließend auf **Trennen**. Deine Machine liest dann nichts mehr. Was sie bereits importiert hat, bleibt erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch neben Intercom auf **Entfernen** drücken.

## Intercom deinstallieren

Öffne in Intercom Einstellungen, Apps, Installierte Apps und entferne The Machine.
