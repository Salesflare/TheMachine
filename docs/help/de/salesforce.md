---
title: Salesforce
area: connections
summary: Deals, Aufgaben und Aktivitäten aus Salesforce zu deinen Personen und Projekten. Wenn du das einschaltest, kann deine Machine dort Kontaktdaten aktuell halten.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## Was gelesen wird

Neue Deals sowie Deals, die in eine andere Phase wechseln oder deren Betrag sich ändert. Deine offenen Aufgaben, Anrufe und andere als erledigt protokollierte Aufgaben mit Notizen sowie Meetings mit einer Beschreibung. Beim Verbinden die Daten der letzten 7 Tage, danach alle 15 Minuten neue.

Jeder Deal wird zu einem Projekt in deinem Graph. Die dazugehörigen Kontakte erscheinen bei den jeweiligen Personen als Salesforce-Kontakte in ihrem Konto.

## Was geändert werden kann

Nichts, bis du **Kontaktdaten aktualisieren** einschaltest. Deine Salesforce-Anmeldedaten bleiben auf deiner Machine.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne Salesforce und klicke auf **Salesforce verbinden**.
3. Melde dich bei Salesforce an und erlaube The Machine (von Salesflare).

Oder im Dashboard: **Verbindungen**, **Kunden**, wähle Salesforce aus und klicke auf **Mit Salesforce anmelden**. Auf deinem eigenen Computer musst du zuerst dein Konto damit verknüpfen.

Dein Salesforce-Benutzerkonto braucht API-Zugriff. Die meisten Editionen bieten diesen Zugriff.

## Kontaktdaten aktualisieren

Wenn deine Machine neuere Angaben zu einem deiner Salesforce-Kontakte kennt, kann sie den Kontakt dort aktualisieren: Berufsbezeichnung, Telefonnummer und den LinkedIn-Link, sofern deine Organisation ein LinkedIn-Feld für Kontakte eingerichtet hat.

1. Öffne unter **Verbindungen** Salesforce und dann auf der Karte **Kontaktdaten aktualisieren**. Klicke anschließend auf **Zeigen, was sich ändern würde**.
2. Prüfe die Liste und klicke dann auf **Einschalten** oder **Nicht jetzt**.

Dabei gilt:

- Es werden nur Angaben verwendet, die die Person selbst gemacht hat, etwa in ihrem LinkedIn- oder Slack-Profil, oder die du auf ihrer Seite eingetragen hast. Es werden keine Vermutungen angestellt.
- Eine Angabe wird nur aktualisiert, wenn sie neuer ist als die letzte Änderung des Kontakts in Salesforce. Änderungen dort haben Vorrang.
- Es werden nur abweichende Felder aktualisiert, niemals leere. Die E-Mail-Adresse und das Konto werden nie geändert.
- Jede Änderung erscheint als datierter Eintrag auf der Seite der Person.

Klicke auf **Ausschalten**, um die Funktion zu deaktivieren. Eine von deiner Fleet geteilte Verbindung kann nur Daten lesen.

## Verbindung entfernen

- Im Dashboard: Öffne unter **Verbindungen** Salesforce und dann **Details**. Klicke anschließend auf **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine öffnet **Trennen ↗** deine Einrichtungsseite. Klicke dort daneben auf **Entfernen**.

## Zugriff in Salesforce widerrufen

Öffne in Salesforce deine persönlichen Einstellungen und dann „Connected Apps OAuth Usage“. Du kannst dich auch an deine Admins wenden. Widerrufe dort den Zugriff für The Machine. Danach kann sie nichts mehr lesen oder ändern.
