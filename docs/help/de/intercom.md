---
title: Intercom
area: connections
summary: Kundengespräche in deinem Intercom-Arbeitsbereich. The Machine antwortet erst, wenn du sendest, und zwar als du.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 38d3034b60dcf990
---
## Was sie liest

Kundengespräche in deinem Intercom-Arbeitsbereich: die letzten 7 Tage beim Verbinden und danach neue Gespräche, sobald sie eingehen. Sie liest auch, zu welchem Arbeitsbereich und Teammitglied die Anmeldung gehört. Bei einem Gespräch, das dein Team begonnen hat, liest sie außerdem, an welchen Kunden es ging, damit dessen Name angezeigt wird.

Der Posteingang und die Nachrichtenansicht lassen in jeder Sprechblase Abstand zwischen Absätzen, auch bei einer schreibgeschützten Verbindung, die mit dir geteilt wurde. Einzelne Zeilenumbrüche bleiben erhalten. Bei älteren Gesprächen wird der Abstand wiederhergestellt, wenn sie über eine reguläre Synchronisierung eingehen.

## Was sie kann

Mit deinem eigenen **Mit Intercom anmelden** kann sie in einem Gespräch als du antworten, aber erst, nachdem du bei genau diesem Text auf **Senden** gedrückt hast. Sie weist nie Gespräche zu, schließt sie, versieht sie mit Tags oder schreibt Notizen. Wenn du dein eigenes Intercom mit deiner Fleet teilst, bleiben deine Antwortmöglichkeiten erhalten. Ein Intercom, das über deine Fleet mit dir geteilt wurde, kann nur lesen.

Dateien im Entwurf werden zusammen mit der Antwort im selben Gespräch gesendet: bis zu 10 Dateien, insgesamt höchstens 18 MB. Öffne sie über die Aufgabe, bevor du sendest. Wenn Intercom eine Datei ablehnt, steht das in der Aufgabe und es wird nichts gesendet.

Diese Verbindung unterstützt keine Nachrichtenreaktionen.

## Aufgaben aus Intercom

Eine Intercom-Aufgabe zeigt den Kunden an. Über **Nachricht lesen** öffnest du das Gespräch. Im Menü **⋮** findest du **In Intercom öffnen**. Jede Nachricht wird unter dem Namen der Person angezeigt, die sie geschrieben hat: der Kunde auf der einen Seite, dein Team und sein Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne das Gespräch begonnen hat. Die Antwort wird in diesem Gespräch gesendet, mitsamt den Dateien, es sei denn, du bittest eindeutig um einen anderen Kanal.

Ein Gespräch in einem gemeinsamen Support-Posteingang bleibt beim Team, es sei denn, es wurde dir zugewiesen, der Kunde bittet um dich oder ein Teammitglied übergibt es dir. Wenn ein Teammitglied ein Gespräch in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Bei einem Intercom, das mit dir geteilt wurde, sind deine Gespräche diejenigen, die dem Teammitglied zugewiesen sind, als das du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus dem Team das Gespräch in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du kurz vor dem Eingang der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nicht.

Wenn deine Machine nicht in Intercom antworten kann (weil die Verbindung schreibgeschützt mit dir geteilt wurde, Antworten nicht aktiviert sind oder keine Verbindung besteht), wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht der Grund, und sie fragt **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Danach wird die Aufgabe als Antwort in Intercom neu erstellt. Es wird nichts gesendet, bevor du es abschickst.

Dein eigenes Intercom und ein mit dir geteiltes Intercom für denselben Arbeitsbereich lesen nicht beide mit: Das geteilte Intercom wartet, und seine Gespräche werden jeweils einmal in dein eigenes übernommen.

## Verbinden

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke auf **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Du kehrst dorthin zurück, wo du angefangen hast.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Schon vor Dezember 2026 verbunden? Intercom erlaubt The Machine möglicherweise noch nicht, Kontakte zu lesen. Dann wird bei einem Gespräch, das dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall wirst du in einer Aufgabe einmalig gebeten, auf **Neu verbinden** zu drücken. Danach wird bei bereits importierten Gesprächen nach und nach auch der Name des Kunden angezeigt.

Wird der Absender nach dem erneuten Verbinden immer noch als unbekannt angezeigt? Dann kannst du in diesem Arbeitsbereich keine Apps genehmigen. Bitte einen Intercom-Admin, der Apps installieren kann, sich stattdessen anzumelden.

Intercom wird immer als Arbeit eingestuft, und zwar für das Unternehmen, das im Namen des Arbeitsbereichs steht.

## Mit deiner Work Fleet teilen

Öffne in **Fleet** deine Work Fleet, gehe zu **Geteilte Verbindungen** und wähle **Intercom teilen**. Prüfe die Namen und E-Mail-Adressen und wähle aus, wer Zugriff erhält. Drücke auf **Anmelden, um zu teilen**, melde dich beim selben Arbeitsbereich an und genehmige **The Machine (Read Only)**. Teammitglieder erhalten eine separate Anmeldung, über die sie nur lesen können. Deine eigene Verbindung kann weiterhin antworten. Wenn die schreibgeschützte Anmeldung noch nicht verfügbar ist, wird das Teilen aufgeschoben.

Teilst du bereits deine eigene Anmeldung? Öffne in **Verbindungen** Intercom und wähle **Zu Lesezugriff wechseln**. Teammitglieder können weiter mitlesen, während du dich anmeldest. Ihre Machines ersetzen die alte Kopie bei der nächsten Synchronisierung. Um eine alte Kopie außerhalb von The Machine zu widerrufen, deinstalliere **The Machine** in Intercom und verbinde dein eigenes Konto erneut, damit du wieder antworten kannst.

Wenn jemand die Fleet verlässt oder du die Freigabe beendest, löscht die betreffende Machine ihre geteilte Kopie. Um eine schreibgeschützte Anmeldung in Intercom zu widerrufen, gehe zu **Einstellungen**, **Apps**, **Installierte Apps** und deinstalliere **The Machine (Read Only)**. Deine eigenen Antworten funktionieren weiterhin. Wenn du die Verbindung noch teilst, melde dich erneut an, damit Teammitglieder weiter mitlesen können.

Wenn du ein Token geteilt hast, das du in die CLI eingefügt hast, ersetze es beim Ausscheiden eines Teammitglieds durch ein Token aus einer eigens dafür eingerichteten schreibgeschützten App. Widerrufe das alte Token in Intercom.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Intercom, **Details** und dann **Trennen**. Die Verbindung liest dann nichts mehr. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du stattdessen auf der Einrichtungsseite daneben auf **Entfernen** drücken.

## In Intercom deinstallieren

Öffne in Intercom die Einstellungen, Apps und installierten Apps und entferne The Machine.
