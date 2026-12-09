---
title: Intercom
area: connections
summary: Kundengespräche in deinem Intercom-Workspace. Die KI-Assistentin antwortet erst, wenn du sendest, und in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f9a54fc30297158e
---
## Was gelesen wird

Kundengespräche in deinem Intercom-Workspace: beim Verbinden die letzten 7 Tage und danach neue Gespräche, sobald sie eingehen. Außerdem liest die KI-Assistentin aus, zu welchem Workspace und Teammitglied die Anmeldung gehört. Bei einem Gespräch, das dein Team gestartet hat, liest sie auch den Kunden aus, an den es ging, damit sein Name angezeigt wird.

## Was die KI-Assistentin tun kann

Wenn du dich mit deinem eigenen Intercom über **Mit Intercom anmelden** anmeldest, kann die KI-Assistentin in deinem Namen auf ein Gespräch antworten. Das passiert erst, wenn du bei genau diesem Text auf **Senden** drückst. Sie weist Gespräche nie zu, schließt sie nie, versieht sie nie mit Tags und schreibt nie Notizen. Ein Intercom-Zugang, der über deine Fleet mit dir geteilt wird, kann nur lesen.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden. Über **Nachricht lesen** öffnest du das Gespräch mit einem Link dazu in Intercom. Die Nachrichten sind nach Absender sortiert: auf der einen Seite der Kunde, auf der anderen dein Team und dessen Bot. Das gilt auch, wenn ein Teammitglied oder eine Kampagne das Gespräch gestartet hat. Die Antwort wird in diesem Gespräch gesendet, außer du bittest um eine E-Mail.

Nur Gespräche, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied ein Gespräch in Intercom übernimmt, wird die Aufgabe automatisch geschlossen. Dabei kannst du **Rückgängig** wählen. Bei einem Intercom-Zugang, der mit dir geteilt wird, sind das die Gespräche, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Aufgabe aus Intercom wird auch automatisch geschlossen, wenn jemand aus dem Team das Gespräch in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du geantwortet hast, kurz bevor die Aufgabe erstellt wurde und bevor The Machine deine Antwort gelesen hat. Eine Notiz, das Zurückstellen einer Aufgabe oder die Antwort eines Bots zählt nicht.

Wenn deine Machine nicht in Intercom antworten kann (der Zugang wurde nur zum Lesen mit dir geteilt, Antworten sind nicht aktiviert oder Intercom ist nicht verbunden), wird der Entwurf stattdessen per E-Mail gesendet. Die Aufgabe erklärt warum und fragt **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe bei der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Danach wird die Aufgabe erneut als Antwort in Intercom angelegt. Es wird nichts gesendet, bevor du es abschickst.

Dein eigener Intercom-Zugang und ein mit dir geteilter Zugang für denselben Workspace lesen nicht beide mit. Der geteilte Zugang ruht, und seine Gespräche werden jeweils einmal zu deinem eigenen Zugang verschoben.

## Verbinden

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto koppeln.
2. Drücke **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Du kehrst dahin zurück, wo du angefangen hast.

Wenn du dich bei einem anderen Workspace anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Schon vor Dezember 2026 verbunden? Bei einem Gespräch, das dein Team gestartet hat, wird der Kunde möglicherweise erst angezeigt, wenn du dich erneut anmeldest. In diesem Fall bittet dich eine Aufgabe einmalig, auf **Neu verbinden** zu drücken.

Intercom zählt immer als Arbeit und wird dem Unternehmen zugeordnet, das im Workspace genannt ist.

## Entfernen

- Im Dashboard: **Verbindungen** öffnen, Intercom auswählen, **Details** und dann **Trennen**. Intercom wird dann nicht mehr ausgelesen. Bereits übernommene Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du Intercom auch über **Entfernen** daneben auf der Einrichtungsseite entfernen.

## In Intercom deinstallieren

Öffne in Intercom Einstellungen, Apps und Installierte Apps und entferne The Machine.
