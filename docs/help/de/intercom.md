---
title: Intercom
area: connections
summary: Kundengespräche in deinem Intercom-Arbeitsbereich. Sie antwortet erst, wenn du sendest, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 5d948a157a78c1b0
---
## Was sie liest

Kundengespräche in deinem Intercom-Arbeitsbereich: die letzten 7 Tage ab dem Zeitpunkt, an dem du die Verbindung herstellst, danach neue Gespräche, sobald sie eingehen. Außerdem liest sie, zu welchem Arbeitsbereich und Teammitglied die Anmeldung gehört. Bei einem Gespräch, das dein Team begonnen hat, liest sie auch, an welchen Kunden es gerichtet war, damit der Name angezeigt werden kann.

Der Posteingang und die Nachrichtenansicht lassen in jeder Sprechblase Abstand zwischen Absätzen, auch bei einer mit dir geteilten Verbindung mit Lesezugriff. Einzelne Zeilenumbrüche bleiben erhalten. Bei älteren Gesprächen wird der Abstand wiederhergestellt, sobald sie über einen regulären Abgleich eingehen.

## Was sie kann

Mit deiner eigenen Verbindung über **Mit Intercom anmelden** kann sie in deinem Namen auf ein Gespräch antworten, aber erst, nachdem du für genau diesen Text auf **Senden** gedrückt hast. Sie weist nie Gespräche zu, schließt sie nie, versieht sie nie mit Tags und schreibt keine Notizen. Wenn du deine eigene Intercom-Verbindung mit deiner Fleet teilst, bleiben deine Antworten möglich. Eine Intercom-Verbindung, die über deine Fleet mit dir geteilt wurde, bietet nur Lesezugriff.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden an. Über **Nachricht lesen** öffnest du das Gespräch. Im Menü **⋮** findest du **In Intercom öffnen**. Jede Nachricht steht unter dem Namen der Person, die sie geschrieben hat: auf der einen Seite der Kunde, auf der anderen dein Team und dessen Bot. Das gilt auch, wenn ein Teammitglied oder eine Kampagne das Gespräch begonnen hat. Deine Antwort wird in diesem Gespräch gesendet, sofern du nicht um eine E-Mail bittest.

Nur Gespräche, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied ein Gespräch in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Bei einer Intercom-Verbindung, die mit dir geteilt wurde, sind deine Gespräche diejenigen, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, sobald jemand aus dem Team das Gespräch in Intercom schließt oder darauf antwortet und der Kunde seitdem nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangte. Das gilt auch, wenn du kurz vor dem Eingang der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nie.

Wenn deine Machine in Intercom nicht antworten kann, weil die Verbindung nur Lesezugriff bietet, Antworten nicht aktiviert sind oder keine Verbindung besteht, wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht der Grund und du wirst gefragt: **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Anschließend wird die Aufgabe erneut als Antwort in Intercom erstellt. Nichts wird gesendet, bevor du es abschickst.

Deine eigene Intercom-Verbindung und eine mit dir geteilte Verbindung für denselben Arbeitsbereich lesen nicht beide dieselben Gespräche: Die geteilte Verbindung pausiert und ihre Gespräche werden jeweils einmal in deine Verbindung übernommen.

## Verbindung herstellen

1. Öffne im Dashboard **Verbindungen**, **Kunden** und dann Intercom. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und dann Intercom. Wenn du deinen eigenen Computer verwendest, musst du ihn zuerst mit deinem Konto koppeln.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Du kehrst dorthin zurück, wo du angefangen hast.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Hast du die Verbindung vor Dezember 2026 hergestellt? Intercom erlaubt The Machine möglicherweise noch nicht, Kontakte zu lesen. Deshalb wird bei einem Gespräch, das dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall wirst du in einer Aufgabe einmalig aufgefordert, die Verbindung **Neu verbinden**. Danach wird bei bereits übernommenen Gesprächen nach und nach auch der Kundenname angezeigt.

Wird der unbekannte Absender nach dem erneuten Verbinden immer noch angezeigt? Dann kannst du in diesem Arbeitsbereich keine Apps genehmigen. Bitte stattdessen einen Intercom-Admin, der Apps installieren kann, sich anzumelden.

Intercom wird immer als Arbeit eingestuft, und zwar für das Unternehmen, das im Namen des Arbeitsbereichs steht.

## Mit deiner Work Fleet teilen

Öffne unter **Fleet** deine Work Fleet, gehe zu **Geteilte Verbindungen** und wähle **Intercom teilen**. Prüfe die Namen und E-Mail-Adressen und wähle aus, wer Zugriff erhält. Drücke auf **Anmelden, um zu teilen**, melde dich beim selben Arbeitsbereich an und genehmige **The Machine (Read Only)**. Teammitglieder erhalten eine separate Anmeldung, die nur Lesezugriff bietet. Über deine eigene Verbindung kannst du weiterhin antworten. Wenn die Anmeldung mit Lesezugriff noch nicht verfügbar ist, wird die Freigabe aufgeschoben.

Teilst du bereits deine eigene Anmeldung? Öffne unter **Verbindungen** Intercom und wähle **Zu Lesezugriff wechseln**. Deine Teammitglieder können weiter lesen, während du dich anmeldest. Beim nächsten Abgleich ersetzen ihre Machines die alte Kopie. Um alte Kopien außerhalb von The Machine zu widerrufen, deinstalliere **The Machine** in Intercom und verbinde dein eigenes Konto erneut, damit Antworten wieder möglich sind.

Wenn jemand das Team verlässt oder du die Freigabe beendest, löscht die Machine dieser Person die geteilte Kopie. Um eine Anmeldung mit Lesezugriff in Intercom zu widerrufen, öffne **Einstellungen**, **Apps**, **Installierte Apps** und deinstalliere **The Machine (Read Only)**. Deine eigenen Antworten funktionieren weiterhin. Wenn du die Verbindung noch teilst, melde dich erneut an, damit deine Teammitglieder weiter lesen können.

Wenn du ein Token geteilt hast, das du in die CLI eingefügt hast, ersetze es durch ein Token aus einer eigenen App mit Lesezugriff, sobald jemand das Team verlässt. Widerrufe das alte Token in Intercom.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, dann Intercom und **Details**, und wähle anschließend **Trennen**. Die Verbindung liest dann nichts mehr. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## In Intercom deinstallieren

Öffne in Intercom Settings, Apps und Installed apps und entferne The Machine.
