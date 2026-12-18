---
title: Einstellungen
area: settings
summary: Hier findest du alle Einstellungen, vom hellen Modus über die Sicherheit bis zu deinem Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: 67bbd4f54042fb32
---
Öffne über das Zahnrad oben **„Einstellungen“**. Die Tabs:

- **Konto**: Ganz oben findest du **Deine Adressen** (Adressen, die als deine gelten) und **Abmelden**. Bei einer gehosteten Machine findest du hier auch deinen Tarif, Rechnungen, Fleet, Freund:innen, Anmeldung und Daten. **Tarif kündigen** und **Konto löschen** stehen ganz unten. Bei einer Machine auf deinem eigenen Computer, die mit dem Network verbunden ist, findest du hier Fleet, Benutzernamen, Freund:innen und Anmeldung. Jeder Eintrag hat einen Link, der den entsprechenden Bereich deines Kontos öffnet, wo du dich anmeldest. **Konto löschen** steht ganz unten. Noch nicht verbunden? Oben findest du **Dem Network beitreten**. Siehe [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, deine Fleet, Export und Import sowie die installierte Version. Ohne Tab „Konto“ findest du **Dem Network beitreten** ganz unten.
- **Sicherheit**: Standard oder Vorsichtig. Siehe [Sicherheitsstufen](security-levels.md). Außerdem **Support-Zugriff**, solange er aktiviert ist: siehe [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: Alles, was The Machine für dich getan hat, beginnend mit dem Neuesten. Siehe [Aktivität](activity.md).
- **Benachrichtigungen**: Was dich wo erreicht und deine Arbeitszeiten. Siehe [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und wie du schreibst. Siehe [Schreiben](writing.md).
- **Skills**: Anleitungen, an die sich deine Machine hält. Siehe [Skills](skills.md).
- **Apps**: Die Apps von The Machine für dein Handy und deinen Computer sowie Claude, ChatGPT und andere KIs, die du verbunden hast, und was sie jeweils tun dürfen. Auf einem Computer werden auch die Desktop-App für Windows, Mac und Linux angezeigt, mit **Herunterladen** für Windows und Linux und dem **Mac App Store** für Mac. Die App für **Dieser Computer** ist gekennzeichnet. Siehe [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KI-Assistentinnen verbinden](ai-connections.md).
- **Modell**: Die KI, die deine Inhalte liest und Entwürfe schreibt, und ihre Grenzen. Siehe [Modell](model.md). Außerdem **Codex und Claude Code**: siehe [An Claude Code oder Codex übergeben](hand-to-agent.md). Und weiter unten **Suche nach Bedeutung**.

Ein Tab ohne Inhalt wird ausgeblendet.

## Allgemein

- **Sprache und Region**: Mit **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (24. Okt. oder 24. Okt.). Mit **Zeitformat** wählst du zwischen 12-Stunden- (2:05 PM) und 24-Stunden-Format (14:05). Aufgaben, Telegram, die Zusammenfassung und Nachrichten von Fleet richten sich nach beiden Einstellungen. Bei einer gehosteten Machine wird zunächst die Zeitzone verwendet, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 oder Русский. Standardmäßig wird die Sprache deines Browsers verwendet. Das Dashboard, die Hilfe, Benachrichtigungen, Telegram, der Wochenrückblick und die Aufgaben, die deine Machine schreibt, wechseln sofort nach deiner Auswahl die Sprache. Ältere Texte bleiben unverändert. Deine Teammitglieder erhalten Fleet- und Family-Fragen in ihrer eigenen Sprache. Entwürfe an andere bleiben in der Sprache des jeweiligen Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus**. Diese Einstellungen gelten nur für diesen Browser oder dieses Handy. Siehe [App installieren und Benachrichtigungen einschalten](phone-app.md). Auf [Omarchy](omarchy.md) gibt es außerdem **Omarchy-Theme**.
- **Spracheingabe**: Wie deine Spracheingabe in Text umgewandelt wird und welche Stimme Talk live verwendet. Siehe [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: Der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: Siehe [Teilregeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: Alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Siehe [Auf einen anderen Computer übertragen](moving.md).
  - **Wissen für eine andere KI**: Was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Siehe [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die auf deiner Machine läuft. Updates werden automatisch installiert. Wenn auf einer gehosteten Machine eine neuere Version bereitsteht, installiert **Jetzt aktualisieren** sie sofort. Das dauert ein paar Minuten, und deine Daten bleiben erhalten.

Auf deinem eigenen Computer installiert ein nächtlicher Job jede neue signierte Version auf Linux, Windows und macOS. Wenn ein Update fehlschlägt oder eine Woche zurückliegt, bekommst du eine Aufgabe dazu. Siehe [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

Unter **„Einstellungen“** findest du **Modell**. Damit findet deine Machine E-Mails, Nachrichten und Notizen nach ihrem Inhalt, nicht nur anhand der verwendeten Wörter. Auf einer gehosteten Machine erledigt das eine kleine KI direkt auf der Machine. Dabei werden keine Daten weitergegeben. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie mit dem Schalter aktivieren. Sie benötigt etwa ein halbes Gigabyte Arbeitsspeicher und kann eine stark ausgelastete Machine deshalb verlangsamen. Ist sie deaktiviert, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach relevanten Nachrichten.

Auf deinem eigenen Computer ist es der `embeddings`-Block in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, werden einige Dinge dort in einem Terminal erledigt:

- Die Einstellungsdatei `config.json`: alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: Füge eine Quelle hinzu, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten auf Telegram. Siehe [Telegram](telegram.md).
- `assistant doctor`: Überprüft alles und gibt für jedes Problem eine Lösung aus.

## Deine Adressen

Alle Adressen von dir, die deine Machine gefunden hat: deine Konten, Aliasse in Gmail oder Outlook, dein Kalender sowie deine Profile in Slack und Intercom. E-Mails und Termine von all diesen Adressen gelten als deine. **Entfernen** wählst du für Adressen, die nicht dir gehören.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google Group gilt nie automatisch als deine. Bei Adressen, bei denen sich deine Machine nicht sicher ist, findest du unter **Vielleicht deine** eine Auswahl. Wähle eine Option:

- **Meine: Nur ich beantworte sie**: Die Adresse gilt als deine. E-Mails an sie können zu Aufgaben für dich werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse gehört nicht zu dir. E-Mails, die nur an diese Adresse gingen, führen bei dir zu keinen Aufgaben oder Entwürfen. Sie fließen trotzdem in den Graph ein.
- **Nicht meine**: Die Adresse gilt nicht als deine.

Entscheide danach, wer die Adresse heute beantwortet. Ein Team-Postfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Auswahl, sobald auch andere sie beantworten.

Mit **Ändern** in der jeweiligen Zeile kannst du die Auswahl später anpassen. Deine eigene Anmeldeadresse gilt immer als deine.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co zusätzlich zu acme.com? Gib sie unter **Domains deiner Firma** ein und klicke auf **Hinzufügen**.

Personen mit diesen Domains gelten dann als Kolleg:innen, nicht als Kund:innen: Ihre Unterhaltungen erscheinen nicht im Team Graph, und dafür wird keine Organisation angelegt. Mit **Entfernen** kannst du eine Domain wieder löschen. Kostenlose E-Mail-Domains wie gmail.com lassen sich nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **Von** für einen Entwurf verwendet werden, wenn Gmail bestätigt, dass du damit E-Mails senden kannst. Siehe [Gmail](gmail.md#what-it-can-send).
