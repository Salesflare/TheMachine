---
title: Stripe
area: connections
summary: Fehlgeschlagene Zahlungen, Anfechtungen, Kündigungen und große neue Abos. Deine Machine liest nur mit.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: cc1d97a4e09c2569
---
## Was sie liest

Ereignisse in deinem Stripe-Konto, um die du dich vielleicht kümmern musst: fehlgeschlagene Zahlungen, Anfechtungen, Kündigungen und große neue Abos, jeweils mit dem zugehörigen Kunden. Über die E-Mail-Adresse eines Kunden wird das Ereignis der Person und ihrer Organisation im [Graph](graph.md) zugeordnet.

Bei einer fehlgeschlagenen Zahlung steht, wofür sie gedacht war (eine erste Zahlung oder eine Verlängerung) und wann Stripe es erneut versucht. Der Grund für die Ablehnung der Karte steht dort nicht: Stripe lässt ihn im Ereignis aus. Öffne es in Stripe, um den Grund zu sehen.

In einem Stripe-Konto, das du selbst verbunden hast, wird eine fehlgeschlagene Zahlung zur Aufgabe, wenn Stripe es nicht erneut versucht. Eine Anfechtung wird zur Aufgabe, wenn eine Antwort erforderlich ist. Mehrere kleine Ereignisse können als eine Aufgabe eingehen. Solange Stripe es erneut versucht oder sich bereits ein Teammitglied darum kümmert, sollte keine Aufgabe dafür anfallen. Eine fehlgeschlagene Zahlung oder eine Anfechtung markiert eine Aufgabe nie als erledigt. In einem Konto, das ein Teammitglied mit dir teilt, ist es an diesem, sich darum zu kümmern.

Deine Machine liest alle 15 Minuten neue Ereignisse. Um sie sofort einzulesen, drücke **Jetzt prüfen** unter **Aufgaben**.

## Was sie tun kann

In Stripe kann sie nichts tun. Sie erstattet nie Zahlungen, versucht nie Zahlungen erneut und ändert nichts. Sie fordert nur Lesezugriff an. Stripe zeigt dir das, bevor du sie installierst.

## Verbinden

Melde dich ganz einfach mit Stripe an:

1. Im Dashboard: **Verbindungen**, **Kunden**, Stripe. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Stripe. Auf deinem eigenen Computer musst du zuerst deine Machine mit deinem Konto verbinden.
2. Drücke **Mit Stripe anmelden**. Stripe fragt, welches Konto du verbinden möchtest, und zeigt dir, was The Machine lesen darf.
3. Drücke **Installieren**. Du gelangst zurück zur vorherigen Seite und Stripe ist verbunden.

Auf deinem eigenen Computer kannst du stattdessen einen eingeschränkten Schlüssel einfügen:

1. Erstelle in Stripe einen eingeschränkten Schlüssel mit Leseberechtigung für Events, Customers und Account und ohne Berechtigungen für alles andere. Füge Leseberechtigung für Charges hinzu, damit du siehst, von welchem Kunden eine Anfechtung stammt.
2. Finde deine Konto-ID (acct_...) unter Settings, Business details.
3. Öffne Stripe wie oben beschrieben (oder führe `assistant connect stripe` aus), öffne **Oder einen eingeschränkten Schlüssel einfügen**, füge die Konto-ID und den Schlüssel ein und drücke **Verbinden**.

Auf deinem eigenen Computer sagt dir Connections Bescheid, wenn **Mit Stripe anmelden** noch nicht verfügbar ist, und öffnet direkt dieses Formular.

## Einmal für dein Team verbinden

In einer Work Fleet verbindet ein Inhaber oder Admin Stripe einmal und teilt es mit dem Team:

1. Verbinde Stripe auf deiner Machine (siehe oben). Im Feld **Geteilte Verbindungen** auf dem Fleet-Tab findest du auch **Stripe verbinden**.
2. Öffne auf dem Fleet-Tab **Stripe teilen**. Alle sind ausgewählt. Entferne das Häkchen bei allen, die keinen Zugriff bekommen sollen. Drücke **Teilen**.

Danach können auch die Machines deiner Teammitglieder die Daten lesen. Unter Connections siehst du, wer die Verbindung geteilt hat. Ändern oder beenden können sie nur die Admins der Fleet. Deine Machine erneuert den Zugriff stündlich. Wenn sie ausgeschaltet ist, wird der Stripe-Zugriff deiner Teammitglieder also pausiert. Niemand erhält deine Anmeldedaten. Wenn du dich erneut mit Stripe anmeldest, bleibt die Verbindung geteilt. Weitere Infos: [Fleets](fleet.md).

Hast du einen eingefügten Schlüssel geteilt? Deine Teammitglieder haben ihn vielleicht noch. Wenn du dich mit Stripe anmeldest, wird die Anmeldung zusätzlich zum Schlüssel hinzugefügt und der Schlüssel bleibt geteilt. Um zu wechseln, drücke **Nicht mehr teilen**, widerrufe den Schlüssel in Stripe und teile anschließend die Anmeldung.

Wenn ein Teammitglied dasselbe Stripe-Konto auch selbst verbindet, wird es nur einmal gelesen: Die geteilte Verbindung bleibt ungenutzt.

Eine Stripe-Verbindung über einen Dienst, dessen einzelner Schlüssel auch andere Apps öffnet, kann nicht geteilt werden. Verbinde Stripe stattdessen direkt für das Team.

## Entfernen

- Im Dashboard: **Verbindungen**, öffne Stripe, **Details** und dann **Trennen**. Bereits eingelesene Daten bleiben erhalten.
  Wenn du dasselbe Konto erneut verbindest, geht es an der bisherigen Stelle weiter: Nichts wird doppelt eingelesen.
- Auf einer gehosteten Machine kannst du es auch auf der Einrichtungsseite mit **Entfernen** daneben entfernen.
- Mit einer Fleet geteilt? Drücke zuerst **Nicht mehr teilen** auf dem Fleet-Tab.

## In Stripe widerrufen

- Mit Stripe angemeldet: Öffne in Stripe Settings, Installed apps und deinstalliere The Machine. Der Zugriff endet sofort. Auf einer gehosteten Machine wird Stripe anschließend automatisch getrennt, normalerweise innerhalb weniger Minuten. Auf deinem eigenen Computer oder wenn du die Verbindung mit einer Fleet teilst, bleibt sie aufgeführt und fordert dich auf, dich erneut anzumelden, bis du sie trennst.
- Eingeschränkter Schlüssel: Öffne in Stripe Developers, API keys und lösche oder rotiere den Schlüssel.
