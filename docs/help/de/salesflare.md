---
title: Salesflare CRM
area: connections
summary: Konten, Kontakte und Deals, damit deine Machine weiß, wer wichtig ist. Sie liest sie mithilfe deines API-Schlüssels.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## Was gelesen wird

Deine Konten, Kontakte und Deals in Salesflare sowie der Feed jedes Kontos: E-Mails von Kolleginnen und Kollegen, bei denen du nicht dabei warst, und Besprechungen mit Notizen.

Im [Posteingang](inbox.md) wird ein E-Mail-Verlauf aus Salesflare unter dem Namen des Kunden aufgeführt und zeigt wie in Gmail den Betreff. Öffne den Verlauf, um zu lesen, was gesendet wurde.

## Was geändert werden kann

Nichts. (Auf deinem eigenen Computer kann die Einstellung `join_pipelines` dafür sorgen, dass du zu Konten in ausgewählten Pipelines hinzugefügt wirst. Sie ist standardmäßig deaktiviert.)

## Verbinden

1. Öffne in Salesflare [Einstellungen, API-Schlüssel](https://app.salesflare.com/#/settings/apikeys) und erstelle einen Schlüssel.
2. Auf einer gehosteten Machine: Öffne deine Einrichtungsseite unter app.themachine.computer/setup, gehe zu **Weitere Quellen**, öffne Salesflare CRM, füge den Schlüssel ein und klicke auf **Verbinden**.
3. Im Dashboard: **Verbindungen**, **Kunden**, Salesflare CRM. Füge den Schlüssel ein und klicke auf **Verbinden**. Auf der Karte wird dann der Fortschritt angezeigt.

## Sync-Details

Unter **Verbindungen**, **Kunden** zeigt Salesflare den Fortschritt an: die in diesem Durchlauf geprüften Konten, alle übersprungenen Konten, weil Salesflare zu langsam war, und alle Konten, auf die dein API-Schlüssel nicht zugreifen kann (**ohne Zugriff**). Dauert ein Durchlauf mehrere Stunden, wird angezeigt, dass er möglicherweise hängt.

Die Kacheln zeigen, wie viele Konten diese Woche gelesen wurden und wie viele E-Mails und Besprechungen hinzugekommen sind.

Einige Konten ohne Zugriff sind kein Problem: Der Rest wird wie gewohnt synchronisiert. Kann dein API-Schlüssel auf gar kein Konto zugreifen, zeigt die Karte **Braucht deine Hilfe** an: Verwende den Schlüssel eines Nutzers, der die Konten sehen kann. Mit einem neuen Schlüssel wird von vorn begonnen und die letzte Woche erneut gelesen. Wenn bei Salesflare immer wieder Zeitüberschreitungen auftreten, jeder erneute Versuch aber erfolgreich ist, wird Salesflare als **gelegentlich langsam** angezeigt.

Hat Salesflare den Feed-Zugriff für API-Schlüssel in deinem Team nicht aktiviert, wird das auf der Karte angezeigt: Es werden keine E-Mails oder Besprechungen synchronisiert, bis der Salesflare-Support den Zugriff aktiviert. Die Verbindung wird am ersten Tag alle 10 Minuten und danach etwa einmal pro Stunde erneut geprüft. Sobald sie funktioniert, läuft die Synchronisierung automatisch weiter.

- **Stoppen**: Es werden keine neuen Daten synchronisiert, bis du auf **Starten** klickst. Danach geht es an der bisherigen Stelle weiter.
- **Sync neu starten**: Beginnt von vorn und liest die letzte Woche erneut. Bereits synchronisierte Daten gehen nicht verloren.
- **API-Schlüssel**: Öffnet die API-Schlüssel-Seite von Salesflare, um einen neuen Schlüssel zu erstellen.

## Verbindung entfernen

- Im Dashboard: **Verbindungen** öffnen, Salesflare auswählen, auf **Details** und dann auf **Trennen** klicken. Bereits synchronisierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** klicken.

## Zugriff in Salesflare widerrufen

Lösche den API-Schlüssel in Salesflare unter Einstellungen, API-Schlüssel.
