---
title: Stripe
area: connections
summary: Fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abos. Deine Machine liest nur.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## Was deine Machine liest

Ereignisse in deinem Stripe-Konto, die deine Aufmerksamkeit brauchen könnten: fehlgeschlagene Zahlungen, Streitfälle, Kündigungen und große neue Abos, jeweils mit dem zugehörigen Kunden. Über die E-Mail-Adresse eines Kunden wird das Ereignis dieser Person und ihrer Organisation im [Graph](graph.md) zugeordnet.

Bei einer fehlgeschlagenen Zahlung steht dabei, wofür sie war, zum Beispiel für eine erste Zahlung oder eine Verlängerung, und wann Stripe es erneut versucht. Warum die Karte abgelehnt wurde, steht nicht dabei: Stripe lässt diese Angabe im Ereignis weg. Öffne es in Stripe, um den Grund zu sehen.

Deine Machine liest alle 15 Minuten neue Ereignisse. Damit sie sie sofort liest, drück auf **Jetzt prüfen** unter **Aufgaben**.

## Was deine Machine damit tun kann

Nichts in Stripe. Sie erstattet nie Zahlungen, versucht sie nicht erneut und ändert nichts. Sie fragt nur Lesezugriff an. Stripe zeigt dir das, bevor du sie installierst.

## Verbinden

Melde dich einfach mit Stripe an:

1. Im Dashboard: **Verbindungen**, **Kunden**, Stripe. Oder auf der Einrichtungsseite einer gehosteten Machine unter app.themachine.computer/setup: **Weitere Quellen**, Stripe. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.
2. Drück auf **Mit Stripe anmelden**. Stripe fragt, welches Konto du verbinden möchtest, und zeigt dir, was The Machine lesen darf.
3. Drück auf **Installieren**. Du kommst zurück zur vorherigen Seite und Stripe ist verbunden.

Auf deinem eigenen Computer kannst du stattdessen einen eingeschränkten Schlüssel einfügen:

1. Erstelle in Stripe einen eingeschränkten Schlüssel mit Lesezugriff auf Events, Customers und Account und ohne Zugriff auf alles andere.
2. Finde deine Konto-ID (acct_...) unter **Einstellungen**, **Unternehmensdetails**.
3. Öffne Stripe wie oben (oder führ `assistant connect stripe` aus), öffne **Oder einen eingeschränkten Schlüssel einfügen**, füge die Konto-ID und den Schlüssel ein und drück auf **Verbinden**.

Auf deinem eigenen Computer zeigt Verbindungen an, wenn „Mit Stripe anmelden“ noch nicht verfügbar ist, und öffnet direkt dieses Formular.

## Einmal für dein Team verbinden

In einer Work Fleet verbindet ein Inhaber oder Admin Stripe einmal und teilt den Zugriff mit dem Team:

1. Verbinde Stripe auf deiner Machine (siehe oben). Im Feld **Geteilte Verbindungen** auf dem Fleet-Tab findest du auch **Stripe verbinden**.
2. Öffne auf dem Fleet-Tab **Stripe teilen**. Alle Teammitglieder sind ausgewählt. Entferne die Auswahl bei allen, die keinen Zugriff haben sollen. Drück auf **Teilen**.

Danach können auch die Machines deiner Teammitglieder Stripe lesen. Unter Verbindungen siehst du, wer den Zugriff geteilt hat. Ändern oder beenden können ihn nur die Admins der Fleet. Deine Machine erneuert den Zugriff jede Stunde. Solange sie ausgeschaltet ist, pausiert der Stripe-Zugriff für die anderen. Niemand erhält deine Anmeldedaten. Wenn du dich erneut mit Stripe anmeldest, bleibt der Zugriff geteilt. Mehr dazu: [Fleets](fleet.md).

Hast du einen eingefügten Schlüssel geteilt? Teammitglieder könnten ihn noch haben. Wenn du dich mit Stripe anmeldest, wird diese Anmeldung zusätzlich geteilt und der Schlüssel bleibt ebenfalls geteilt. Zum Wechseln: **Nicht mehr teilen**, widerruf den Schlüssel in Stripe und teile dann die Anmeldung.

Wenn ein Teammitglied dasselbe Stripe-Konto selbst verbindet, wird es nur einmal gelesen: Die geteilte Verbindung bleibt ungenutzt.

Stripe, das über einen Dienst verbunden ist, dessen Schlüssel auch andere Apps öffnet, kann nicht geteilt werden. Verbinde Stripe stattdessen direkt für das Team.

## Entfernen

- Im Dashboard: Öffne **Verbindungen**, dann Stripe, **Details** und anschließend **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du Stripe auch über **Entfernen** daneben auf der Einrichtungsseite entfernen.
- Mit einer Fleet geteilt? Beende die Freigabe zuerst über **Nicht mehr teilen** auf dem Fleet-Tab.

## Zugriff in Stripe widerrufen

- Mit Stripe angemeldet: Öffne in Stripe **Einstellungen**, **Installierte Apps** und deinstalliere The Machine. Der Zugriff endet sofort. Auf einer gehosteten Machine wird Stripe danach automatisch getrennt, in der Regel innerhalb weniger Minuten. Auf deinem eigenen Computer oder wenn du den Zugriff mit einer Fleet teilst, bleibt Stripe in der Liste und deine Machine fordert dich erneut zur Anmeldung auf, bis du die Verbindung trennst.
- Eingeschränkter Schlüssel: Öffne in Stripe **Entwickler**, **API-Schlüssel** und lösche oder rotiere den Schlüssel.
