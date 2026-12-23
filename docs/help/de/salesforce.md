---
title: Salesforce
area: connections
summary: Deals, Aufgaben und Aktivitäten aus Salesforce zu deinen Personen und Projekten. Wenn du die Funktion einschaltest, kann deine Machine dort Kontaktdaten aktuell halten.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## Was sie liest

Neue Deals sowie Deals, die in eine andere Phase wechseln oder deren Betrag sich ändert. Deine offenen Aufgaben, Anrufe und sonstigen als erledigt protokollierten Aufgaben samt Notizen sowie Meetings mit einer Beschreibung. Beim Verbinden die Daten der letzten 7 Tage, danach alle 15 Minuten neue Einträge.

Jeder Deal wird zu einem Projekt in deinem Graph. Die zugehörigen Kontakte erscheinen bei den jeweiligen Personen als Salesforce-Kontakte in deren Accounts.

## Was sie ändern kann

Nichts, bis du **Kontaktdaten aktualisieren** einschaltest. Deine Salesforce-Anmeldung bleibt auf deiner Machine.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup und gehe zu **Weitere Quellen**.
2. Öffne Salesforce und klicke auf **Salesforce verbinden**.
3. Melde dich bei Salesforce an und erlaube The Machine (von Salesflare).

Oder im Dashboard: **Verbindungen**, **Kunden**, wähle Salesforce aus und klicke auf **Mit Salesforce anmelden**. Auf deinem eigenen Computer musst du deine Machine zuerst mit deinem Konto koppeln.

Dein Salesforce-Benutzerkonto braucht API-Zugriff. Die meisten Editionen enthalten ihn.

## Kontaktdaten aktualisieren

Wenn deine Machine aktuellere Angaben zu einem deiner Salesforce-Kontakte kennt, kann sie den Kontakt dort aktualisieren: Berufsbezeichnung, Telefonnummer und den LinkedIn-Link, falls deine Organisation ein LinkedIn-Feld für Kontakte hat.

1. Öffne unter **Verbindungen** Salesforce und dann auf der Karte **Kontaktdaten aktualisieren**. Klicke anschließend auf **Zeigen, was sich ändern würde**.
2. Prüfe die Liste und klicke dann auf **Einschalten** oder **Nicht jetzt**.

Dabei gilt:

- Es werden nur Angaben berücksichtigt, die die Person selbst gemacht hat, etwa in ihrem LinkedIn- oder Slack-Profil, oder die du auf ihrer Seite eingetragen hast. Es wird nie etwas erraten.
- Die Angabe muss neuer sein als die letzte Änderung des Kontakts in Salesforce. Änderungen dort haben Vorrang.
- Es werden nur abweichende Felder aktualisiert, niemals leere. Die E-Mail-Adresse und der Account bleiben immer unverändert.
- Jede Änderung wird mit Datum auf der Seite der Person protokolliert.

Klicke auf **Ausschalten**, um die Funktion zu deaktivieren. Eine Verbindung, die deine Fleet teilt, kann nur Daten lesen.

## Entfernen

- Im Dashboard: Öffne **Verbindungen**, dann Salesforce und **Details**, und klicke auf **Trennen**. Bereits importierte Daten bleiben erhalten.
- Auf einer gehosteten Machine kannst du auch auf deiner Einrichtungsseite daneben auf **Entfernen** klicken.

## Zugriff in Salesforce widerrufen

Öffne in Salesforce deine persönlichen Einstellungen und dann „Connected Apps OAuth Usage“. Oder bitte deine Admin-Person, den Zugriff von The Machine zu widerrufen. Danach kann sie nichts mehr lesen oder ändern.
