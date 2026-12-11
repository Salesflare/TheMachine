---
title: Salesflare CRM
area: connections
summary: Accounts, Kontakte und Deals, damit deine Machine weiß, wer wichtig ist. Sie liest sie mit deinem API-Schlüssel ein.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## Welche Daten gelesen werden

Deine Accounts, Kontakte und Deals in Salesflare sowie der Feed jedes Accounts: E-Mails von Kolleginnen und Kollegen, bei denen du nicht im Verteiler warst, und Meetings mit Notizen.

Im [Posteingang](inbox.md) wird eine E-Mail-Unterhaltung aus Salesflare unter dem Namen des Kunden angezeigt, zusammen mit dem Betreff, wie bei Gmail. Öffne die Unterhaltung, um die gesendeten Nachrichten zu lesen. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder nicht nötig markiert wurde, bleibt der Link in der Zeile erhalten. Aufgaben mit dem Status **Sieht erledigt aus** werden nicht in der Zeile im Posteingang angezeigt.

## Was geändert werden kann

Nichts. (Auf deinem eigenen Computer kann die Einstellung `join_pipelines` dafür sorgen, dass du zu Accounts in ausgewählten Pipelines hinzugefügt wirst. Standardmäßig ist sie deaktiviert.)

## Verbinden

1. Öffne in Salesflare [Einstellungen, API-Schlüssel](https://app.salesflare.com/#/settings/apikeys) und erstelle einen Schlüssel.
2. Bei einer gehosteten Machine: Öffne deine Einrichtungsseite unter app.themachine.computer/setup, gehe zu **Weitere Quellen**, öffne Salesflare CRM, füge den Schlüssel ein und klicke auf **Verbinden**.
3. Im Dashboard: **Verbindungen**, **Kunden**, Salesflare CRM, füge den Schlüssel ein und klicke auf **Verbinden**. Auf der Karte siehst du dann den Fortschritt.

## Sync-Details

Unter **Verbindungen**, **Kunden** zeigt Salesflare den Fortschritt: die Accounts, die in dieser Runde geprüft wurden, die übersprungenen Accounts, weil Salesflare zu langsam war, und die Accounts, auf die dein API-Schlüssel nicht zugreifen kann (**kein Zugriff**). Wenn eine Runde stundenlang läuft, wird angezeigt, dass sie möglicherweise hängt.

Die Kacheln zeigen, wie viele Accounts diese Woche gelesen wurden und wie viele E-Mails und Meetings hinzugekommen sind.

Ein paar Accounts, auf die nicht zugegriffen werden kann, sind kein Problem: Der Rest wird wie gewohnt eingelesen. Wenn dein API-Schlüssel auf keinen einzigen Account zugreifen kann, wird auf der Karte **Braucht deine Hilfe** angezeigt. Verwende dann den Schlüssel eines Benutzers, der die Accounts sehen kann. Mit einem neuen Schlüssel wird von vorn begonnen und die letzte Woche erneut eingelesen. Wenn Salesflare immer wieder eine Zeitüberschreitung verursacht, aber jeder neue Versuch durchkommt, wird angezeigt, dass Salesflare **gelegentlich langsam** ist.

Wenn Salesflare den Feed-Zugriff für API-Schlüssel für dein Team nicht aktiviert hat, wird das auf der Karte angezeigt: Es werden keine E-Mails oder Meetings eingelesen, bis der Salesflare-Support den Zugriff aktiviert. Am ersten Tag wird alle 10 Minuten erneut geprüft, danach etwa einmal pro Stunde. Sobald es funktioniert, läuft alles automatisch weiter.

- **Stoppen**: Es kommen keine neuen Daten hinzu, bis du auf **Starten** klickst. Danach geht es an derselben Stelle weiter.
- **Sync neu starten**: Beginnt von vorn und liest die letzte Woche erneut ein. Bereits eingelesene Daten gehen nicht verloren.
- **API-Schlüssel**: Öffnet die Seite für API-Schlüssel in Salesflare, auf der du einen neuen Schlüssel erstellen kannst.

## Entfernen

- Im Dashboard: **Verbindungen**, öffne Salesflare, **Details** und dann **Trennen**. Bereits eingelesene Daten bleiben erhalten.
- Bei einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** klicken.

## Zugriff in Salesflare widerrufen

Lösche den API-Schlüssel in Salesflare unter Einstellungen, API-Schlüssel.
