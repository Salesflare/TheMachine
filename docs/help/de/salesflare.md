---
title: Salesflare CRM
area: connections
summary: Konten, Kontakte und Deals, damit die Machine weiß, wer wichtig ist. Sie liest die Daten mit deinem API-Schlüssel.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 364dc0cd354a00f2
---
## Welche Daten gelesen werden

Deine Konten, Kontakte und Deals in Salesflare sowie der Feed jedes Kontos: E-Mails von Kolleginnen und Kollegen, bei denen du nicht dabei warst, und Meetings mit Notizen.

Im [Posteingang](inbox.md) wird eine E-Mail-Unterhaltung aus Salesflare unter dem Namen des Kunden angezeigt, zusammen mit dem Betreff, wie bei Gmail. Öffne die Unterhaltung, um die gesendeten Nachrichten zu lesen. Wenn die letzte E-Mail zu einer Aufgabe geführt hat, die als erledigt oder als nicht nötig markiert wurde, bleibt der Link in der Zeile erhalten. Aufgaben, die mit **Sieht erledigt aus** abgeschlossen werden, erscheinen nicht in der Zeile im Posteingang.

E-Mails behalten ihre Absatzabstände und einfachen Zeilenumbrüche. Zwischen der Signatur und der darunter zitierten Nachricht bleibt eine Leerzeile. Ältere E-Mails erhalten ihre Abstände zurück, wenn sie bei einem regulären Sync eingelesen werden.

## Was geändert werden kann

Nichts. (Auf deinem eigenen Computer kann die Einstellung `join_pipelines` dafür sorgen, dass die Machine dich zu Konten in ausgewählten Pipelines hinzufügt. Standardmäßig ist sie deaktiviert.)

## Verbinden

1. Öffne in Salesflare [Einstellungen, API-Schlüssel](https://app.salesflare.com/#/settings/apikeys) und erstelle einen Schlüssel.
2. Auf einer gehosteten Machine: Öffne deine Einrichtungsseite unter app.themachine.computer/setup, gehe zu **Weitere Quellen**, öffne Salesflare CRM, füge den Schlüssel ein und klicke auf **Verbinden**.
3. Im Dashboard: **Verbindungen**, **Kunden**, Salesflare CRM. Füge den Schlüssel ein und klicke auf **Verbinden**. Auf der Karte siehst du dann den Fortschritt.

## Sync-Details

Unter **Verbindungen**, **Kunden** zeigt Salesflare den Fortschritt an: die in diesem Durchlauf geprüften Konten, alle Konten, die übersprungen wurden, weil Salesflare zu langsam war, sowie alle Konten, auf die dein API-Schlüssel nicht zugreifen kann (**kein Zugriff**). Wenn ein Durchlauf Stunden dauert, wird angezeigt, dass er möglicherweise feststeckt.

Die Kacheln zeigen, wie viele Konten diese Woche eingelesen wurden und wie viele E-Mails und Meetings hinzugekommen sind.

Ein paar Konten ohne Zugriff sind kein Problem: Der Rest wird wie gewohnt eingelesen. Wenn dein API-Schlüssel auf kein einziges Konto zugreifen kann, zeigt die Karte **Braucht deine Hilfe** an: Verwende den Schlüssel eines Benutzers, der die Konten sehen kann. Mit einem neuen Schlüssel beginnt der Vorgang von vorn und die letzte Woche wird erneut eingelesen. Wenn Salesflare immer wieder eine Zeitüberschreitung verursacht, aber jeder erneute Versuch erfolgreich ist, wird angezeigt, dass Salesflare **zeitweise langsam** ist.

Wenn Salesflare den Feed-Zugriff für API-Schlüssel für dein Team nicht aktiviert hat, wird das auf der Karte angezeigt: Es kommen keine E-Mails oder Meetings hinzu, bis der Salesflare-Support den Zugriff aktiviert. Die Machine prüft am ersten Tag alle 10 Minuten erneut, danach etwa stündlich. Sobald es funktioniert, läuft alles automatisch weiter.

- **Stoppen**: Es kommen keine neuen Daten hinzu, bis du auf **Starten** klickst. Danach geht es an der bisherigen Stelle weiter.
- **Sync neu starten**: Beginnt von vorn und liest die letzte Woche erneut ein. Bereits eingelesene Daten gehen nicht verloren.
- **API-Schlüssel**: Öffnet die Seite für API-Schlüssel in Salesflare, auf der du einen neuen Schlüssel erstellen kannst.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Salesflare und klicke auf **Details** und dann auf **Trennen**. Bereits eingelesene Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** klicken.

## Zugriff in Salesflare widerrufen

Lösche den API-Schlüssel in Salesflare unter Einstellungen, API-Schlüssel.
