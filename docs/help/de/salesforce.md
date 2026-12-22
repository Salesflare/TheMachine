---
title: Salesforce
area: connections
summary: Deals, Aufgaben und Aktivitäten aus Salesforce zu deinen Personen und Projekten. Wenn du die Option einschaltest, kann deine Machine dort Kontaktdaten aktualisieren.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## Was gelesen wird

Neue Deals sowie Deals, die in eine andere Phase wechseln oder deren Betrag sich ändert. Deine offenen Aufgaben, Anrufe und andere als erledigt protokollierte Aufgaben mit Notizen sowie Meetings mit Beschreibung. Beim Verbinden die Daten der letzten 7 Tage, danach alle 15 Minuten neue Einträge.

Jeder Deal wird zu einem Projekt in deinem Graph. Die zugehörigen Kontakte erscheinen bei den jeweiligen Personen als Salesforce-Kontakte in ihrem Account.

## Was geändert werden kann

Nichts, bis du **Kontaktdaten aktualisieren** einschaltest. Deine Salesforce-Anmeldedaten bleiben auf deiner Machine.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne Salesforce und wähle **Salesforce verbinden**.
3. Melde dich bei Salesforce an und erlaube The Machine (von Salesflare).

Oder im Dashboard: **Verbindungen**, **Kunden**, Salesforce auswählen und **Mit Salesforce anmelden** wählen. Auf deinem eigenen Computer musst du zuerst dein Konto damit verbinden.

Dein Salesforce-Benutzerkonto braucht API-Zugriff. Dieser ist in den meisten Editionen enthalten.

## Kontaktdaten aktualisieren

Wenn deine Machine neuere Angaben zu einem deiner Salesforce-Kontakte kennt, kann sie den Kontakt dort aktualisieren: Jobtitel, Telefonnummer und den LinkedIn-Link, wenn deine Salesforce-Organisation ein LinkedIn-Feld für Kontakte hat.

1. Öffne unter **Verbindungen** Salesforce und dann auf der Karte **Kontaktdaten aktualisieren**. Wähle anschließend **Zeigen, was sich ändern würde**.
2. Prüfe die Liste und wähle dann **Einschalten** oder **Nicht jetzt**.

Dabei gilt:

- Es werden nur Angaben verwendet, die die Person selbst gemacht hat, zum Beispiel in ihrem LinkedIn- oder Slack-Profil, oder die du auf ihrer Seite eingetragen hast. Es wird nie etwas geraten.
- Eine Angabe wird nur aktualisiert, wenn sie neuer ist als die letzte Änderung des Kontakts in Salesforce. Änderungen dort haben Vorrang.
- Es werden nur abweichende Felder aktualisiert, niemals leere. Die E-Mail-Adresse und der Account werden nie geändert.
- Jede Änderung wird als datierte Zeile auf der Seite der Person angezeigt.

Wähle **Ausschalten**, um die Aktualisierung zu beenden. Eine Verbindung, die deine Fleet teilt, liest nur Daten.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Salesforce, wähle **Details** und dann **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine öffnet **Trennen ↗** dort deine Einrichtungsseite. Wähle neben Salesforce **Entfernen**.

## Zugriff in Salesforce widerrufen

Öffne in Salesforce deine persönlichen Einstellungen und dann „Connected Apps OAuth Usage“, oder bitte deine Admin-Person darum, und widerrufe The Machine. Danach kann sie keine Daten mehr lesen oder ändern.
