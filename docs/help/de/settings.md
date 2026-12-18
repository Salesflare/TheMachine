---
title: Einstellungen
area: settings
summary: Hier findest du alle Einstellungen, von hellem Modus bis zu Sicherheit und Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: c9e8722fba2d64e1
---
Öffne **Einstellungen** über das Zahnrad oben. Die Tabs:

- **Konto**: Oben findest du **Deine Adressen** (die Adressen, die als deine gelten) und **Abmelden**. Bei einer gehosteten Machine außerdem deinen Tarif, Rechnungen, Sicherungen, Fleet, Freunde, Anmeldung und Daten. Ganz unten findest du **Tarif kündigen** und **Konto löschen**. Bei einer Machine auf deinem eigenen Computer, die mit dem Network verbunden ist: Fleet, Benutzername, Freunde und Anmeldung. Neben jedem Eintrag findest du einen Link, der den entsprechenden Bereich deines Kontos öffnet (dort meldest du dich an), und unten **Konto löschen**. Noch nicht verbunden: Oben findest du **Dem Network beitreten**. Siehe [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, dein Fleet, Export und Import sowie die Version, die darauf läuft. Ohne Tab „Konto“ findest du **Dem Network beitreten** ganz unten.
- **Sicherheit**: Standard oder Sorgfältig. Siehe [Sicherheitsstufen](security-levels.md). Außerdem **Support-Zugriff**, solange er aktiviert ist: siehe [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: Alles, was The Machine für dich getan hat, neueste Einträge zuerst. Siehe [Aktivität](activity.md).
- **Benachrichtigungen**: Was dich wo erreicht und deine Arbeitszeiten. Siehe [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und dein Schreibstil. Siehe [Schreiben](writing.md).
- **Skills**: Anleitungen, denen deine Machine folgt. Siehe [Skills](skills.md).
- **Apps**: Zuerst die Apps von The Machine für dein Handy und deinen Computer, dann Claude, ChatGPT und andere KIs, die du verbunden hast, und was sie jeweils tun dürfen. Am Computer werden die Desktop-App für Windows, Mac und Linux sowie **Herunterladen** für Windows und Linux und der **Mac App Store** für Mac angezeigt. Die App für **Dieser Computer** ist gekennzeichnet. Siehe [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KIs verbinden](ai-connections.md).
- **Modell**: Die KI, die für dich liest und Entwürfe schreibt, und ihre Grenzen. Siehe [Modell](model.md). Außerdem **Codex und Claude Code**: siehe [An Claude Code oder Codex übergeben](hand-to-agent.md). Und weiter unten **Suche nach Bedeutung**.

Tabs ohne Inhalte werden ausgeblendet.

## Allgemein

- **Sprache und Region**: Über **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (24. Okt. oder 24 Okt.). Mit **Zeitformat** wählst du zwischen der 12-Stunden-Anzeige (2:05 PM) und der 24-Stunden-Anzeige (14:05). Aufgaben, Telegram, die Zusammenfassung und Fleet-Nachrichten richten sich nach beidem. Eine gehostete Machine verwendet zunächst die Zeitzone, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 oder Русский. Standardmäßig wird die Sprache deines Browsers verwendet. Das Dashboard, die Hilfe, Benachrichtigungen, Telegram, die wöchentliche Zusammenfassung und die Aufgaben, die deine Machine erstellt, wechseln sofort nach deiner Auswahl die Sprache. Ältere Texte bleiben unverändert. Teammitglieder erhalten Fleet- und Family-Fragen in ihrer eigenen Sprache. Entwürfe für andere bleiben in der Sprache des jeweiligen Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus** gelten nur für diesen Browser oder dieses Handy. Siehe [App installieren und Benachrichtigungen einschalten](phone-app.md). Unter [Omarchy](omarchy.md) gibt es außerdem **Omarchy-Theme**.
- **Spracheingabe**: Wie deine Spracheingabe in Text umgewandelt wird und welche Stimme Talk live verwendet. Siehe [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: Der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: Siehe [Teilregeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: Alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Siehe [Auf einen anderen Computer übertragen](moving.md).
  - **Wissen für eine andere KI**: Was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Siehe [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die auf deiner Machine läuft. Updates werden automatisch installiert. Wenn bei einer gehosteten Machine eine neuere Version bereitsteht, installierst du sie mit **Jetzt aktualisieren** sofort. Das dauert ein paar Minuten. Deine Daten bleiben erhalten.

Auf deinem eigenen Computer installiert ein nächtlicher Job jede neue signierte Version unter Linux, Windows und macOS. Wenn ein Update fehlschlägt oder eine Woche hinterherhinkt, wird eine Aufgabe erstellt. Siehe [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

Unter **Einstellungen** findest du die Option **Modell**. Damit kannst du E-Mails, Nachrichten und Notizen nach ihrem Inhalt statt nur nach ihren Wörtern finden. Bei einer gehosteten Machine übernimmt das eine kleine KI direkt auf der Machine. Es werden keine Daten weitergegeben. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie über den Schalter aktivieren. Sie belegt etwa ein halbes Gigabyte, daher kann eine stark ausgelastete Machine langsamer werden. Ist sie deaktiviert, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach verwandten Nachrichten.

Auf deinem eigenen Computer findest du die Einstellung im Block `embeddings` in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, erledigst du einige Aufgaben dort in einem Terminal:

- Die Einstellungsdatei `config.json`: alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: eine Quelle hinzufügen, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten in Telegram. Siehe [Telegram](telegram.md).
- `assistant doctor`: prüft alles und gibt für jedes Problem eine Lösung aus.

## Deine Adressen

Alle Adressen von dir, die deine Machine gefunden hat: deine Konten, Gmail- oder Outlook-Aliase, dein Kalender sowie deine Slack- und Intercom-Profile. E-Mails und Termine von jeder dieser Adressen zählen als deine. Mit **Entfernen** kannst du eine Adresse entfernen, die nicht dir gehört.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google Group zählt nie von selbst. Bei Adressen, bei denen sich deine Machine nicht sicher ist, findest du sie unter **Vielleicht deine**. Wähle eine Option:

- **Meine: Nur ich beantworte sie**: Die Adresse zählt als deine. E-Mails an sie können zu deinen Aufgaben werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse zählt nicht als deine. E-Mails, die nur an diese Adresse gingen, erstellen keine Aufgaben oder Entwürfe für dich. Sie fließen aber weiterhin in den Graph ein.
- **Nicht meine**: Die Adresse zählt nicht als deine.

Entscheide danach, wer die Adresse aktuell beantwortet. Ein Teampostfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Einstellung, sobald auch andere darauf antworten.

Mit **Ändern** in der Zeile kannst du die Einstellung später wechseln. Deine eigene Anmeldeadresse gehört immer dir.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co neben acme.com? Gib sie unter **Domains deiner Firma** ein und klicke auf **Hinzufügen**.

Personen mit diesen Domains gelten dann als Kolleginnen und Kollegen, nicht als Kundinnen und Kunden: Ihre Unterhaltungen erscheinen nicht im Team Graph und es wird keine Organisation dafür angelegt. Mit **Entfernen** kannst du die Domain wieder löschen. Kostenlose E-Mail-Domains wie gmail.com lassen sich nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **From** eines Entwurfs verwendet werden, wenn Gmail bestätigt, dass du darüber senden kannst. Siehe [Gmail](gmail.md#what-it-can-send).
