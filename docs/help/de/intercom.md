---
title: Intercom
area: connections
summary: Kundengespräche in deinem Intercom-Workspace. Antworten werden erst gesendet, wenn du sie freigibst, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: c7f4718f3633acbf
---
## Was gelesen wird

Kundengespräche in deinem Intercom-Workspace: die letzten 7 Tage beim Verbinden und danach neue Gespräche, sobald sie eingehen. Außerdem liest die Verbindung, zu welchem Workspace und Teammitglied die Anmeldung gehört. Bei einem Gespräch, das dein Team begonnen hat, liest sie auch, an welchen einzelnen Kunden es ging, damit dessen Name angezeigt wird.

Der Posteingang und die Nachrichtenansicht lassen in jeder Sprechblase Abstand zwischen Absätzen, auch bei einer Leseverbindung, die mit dir geteilt wurde. Einzelne Zeilenumbrüche bleiben erhalten. Ältere Gespräche erhalten ihren ursprünglichen Zeilenabstand wieder, wenn sie über eine reguläre Synchronisierung eingehen.

## Was möglich ist

Mit deinem eigenen **Mit Intercom anmelden** kann die Verbindung in deinem Namen auf ein Gespräch antworten, aber erst, nachdem du bei genau diesem Text auf **Senden** gedrückt hast. Sie weist nichts zu, schließt nichts, fügt keine Tags hinzu und schreibt keine Notizen. Wenn du dein eigenes Intercom mit deiner Fleet teilst, bleiben deine Antworten möglich. Ein Intercom, das über deine Fleet mit dir geteilt wurde, kann nur lesen.

Diese Verbindung unterstützt keine Nachrichtenreaktionen.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden. Mit **Nachricht lesen** öffnest du das Gespräch. Im Menü **⋮** findest du **In Intercom öffnen**. Jede Nachricht steht unter dem Namen der Person, die sie geschrieben hat: der Kunde auf der einen Seite, dein Team und dessen Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne das Gespräch begonnen hat. Die Antwort wird in diesem Gespräch gesendet, sofern du nicht um eine E-Mail bittest.

Nur Gespräche, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied ein Gespräch in Intercom übernimmt, wird die Aufgabe automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Bei einem Intercom, das mit dir geteilt wurde, sind deine Gespräche diejenigen, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus dem Team das Gespräch in Intercom schließt oder darauf antwortet und der Kunde seitdem nichts geschrieben hat, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du kurz vor Eingang der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nicht.

Wenn deine Machine nicht in Intercom antworten kann (weil die Verbindung nur Lesezugriff hat, Antworten nicht aktiviert sind oder keine Verbindung besteht), wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht der Grund und du wirst gefragt: **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Anschließend wird die Aufgabe als Antwort in Intercom neu erstellt. Nichts wird gesendet, bevor du es freigibst.

Dein eigenes Intercom und ein mit dir geteilter Zugang für denselben Workspace lesen nicht gleichzeitig: Der geteilte Zugang pausiert und die Gespräche werden jeweils einmal in deine Verbindung übernommen.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du die Machine zuerst mit deinem Konto koppeln.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Danach kehrst du zur vorherigen Seite zurück.

Wenn du dich bei einem anderen Workspace anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Hast du die Verbindung vor Dezember 2026 hergestellt? Intercom lässt The Machine möglicherweise noch keine Kontakte lesen. Dann wird bei einem Gespräch, das dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall bittet dich eine Aufgabe einmal, auf **Neu verbinden** zu drücken. Danach wird bei den bereits übernommenen Gesprächen nach und nach auch der Name des Kunden angezeigt.

Wird der Absendername nach dem erneuten Verbinden immer noch nicht angezeigt? Dann kannst du in diesem Workspace keine Apps genehmigen. Bitte stattdessen einen Intercom-Admin, der Apps installieren kann, sich anzumelden.

Intercom zählt immer als Arbeit, und zwar für das Unternehmen, das im Namen des Workspace steht.

## Mit deiner Work Fleet teilen

Öffne unter **Fleet** deine Work Fleet, gehe zu **Geteilte Verbindungen** und wähle **Intercom teilen**. Überprüfe die Namen und E-Mail-Adressen, um auszuwählen, wer Zugriff erhält. Drücke auf **Anmelden, um zu teilen**, melde dich beim selben Workspace an und genehmige **The Machine (nur Lesezugriff)**. Deine Teammitglieder erhalten eine separate Anmeldung, mit der sie nur lesen können. Mit deiner eigenen Verbindung kannst du weiterhin antworten. Wenn die Anmeldung mit Lesezugriff noch nicht verfügbar ist, wird das Teilen aufgeschoben.

Teilst du bereits deine eigene Anmeldung? Öffne Intercom unter **Verbindungen** und wähle **Zu Lesezugriff wechseln**. Während du dich anmeldest, können deine Teammitglieder weiter lesen. Bei der nächsten Synchronisierung ersetzen ihre Machines die alte Kopie. Um alte Kopien außerhalb von The Machine zu widerrufen, deinstalliere **The Machine** in Intercom und verbinde deine eigene Verbindung erneut, damit Antworten wieder möglich sind.

Wenn jemand das Team verlässt oder du die Freigabe beendest, löscht die Machine dieser Person ihre geteilte Kopie. Um eine Anmeldung mit Lesezugriff in Intercom zu widerrufen, gehe zu **Einstellungen**, **Apps**, **Installierte Apps** und deinstalliere **The Machine (nur Lesezugriff)**. Deine eigenen Antworten funktionieren weiterhin. Wenn du die Verbindung noch teilst, melde dich erneut an, damit deine Teammitglieder weiter lesen können.

Wenn du ein Token geteilt hast, das du in die CLI eingefügt hast, ersetze es, wenn jemand das Team verlässt, durch ein Token aus einer eigens dafür eingerichteten App mit Lesezugriff. Widerrufe das alte Token in Intercom.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Intercom, gehe zu **Details** und wähle **Trennen**. Die Verbindung liest dann nichts mehr. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du sie auch über **Entfernen** neben der Verbindung auf der Einrichtungsseite entfernen.

## In Intercom deinstallieren

Öffne in Intercom **Einstellungen**, **Apps**, **Installierte Apps** und entferne The Machine.
