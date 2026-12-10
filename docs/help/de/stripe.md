---
title: Stripe
area: connections
summary: Fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abonnements. Die Verbindung liest nur Daten.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## Was die Verbindung liest

Ereignisse in deinem Stripe-Konto, die deine Aufmerksamkeit erfordern können: fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abonnements, jeweils mit dem zugehörigen Kunden. Die E-Mail-Adresse des Kunden verknüpft das Ereignis mit dieser Person und ihrer Organisation im [Graph](graph.md).

Bei einer fehlgeschlagenen Zahlung steht dabei, wofür sie gedacht war (eine erste Zahlung, eine Verlängerung) und wann Stripe es erneut versucht. Warum die Karte abgelehnt wurde, steht dort nicht: Dieses Detail fehlt im Stripe-Ereignis. Öffne es in Stripe, um den Grund zu sehen.

## Was die Verbindung kann

In Stripe kann sie nichts tun. Sie erstattet nie Zahlungen, versucht keine Zahlungen erneut und ändert nichts. Sie fordert nur Lesezugriff an. Stripe zeigt dir das an, bevor du sie installierst.

## Verbindung herstellen

Melde dich einfach bei Stripe an:

1. Im Dashboard: **Verbindungen**, **Kunden**, Stripe. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Stripe. Auf deinem eigenen Computer musst du zuerst dein Konto damit koppeln.
2. Wähle **Mit Stripe anmelden**. Stripe fragt, welches Konto du verbinden möchtest, und zeigt dir, worauf The Machine zugreifen darf.
3. Wähle **Installieren**. Du kehrst zur vorherigen Seite zurück und Stripe ist verbunden.

Auf deinem eigenen Computer kannst du stattdessen einen eingeschränkten Schlüssel einfügen:

1. Erstelle in Stripe einen eingeschränkten Schlüssel mit Lesezugriff auf Events, Customers und Account und ohne Zugriff auf alles andere.
2. Suche deine Konto-ID (acct_...) unter Einstellungen, Unternehmensdetails.
3. Öffne Stripe wie oben (oder führe `assistant connect stripe` aus), öffne **Oder einen eingeschränkten Schlüssel einfügen**, füge die Konto-ID und den Schlüssel ein und wähle **Verbinden**.

Wenn **Mit Stripe anmelden** auf deinem eigenen Computer noch nicht verfügbar ist, weist Verbindungen darauf hin und öffnet direkt dieses Formular.

## Einmal für dein Team verbinden

In einer Work Fleet kann ein Inhaber oder Admin Stripe einmal verbinden und für das Team freigeben:

1. Verbinde Stripe auf deiner eigenen Machine (siehe oben). Im Feld **Geteilte Verbindungen** auf dem Fleet-Tab findest du auch **Stripe verbinden**.
2. Öffne auf dem Fleet-Tab **Stripe teilen**. Alle sind ausgewählt. Hebe die Auswahl für Personen auf, die keinen Zugriff erhalten sollen. Wähle **Teilen**.

Danach können auch die Machines deiner Teammitglieder darauf zugreifen. Unter Verbindungen siehst du, wer die Verbindung geteilt hat. Nur die Admins der Fleet können sie ändern oder beenden. Deine Machine erneuert den Zugriff stündlich. Solange sie ausgeschaltet ist, ist Stripe bei den anderen pausiert. Deine Anmeldung selbst wird nicht geteilt. Wenn du dich erneut bei Stripe anmeldest, bleibt die Freigabe bestehen. Weitere Informationen: [Fleets](fleet.md).

Hast du einen eingefügten Schlüssel geteilt? Teammitglieder haben ihn möglicherweise noch. Wenn du dich bei Stripe anmeldest, wird die Anmeldung zusätzlich zum Schlüssel hinzugefügt und der Schlüssel bleibt geteilt. Um zu wechseln, wähle **Nicht mehr teilen**, widerrufe den Schlüssel in Stripe und teile dann die Anmeldung.

Wenn ein Teammitglied dasselbe Stripe-Konto auch selbst verbindet, wird es nur einmal gelesen. Die geteilte Verbindung bleibt ungenutzt.

Stripe-Verbindungen über einen Dienst, bei dem ein Schlüssel auch andere Apps öffnet, können nicht geteilt werden. Verbinde Stripe stattdessen direkt für das Team.

## Verbindung entfernen

- Im Dashboard: Öffne **Verbindungen**, wähle Stripe und dann **Details**. Wähle anschließend **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine wird für Stripe, bei dem du dich angemeldet hast, **Trennen ↗** angezeigt. Der Link öffnet deine Einrichtungsseite. Wähle dort daneben **Entfernen**.
- Wird Stripe mit einer Fleet geteilt, wähle zuerst auf dem Fleet-Tab **Nicht mehr teilen**.

## Zugriff in Stripe widerrufen

- Anmeldung mit Stripe: Öffne in Stripe Einstellungen, Installierte Apps und entferne The Machine.
- Eingeschränkter Schlüssel: Öffne in Stripe Developers, API-Schlüssel und lösche oder rotiere den Schlüssel.
