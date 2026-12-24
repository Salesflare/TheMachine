---
title: Stripe
area: connections
summary: Fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abos. Die Verbindung liest nur Daten.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## Was sie liest

Ereignisse in deinem Stripe-Konto, bei denen du handeln musst: fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abos, jeweils mit dem zugehörigen Kunden. Die E-Mail-Adresse des Kunden ordnet das Ereignis der Person und ihrer Organisation im [Graph](graph.md) zu.

Bei einer fehlgeschlagenen Zahlung steht dabei, wofür sie war (eine erste Zahlung oder eine Verlängerung) und wann Stripe es erneut versucht. Warum die Karte abgelehnt wurde, steht dort nicht: Dieses Detail fehlt im Stripe-Ereignis. Öffne es in Stripe, um den Grund zu sehen.

In einem Stripe-Konto, das du selbst verbunden hast, wird eine fehlgeschlagene Zahlung zu einer Aufgabe, wenn Stripe es nicht erneut versucht, und ein Streitfall zu einer Aufgabe, wenn eine Antwort nötig ist. Mehrere kleinere Fälle können in einer Aufgabe zusammengefasst werden. Solange Stripe es noch einmal versucht oder sich bereits ein Teammitglied darum kümmert, sollte keine Aufgabe entstehen. Eine fehlgeschlagene Zahlung oder ein Streitfall markiert eine Aufgabe nie als erledigt. Bei einem Konto, das ein Teammitglied mit dir teilt, ist es dessen Aufgabe, sich darum zu kümmern.

Deine Machine liest alle 15 Minuten neue Ereignisse. Wenn du sie sofort lesen möchtest, drücke **Jetzt prüfen** unter **Aufgaben**.

## Was sie tun kann

In Stripe kann sie nichts tun. Sie erstattet nie Geld, versucht nie Zahlungen erneut und ändert nichts. Sie fordert nur Lesezugriff an. Stripe zeigt dir das, bevor du sie installierst.

## Verbindung herstellen

Melde dich ganz einfach mit Stripe an:

1. Im Dashboard: **Verbindungen**, **Kunden**, Stripe. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Stripe. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drücke **Mit Stripe anmelden**. Stripe fragt, welches Konto du verbinden möchtest, und zeigt dir, was The Machine lesen darf.
3. Drücke **Installieren**. Du kehrst zur vorherigen Seite zurück und Stripe ist verbunden.

Auf deinem eigenen Computer kannst du stattdessen einen eingeschränkten Schlüssel einfügen:

1. Erstelle in Stripe einen eingeschränkten Schlüssel mit Lesezugriff auf Events, Customers und Account und ohne Zugriff auf alles andere. Füge Lesezugriff auf Charges hinzu, wenn du sehen möchtest, von welchem Kunden ein Streitfall stammt.
2. Suche deine Konto-ID (acct_...) unter Einstellungen, Geschäftsdaten.
3. Öffne Stripe wie oben (oder führe `assistant connect stripe` aus), öffne **Oder einen eingeschränkten Schlüssel einfügen**, füge die Konto-ID und den Schlüssel ein und drücke **Verbinden**.

Auf deinem eigenen Computer wird dieses Formular direkt geöffnet, wenn die Anmeldung mit Stripe noch nicht verfügbar ist. In diesem Fall wird dir das unter Verbindungen angezeigt.

## Einmal für dein Team verbinden

In einer Work Fleet verbindet ein Inhaber oder Admin Stripe einmal und teilt es mit dem Team:

1. Verbinde Stripe auf deiner eigenen Machine (siehe oben). Im Kasten **Geteilte Verbindungen** auf dem Fleet-Tab findest du auch **Stripe verbinden**.
2. Öffne auf dem Fleet-Tab **Stripe teilen**. Alle sind ausgewählt. Wähle die Personen ab, die keinen Zugriff erhalten sollen. Drücke **Teilen**.

Danach können auch die Machines deiner Teammitglieder die Verbindung lesen. Unter Verbindungen siehst du, wer sie geteilt hat. Nur die Admins der Fleet können sie ändern oder beenden. Deine Machine erneuert den Zugriff stündlich. Ist sie ausgeschaltet, wird der Stripe-Zugriff für die anderen pausiert. Niemand erhält deine Anmeldedaten. Wenn du dich erneut mit Stripe anmeldest, bleibt die Verbindung geteilt. Mehr dazu: [Fleets](fleet.md).

Einen eingefügten Schlüssel geteilt? Teammitglieder haben möglicherweise noch Zugriff darauf. Wenn du dich mit Stripe anmeldest, kommt die Anmeldung zusätzlich zum Schlüssel hinzu und der Schlüssel bleibt geteilt. Um zu wechseln, drücke **Nicht mehr teilen**, widerrufe den Schlüssel in Stripe und teile dann die Anmeldung.

Wenn ein Teammitglied dasselbe Stripe-Konto auch selbst verbindet, wird es nur einmal gelesen. Die geteilte Verbindung bleibt ungenutzt.

Eine Stripe-Verbindung über einen Dienst, dessen Schlüssel auch andere Apps öffnet, lässt sich nicht teilen. Verbinde Stripe stattdessen direkt für das Team.

## Verbindung entfernen

- Im Dashboard: **Verbindungen**, öffne Stripe und wähle **Details** und dann **Trennen**. Bereits importierte Daten bleiben erhalten.
  Wenn du dasselbe Konto erneut verbindest, wird die Verbindung dort fortgesetzt, wo sie aufgehört hat. Es wird nichts doppelt importiert.
- Auf einer gehosteten Machine kannst du die Verbindung auch über **Entfernen** neben Stripe auf der Einrichtungsseite löschen.
- Mit einer Fleet geteilt? Beende die Freigabe zuerst über **Nicht mehr teilen** auf dem Fleet-Tab.

## Zugriff in Stripe widerrufen

- Anmeldung mit Stripe: Öffne in Stripe die Einstellungen und dann Installierte Apps. Deinstalliere The Machine. Der Zugriff endet sofort. Auf einer gehosteten Machine wird die Verbindung danach automatisch getrennt, in der Regel innerhalb weniger Minuten. Auf deinem eigenen Computer oder wenn du die Verbindung mit einer Fleet teilst, bleibt sie aufgeführt und fordert dich auf, dich erneut anzumelden, bis du sie trennst.
- Eingeschränkter Schlüssel: Öffne in Stripe Entwickler und dann API-Schlüssel. Lösche oder erneuere den Schlüssel.
