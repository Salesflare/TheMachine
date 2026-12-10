---
title: Intercom
area: connections
summary: Unterhaltungen mit Kunden in deinem Intercom-Workspace. The Machine antwortet erst, wenn du sendest, und zwar in deinem Namen.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 820cee3d0cd1a5e6
---
## Was gelesen wird

Unterhaltungen mit Kunden in deinem Intercom-Workspace: beim Verbinden die der letzten 7 Tage, danach neue Unterhaltungen, sobald sie eingehen. Außerdem wird gelesen, zu welchem Workspace und Teammitglied die Anmeldung gehört. Bei einer Unterhaltung, die dein Team begonnen hat, wird auch erfasst, an welchen Kunden sie ging, damit dessen Name angezeigt werden kann.

## Was möglich ist

Mit deinem eigenen **Mit Intercom anmelden** kann The Machine in einer Unterhaltung in deinem Namen antworten, aber erst, nachdem du bei genau diesem Text auf **Senden** gedrückt hast. The Machine weist keine Unterhaltungen zu, schließt sie nicht, versieht sie nicht mit Tags und schreibt keine Notizen. Wenn du dein eigenes Intercom mit deiner Fleet teilst, kannst du weiterhin antworten. Ein Intercom, das über deine Fleet mit dir geteilt wird, kann nur lesen.

## Aufgaben aus Intercom

Bei einer Aufgabe aus Intercom wird der Kunde angezeigt. Mit **Nachricht lesen** öffnest du die Unterhaltung. Im Menü **⋮** findest du **In Intercom öffnen**. Die Nachrichten sind nach Absender gruppiert: Der Kunde steht auf der einen Seite, dein Team und sein Bot auf der anderen. Das gilt auch, wenn ein Teammitglied oder eine Kampagne die Unterhaltung begonnen hat. Die Antwort wird in dieser Unterhaltung gesendet, außer du bittest um eine E-Mail.

Nur Unterhaltungen, die dir oder noch niemandem zugewiesen sind, werden zu Aufgaben. Wenn ein Teammitglied eine Unterhaltung in Intercom übernimmt, wird die zugehörige Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du das rückgängig machen. Bei einem Intercom, das mit dir geteilt wurde, gehören dir die Unterhaltungen, die dem Teammitglied zugewiesen sind, in dessen Namen du schreibst.

Eine Intercom-Aufgabe wird auch automatisch geschlossen, wenn jemand aus deinem Team die Unterhaltung in Intercom schließt oder darauf antwortet und der Kunde danach nicht mehr schreibt, sofern die Aufgabe nur eine Antwort verlangt hat. Das gilt auch, wenn du kurz vor dem Eingang der Aufgabe geantwortet hast, bevor The Machine deine Antwort gelesen hat. Eine Notiz, eine Zurückstellung oder die Antwort eines Bots zählt nicht.

Wenn deine Machine in Intercom nicht antworten kann, weil das Intercom nur zum Lesen mit dir geteilt wurde, Antworten nicht aktiviert sind oder keine Verbindung besteht, wird der Entwurf stattdessen per E-Mail gesendet. In der Aufgabe steht der Grund und du wirst gefragt: **Stattdessen per E-Mail senden?** Um in Intercom zu antworten, tippe in der Aufgabe auf **Eigenes Intercom verbinden** und melde dich an. Danach wird die Aufgabe erneut als Antwort in Intercom erstellt. Es wird nichts gesendet, bevor du es abschickst.

Dein eigenes Intercom und ein mit dir geteiltes Intercom für denselben Workspace lesen nicht beide dieselben Unterhaltungen: Das geteilte Intercom wird pausiert und die Unterhaltungen werden jeweils einmal in dein eigenes übernommen.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, **Kunden** und Intercom. Oder öffne auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup **Weitere Quellen** und Intercom. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke auf **Mit Intercom anmelden**.
3. Erlaube The Machine (von Salesflare) in Intercom. Danach kehrst du dorthin zurück, wo du angefangen hast.

Wenn du dich bei einem weiteren Workspace anmeldest, wird ein zweites Intercom-Konto hinzugefügt.

Hast du dich vor Dezember 2026 verbunden? Vielleicht kann Intercom The Machine noch nicht erlauben, Kontakte zu lesen. Dann wird bei einer Unterhaltung, die dein Team begonnen hat, „Unbekannter Absender“ angezeigt. In diesem Fall wirst du in einer Aufgabe einmalig aufgefordert, **Neu verbinden**. Danach wird bei den bereits importierten Unterhaltungen nach und nach auch der Name des Kunden angezeigt.

Wird der unbekannte Absender nach dem erneuten Verbinden weiterhin angezeigt? Dann kannst du in diesem Workspace keine Apps genehmigen. Bitte einen Intercom-Admin, der Apps installieren kann, sich stattdessen anzumelden.

Intercom wird immer als Arbeit eingestuft, und zwar für das Unternehmen, das in seinem Workspace genannt wird.

## Mit deiner Work Fleet teilen

Öffne unter **Fleet** deine Work Fleet, gehe zu **Geteilte Verbindungen** und wähle **Intercom teilen**. Prüfe die Namen und E-Mail-Adressen und wähle aus, wer Zugriff erhält. Drücke auf **Anmelden, um zu teilen**, melde dich im selben Workspace an und genehmige **The Machine (Read Only)**. Teammitglieder erhalten eine separate Anmeldung, mit der sie nur lesen können. Mit deiner eigenen Verbindung kannst du weiterhin antworten. Wenn die Anmeldung mit Lesezugriff noch nicht verfügbar ist, wird das Teilen zurückgestellt.

Teilst du bereits deine eigene Anmeldung? Öffne unter **Verbindungen** Intercom und wähle **Zu Lesezugriff wechseln**. Während du dich anmeldest, können Teammitglieder weiterhin lesen. Beim nächsten Synchronisieren ersetzen ihre Machines die alte Kopie. Um eine alte Kopie außerhalb von The Machine zu widerrufen, deinstalliere **The Machine** in Intercom und verbinde dein eigenes Konto erneut, damit du wieder antworten kannst.

Wenn jemand das Team verlässt oder du das Teilen beendest, löscht die Machine dieser Person die geteilte Kopie. Um eine Anmeldung mit Lesezugriff in Intercom zu widerrufen, gehe zu **Einstellungen**, **Apps**, **Installierte Apps** und deinstalliere **The Machine (Read Only)**. Deine eigenen Antworten funktionieren weiterhin. Wenn du weiterhin teilst, melde dich erneut an, damit Teammitglieder weiter lesen können.

Wenn du ein Token geteilt hast, das du in die CLI eingefügt hast, ersetze es durch ein Token aus einer eigens eingerichteten Nur-Lese-App, wenn jemand das Team verlässt. Widerrufe das alte Token in Intercom.

## Verbindung entfernen

- Öffne im Dashboard **Verbindungen**, dann Intercom und **Details**, und wähle **Trennen**. Danach werden keine Daten mehr gelesen. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf der Einrichtungsseite daneben auf **Entfernen** drücken.

## In Intercom deinstallieren

Öffne in Intercom **Einstellungen**, **Apps**, **Installierte Apps** und entferne The Machine.
