---
title: Stripe
area: connections
summary: Fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abos. Die Verbindung kann nur Daten lesen.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## Was die Verbindung liest

Ereignisse in deinem Stripe-Konto, um die du dich vielleicht kümmern musst: fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abos, jeweils mit dem zugehörigen Kunden. Die E-Mail-Adresse eines Kunden ordnet das Ereignis dieser Person und ihrer Organisation im [Graph](graph.md) zu.

Bei einer fehlgeschlagenen Zahlung wird angezeigt, wofür sie war (eine Erstzahlung oder eine Verlängerung) und wann Stripe es erneut versucht. Der Grund für die Ablehnung der Karte wird nicht angezeigt. Stripe lässt ihn im Ereignis aus. Öffne es in Stripe, um den Grund zu sehen.

In einem Stripe-Konto, das du selbst verbunden hast, wird eine fehlgeschlagene Zahlung zu einer Aufgabe, wenn Stripe es nicht erneut versucht, und ein Streitfall wird zu einer Aufgabe, wenn eine Antwort nötig ist. Mehrere kleine Fälle können in einer Aufgabe zusammengefasst werden. Solange Stripe es erneut versucht oder sich bereits ein Teammitglied darum kümmert, sollte keine Aufgabe dafür erstellt werden. Eine fehlgeschlagene Zahlung oder ein Streitfall markiert eine Aufgabe nie als erledigt. In einem Konto, das ein Teammitglied mit dir teilt, ist es an der Person, sich darum zu kümmern.

Deine Machine liest alle 15 Minuten neue Ereignisse. Wenn du sie sofort lesen lassen möchtest, klicke unter **Aufgaben** auf **Jetzt prüfen**.

## Was die Verbindung tun kann

In Stripe kann sie nichts tun. Sie erstattet nie Zahlungen, unternimmt keine weiteren Zahlungsversuche und ändert nichts. Sie fordert nur Lesezugriff an. Stripe zeigt dir das, bevor du sie installierst.

## Verbindung herstellen

Melde dich ganz einfach mit Stripe an:

1. Im Dashboard: **Verbindungen**, **Kunden**, Stripe. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Stripe. Auf deinem eigenen Rechner musst du deine Machine zuerst mit deinem Konto verbinden.
2. Klicke auf **Mit Stripe anmelden**. Stripe fragt, welches Konto du verbinden möchtest, und zeigt dir, was The Machine lesen darf.
3. Klicke auf **Installieren**. Du kehrst zur vorherigen Seite zurück und Stripe ist verbunden.

Auf deinem eigenen Rechner kannst du stattdessen einen eingeschränkten Schlüssel einfügen:

1. Erstelle in Stripe einen eingeschränkten Schlüssel mit Leseberechtigung für Events, Customers und Account sowie ohne Berechtigungen für alle anderen Bereiche. Füge Leseberechtigung für Charges hinzu, wenn du sehen möchtest, von welchem Kunden ein Streitfall stammt.
2. Suche unter Einstellungen, Geschäftsdaten nach deiner Konto-ID (acct_...).
3. Öffne Stripe wie oben (oder führe `assistant connect stripe` aus), öffne **Oder einen eingeschränkten Schlüssel einfügen**, füge die Konto-ID und den Schlüssel ein und klicke auf **Verbinden**.

Auf deinem eigenen Rechner teilt dir Verbindungen mit, wenn „Mit Stripe anmelden“ noch nicht verfügbar ist, und öffnet dann direkt dieses Formular.

## Einmal für dein Team verbinden

In einer Work Fleet kann ein Inhaber oder Admin Stripe einmal verbinden und mit dem Team teilen:

1. Verbinde Stripe auf deiner Machine (siehe oben). Im Feld **Geteilte Verbindungen** auf dem Fleet-Tab findest du auch **Stripe verbinden**.
2. Öffne auf dem Fleet-Tab „Stripe teilen“. Alle sind ausgewählt. Entferne die Auswahl bei allen, die keinen Zugriff haben sollen. Klicke auf **Teilen**.

Danach können auch die Machines deiner Teammitglieder Stripe lesen. Unter Verbindungen siehst du, wer die Verbindung geteilt hat. Nur die Admins der Fleet können sie ändern oder beenden. Deine Machine erneuert den Zugriff stündlich. Ist sie ausgeschaltet, wird der Stripe-Zugriff für die anderen pausiert. Niemand erhält deine Anmeldedaten. Wenn du dich erneut mit Stripe anmeldest, bleibt die Verbindung geteilt. Weitere Informationen findest du unter [Fleets](fleet.md).

Hast du einen eingefügten Schlüssel geteilt? Teammitglieder können ihn noch haben. Wenn du dich mit Stripe anmeldest, wird diese Anmeldemethode zusätzlich eingerichtet und der Schlüssel bleibt geteilt. Um zu wechseln, klicke auf **Nicht mehr teilen**, widerrufe den Schlüssel in Stripe und teile dann die Anmeldung.

Wenn ein Teammitglied dasselbe Stripe-Konto auch selbst verbindet, wird es nur einmal gelesen. Die geteilte Verbindung bleibt ungenutzt.

Stripe-Verbindungen über einen Dienst, bei dem ein Schlüssel auch andere Apps freischaltet, können nicht geteilt werden. Verbinde Stripe stattdessen direkt für dein Team.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Stripe und klicke auf **Details**, dann auf **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auf der Einrichtungsseite auch daneben auf **Entfernen** klicken.
- Wenn die Verbindung mit einer Fleet geteilt wird, klicke zuerst auf dem Fleet-Tab auf **Nicht mehr teilen**.

## Zugriff in Stripe widerrufen

- Anmeldung mit Stripe: Öffne in Stripe Einstellungen, Installierte Apps und deinstalliere The Machine. Der Zugriff endet sofort. Auf einer gehosteten Machine wird Stripe dann normalerweise innerhalb weniger Minuten automatisch getrennt. Auf deinem eigenen Rechner oder wenn du die Verbindung mit einer Fleet teilst, bleibt sie aufgeführt und fordert dich auf, dich erneut anzumelden, bis du sie trennst.
- Eingeschränkter Schlüssel: Öffne in Stripe Entwickler, API-Schlüssel und lösche oder rotiere den Schlüssel.
