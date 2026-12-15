---
title: Intercom
area: connections
summary: Kundenunterhaltungen in deinem Intercom-Arbeitsbereich. Die KI antwortet erst, wenn du **Senden** drückst, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f20834e97e4f9f49
---
## Was gelesen wird

Kundenunterhaltungen in deinem Intercom-Arbeitsbereich: die letzten 7 Tage beim Verbinden und danach neue Unterhaltungen, sobald sie eingehen. Außerdem liest The Machine, zu welchem Arbeitsbereich und Teammitglied die Anmeldung gehört. Bei einer Unterhaltung, die dein Team begonnen hat, liest sie auch, an welchen Kunden sie ging, damit dessen Name angezeigt wird.

Der Posteingang und die Nachrichtenansicht lassen in jeder Sprechblase Abstand zwischen Absätzen, auch bei einer geteilten Verbindung mit Lesezugriff. Einzelne Zeilenumbrüche bleiben erhalten. Bei älteren Unterhaltungen wird der Abstand wiederhergestellt, sobald sie bei einer regulären Synchronisierung eingehen.

## Was möglich ist

Mit deinem eigenen **Mit Intercom anmelden** kann The Machine in einer Unterhaltung in deinem Namen antworten, aber erst, wenn du bei genau diesem Text auf **Senden** drückst. Sie weist nichts zu, schließt nichts, versieht nichts mit Tags und schreibt keine Notizen. Wenn du dein eigenes Intercom mit deiner Fleet teilst, bleiben deine Antworten erhalten. Ein Intercom, das über deine Fleet mit dir geteilt wurde, kann nur lesen.

Dateien im Entwurf werden mit der Antwort in derselben Unterhaltung gesendet: bis zu 10 Dateien mit insgesamt 18 MB. Öffne sie über die Aufgabe, bevor du sendest. Wenn Intercom eine Datei ablehnt, steht das in der Aufgabe und es wird nichts gesendet.

Diese Verbindung unterstützt keine Reaktionen auf Nachrichten.

## Aufgaben aus Intercom

Eine Aufgabe aus Intercom zeigt den Kunden an. Über **Nachricht lesen** wird die Unterhaltung geöffnet, und im Menü **⋮** findest du **In Intercom öffnen**. Jede Nachricht wird der Person zugeordnet, die sie geschrieben hat: Der Kunde steht auf der einen Seite, dein Team und dessen Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne die Unterhaltung begonnen hat. Die Antwort wird mit den zugehörigen Dateien in dieser Unterhaltung gesendet, sofern du nicht ausdrücklich um einen anderen Kanal bittest.

Eine Unterhaltung in einem geteilten Support-Posteingang bleibt beim Team, sofern sie dir nicht zugewiesen wurde, nach dir fragt oder ein Teammitglied sie an dich weitergibt. Wenn ein Teammitglied eine Unterhaltung in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Du kannst das mit **Rückgängig** rückgängig machen. Bei einem Intercom, das mit dir geteilt wurde, gehören dir die Unterhaltungen, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus dem Team die Unterhaltung in Intercom schließt oder darauf antwortet und der Kunde danach nichts mehr geschrieben hat, sofern die Aufgabe nur eine Antwort verlangte. Das gilt auch, wenn du geantwortet hast, kurz bevor die Aufgabe einging, also bevor The Machine deine Antwort gelesen hat. Eine Notiz, ein Zurückstellen oder die Antwort eines Bots zählt nicht.

Wenn deine Machine in Intercom nicht antworten kann, weil die Verbindung mit dir geteilt wurde und nur Lesezugriff hat, Antworten nicht aktiviert sind oder keine Verbindung besteht, wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht warum, und du wirst gefragt: **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Anschließend wird die Aufgabe als Antwort in Intercom neu erstellt. Nichts wird gesendet, bevor du es abschickst.

Dein eigenes Intercom und ein mit dir geteiltes Intercom für denselben Arbeitsbereich lesen nicht gleichzeitig: Das geteilte Intercom pausiert, und seine Unterhaltungen werden jeweils einmal in dein Intercom übernommen.

## Verbindung herstellen

1. Im Dashboard: **Verbindungen**, **Kunden**, Intercom. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Intercom. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke **Mit Intercom anmelden**.
3. Genehmige The Machine (von Salesflare) in Intercom. Du kehrst an den Ausgangspunkt zurück.

Wenn du dich bei einem anderen Arbeitsbereich anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Schon vor Dezember 2026 verbunden? Intercom erlaubt The Machine möglicherweise noch nicht, Kontakte zu lesen. Deshalb wird bei einer Unterhaltung, die dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall wirst du in einer Aufgabe einmalig gebeten, **Neu verbinden**. Danach wird bei den bereits übernommenen Unterhaltungen nach und nach auch der Name des Kunden angezeigt.

Wird der Name auch nach dem erneuten Verbinden nicht angezeigt? Dann kannst du in diesem Arbeitsbereich keine Apps genehmigen. Bitte einen Intercom-Admin, der Apps installieren kann, sich stattdessen anzumelden.

Intercom wird immer als Arbeit gezählt, und zwar für das Unternehmen, das im Namen des Arbeitsbereichs steht.

## Mit deiner Work Fleet teilen

Öffne unter **Fleet** deine Work Fleet, gehe zu **Geteilte Verbindungen** und wähle **Intercom teilen**. Prüfe die Namen und E-Mail-Adressen, um auszuwählen, wer Zugriff erhält. Drücke **Anmelden, um zu teilen**, melde dich beim selben Arbeitsbereich an und genehmige **The Machine (Nur Lesezugriff)**. Teammitglieder erhalten eine separate Anmeldung, die nur Lesezugriff hat. Deine eigene Verbindung kann weiterhin antworten. Wenn die Anmeldung mit Lesezugriff noch nicht verfügbar ist, wird die Freigabe zurückgestellt.

Teilst du bereits deine eigene Anmeldung? Öffne in **Verbindungen** Intercom und wähle **Zu Lesezugriff wechseln**. Teammitglieder können weiterlesen, während du dich anmeldest. Bei der nächsten Synchronisierung ersetzen ihre Machines die alte Kopie. Um alte Kopien außerhalb von The Machine zu widerrufen, deinstalliere **The Machine** in Intercom und verbinde dein eigenes Konto erneut, damit Antworten wieder möglich sind.

Wenn jemand das Team verlässt oder du die Freigabe beendest, löscht die Machine der Person ihre geteilte Kopie. Um eine Anmeldung mit Lesezugriff in Intercom zu widerrufen, gehe zu **Einstellungen**, **Apps**, **Installierte Apps** und deinstalliere **The Machine (Nur Lesezugriff)**. Deine eigenen Antworten funktionieren weiterhin. Wenn du die Verbindung noch teilst, melde dich erneut an, damit Teammitglieder weiterlesen können.

Wenn du ein Token geteilt hast, das du in die CLI eingefügt hast, ersetze es beim Ausscheiden eines Teammitglieds durch ein Token aus einer dedizierten App mit Lesezugriff. Widerrufe das alte Token in Intercom.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Intercom, gehe zu **Details** und wähle **Trennen**. Die Verbindung liest dann nichts mehr. Bereits übernommene Inhalte bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** drücken.

## In Intercom deinstallieren

Öffne in Intercom Einstellungen, Apps und Installierte Apps und entferne The Machine.
