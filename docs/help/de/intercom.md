---
title: Intercom
area: connections
summary: Kundengespräche in deinem Intercom-Arbeitsbereich. Sie antwortet erst, wenn du sendest, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 32c0d9170bd3d466
---
## Was sie liest

Kundengespräche in deinem Intercom-Arbeitsbereich: die letzten 7 Tage ab dem Zeitpunkt, an dem du die Verbindung herstellst, danach neue Gespräche, sobald sie eingehen. Außerdem liest sie, zu welchem Arbeitsbereich und Teammitglied die Anmeldung gehört. Bei einem Gespräch, das dein Team begonnen hat, liest sie auch, an welchen Kunden es ging, damit dessen Name angezeigt wird.

Der Posteingang und die Nachrichtenansicht lassen zwischen Absätzen in jeder Sprechblase Platz, auch bei einer schreibgeschützten Verbindung, die mit dir geteilt wurde. Einzelne Zeilenumbrüche bleiben erhalten. Bei älteren Gesprächen wird der Abstand wiederhergestellt, wenn sie bei einer regulären Synchronisierung eingehen.

## Was sie kann

Mit deiner eigenen **Anmeldung bei Intercom** kann sie in einem Gespräch in deinem Namen antworten, aber erst, nachdem du bei genau diesem Text auf „**Senden**“ drückst. Sie weist keine Gespräche zu, schließt sie nicht, versieht sie nicht mit Tags und schreibt keine Notizen. Wenn du deine eigene Intercom-Verbindung mit deiner Fleet teilst, bleiben deine Antworten erhalten. Eine Intercom-Verbindung, die über deine Fleet mit dir geteilt wurde, kann nur lesen.

Diese Verbindung unterstützt keine Reaktionen auf Nachrichten.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden an. Mit „**Nachricht lesen**“ öffnest du das Gespräch. Im Menü „**⋮**“ findest du außerdem „**In Intercom öffnen**“. Jede Nachricht steht unter dem Namen der Person, die sie geschrieben hat: der Kunde auf der einen Seite, dein Team und dessen Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne das Gespräch begonnen hat. Deine Antwort wird in diesem Gespräch gesendet, außer du bittest darum, stattdessen eine E-Mail zu senden.

Ein Gespräch im gemeinsamen Support-Posteingang bleibt beim Team, es sei denn, es wird dir zugewiesen, der Kunde bittet um dich oder ein Teammitglied übergibt es dir. Wenn ein Teammitglied ein Gespräch in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Du kannst sie mit „**Rückgängig**“ wiederherstellen. Bei einer Intercom-Verbindung, die mit dir geteilt wurde, sind deine Gespräche diejenigen, die dem Teammitglied zugewiesen wurden, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, sobald jemand aus dem Team das Gespräch in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du kurz vor dem Eingang der Aufgabe geantwortet hast, bevor **The Machine** deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nicht.

Wenn deine Machine nicht in Intercom antworten kann (weil die Verbindung nur Lesezugriff hat, Antworten nicht aktiviert sind oder sie nicht verbunden ist), wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht warum und du wirst gefragt: „**Stattdessen per E-Mail senden?**“ Um in Intercom zu antworten, tippe in der Aufgabe auf „**Eigenes Intercom verbinden**“ und melde dich an. Anschließend wird die Aufgabe erneut als Antwort in Intercom erstellt. Es wird nichts gesendet, bevor du es abschickst.

Deine eigene Intercom-Verbindung und eine geteilte Verbindung für denselben Arbeitsbereich lesen nicht gleichzeitig: Die geteilte Verbindung pausiert, und ihre Gespräche werden jeweils einmal in deine Verbindung übernommen.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du sie zuerst mit deinem Konto koppeln.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige **The Machine** (von Salesflare) in Intercom. Danach kehrst du dorthin zurück, wo du angefangen hast.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Hast du die Verbindung vor Dezember 2026 hergestellt? Möglicherweise lässt Intercom **The Machine** noch keine Kontakte lesen. Dann wird bei einem Gespräch, das dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall wirst du in einer Aufgabe einmalig gebeten, auf „**Neu verbinden**“ zu drücken. Danach wird bei den bereits übernommenen Gesprächen nach und nach auch der Name des Kunden angezeigt.

Wird der Absender nach dem erneuten Verbinden immer noch als unbekannt angezeigt? Dann kannst du in diesem Arbeitsbereich keine Apps genehmigen. Bitte stattdessen einen Intercom-Admin, der Apps installieren kann, sich anzumelden.

Intercom wird immer als Arbeit eingestuft, und zwar für das Unternehmen, das im Namen des Arbeitsbereichs steht.

## Mit deiner Work Fleet teilen

Öffne unter **Fleet** deine Work Fleet, gehe zu **Geteilte Verbindungen** und wähle **Intercom teilen**. Prüfe die Namen und E-Mail-Adressen und wähle aus, wer Zugriff erhält. Drücke auf „**Anmelden, um zu teilen**“, melde dich beim selben Arbeitsbereich an und genehmige **The Machine (Nur Lesezugriff)**. Teammitglieder erhalten eine separate Anmeldung, über die sie nur lesen können. Deine eigene Verbindung kann weiterhin antworten. Wenn die Anmeldung mit Lesezugriff noch nicht verfügbar ist, wird das Teilen erst später möglich.

Teilst du bereits deine eigene Anmeldung? Öffne unter **Verbindungen** Intercom und wähle **Zu Lesezugriff wechseln**. Teammitglieder können weiter lesen, während du dich anmeldest. Bei der nächsten Synchronisierung ersetzen ihre Machines die alte Kopie. Um alte Kopien außerhalb von **The Machine** zu widerrufen, deinstalliere **The Machine** in Intercom und verbinde deine eigene Verbindung erneut, damit du wieder antworten kannst.

Wenn jemand das Team verlässt oder du die Freigabe beendest, löscht dessen Machine die geteilte Kopie. Um eine Anmeldung mit Lesezugriff in Intercom zu widerrufen, gehe zu **Einstellungen**, **Apps**, **Installierte Apps** und deinstalliere **The Machine (Nur Lesezugriff)**. Deine eigenen Antworten funktionieren weiterhin. Wenn du die Verbindung noch teilst, melde dich erneut an, damit Teammitglieder weiter lesen können.

Wenn du ein Token geteilt hast, das du in der CLI eingefügt hast, ersetze es durch ein Token aus einer eigens dafür eingerichteten App mit Lesezugriff, wenn jemand das Team verlässt. Widerrufe das alte Token in Intercom.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Intercom, **Details** und dann **Trennen**. Die Verbindung liest dann nichts mehr. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben auf **Entfernen** drücken.

## In Intercom deinstallieren

Öffne in Intercom **Einstellungen**, **Apps**, **Installierte Apps** und entferne **The Machine**.
