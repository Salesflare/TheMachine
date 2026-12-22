---
title: Einstellungen
area: settings
summary: Hier findest du alle Einstellungen, vom hellen Modus bis zu Sicherheit und Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: 849b22af0209212d
---
Öffne **Einstellungen** über das Zahnradsymbol oben. Die Tabs:

- **Konto**: Oben findest du **Deine Adressen** (Adressen, die als deine gelten) und **Abmelden**. Bei einer gehosteten Machine findest du hier außerdem deinen Tarif, Rechnungen, Backups, Fleet, Freunde, Anmeldung und Daten sowie ganz unten **Tarif kündigen** und **Konto löschen**. Bei einer Machine auf deinem eigenen Computer, die mit dem Network gekoppelt ist: deine Fleet, deinen Benutzernamen, Freunde und Anmeldung. Jeder dieser Einträge enthält einen Link zum entsprechenden Bereich deines Kontos, wo du dich anmelden kannst. Ganz unten findest du **Konto löschen**. Noch nicht gekoppelt? Oben findest du **Dem Network beitreten**. Weitere Infos findest du unter [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, deine Fleet, Export und Import sowie die Version, die sie verwendet. Ohne Tab „**Konto**“ findest du **Dem Network beitreten** ganz am Ende.
- **Sicherheit**: Standard oder Vorsichtig. Weitere Infos findest du unter [Sicherheitsstufen](security-levels.md). Solange **Support-Zugriff** aktiviert ist, findest du hier auch diese Einstellung. Weitere Infos findest du unter [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: Alles, was The Machine für dich getan hat, neueste zuerst. Weitere Infos findest du unter [Aktivität](activity.md).
- **Benachrichtigungen**: Was dich wo erreicht, und deine Arbeitszeiten. Weitere Infos findest du unter [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und dein Schreibstil. Weitere Infos findest du unter [Schreiben](writing.md).
- **Apps**: Die Apps von The Machine für dein Handy und deinen Computer, danach Claude, ChatGPT und andere KIs, die du verbunden hast, und was sie jeweils tun dürfen. Auf einem Computer werden die Desktop-App für Windows, Mac und Linux sowie **Herunterladen** für Windows und Linux und der **Mac App Store** für Mac angezeigt. Die App für **Dieser Computer** ist gekennzeichnet. Weitere Infos findest du unter [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KI-Assistentinnen verbinden](ai-connections.md).
- **Modell**: Die KI, die für dich liest und Entwürfe schreibt, und ihre Grenzen. Weitere Infos findest du unter [Modell](model.md). Hier findest du auch **Codex und Claude Code**. Weitere Infos findest du unter [An Claude Code oder Codex übergeben](hand-to-agent.md). Außerdem gibt es weiter unten **Suche nach Bedeutung**.

Ein Tab ohne Inhalte wird ausgeblendet.

## Allgemein

- **Sprache und Region**: Mit **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (Oct 24 oder 24 Oct). Unter **Zeitformat** kannst du zwischen der 12-Stunden-Anzeige (2:05 PM) und der 24-Stunden-Anzeige (14:05) wählen. Aufgaben, Telegram, die Zusammenfassung und Fleet-Nachrichten richten sich nach beiden Einstellungen. Bei einer gehosteten Machine wird zunächst die Zeitzone verwendet, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 oder Русский. Ausgangspunkt ist die Sprache deines Browsers. Das Dashboard, die Hilfe, Benachrichtigungen, Telegram, der Wochenrückblick und die Aufgaben, die deine Machine schreibt, wechseln sofort nach deiner Auswahl die Sprache. Ältere Texte bleiben unverändert. Deine Teammitglieder erhalten Fleet- und Family-Fragen in ihrer eigenen Sprache. Entwürfe an andere Personen bleiben in der Sprache des jeweiligen Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus**, nur für diesen Browser oder dieses Handy. Weitere Infos findest du unter [App installieren und Benachrichtigungen einschalten](phone-app.md). Unter [Omarchy](omarchy.md) findest du außerdem **Omarchy-Theme**. Von Mitte Dezember bis Anfang Januar kannst du mit **Festlicher Look** den Schnee und den Hut des Roboters ausschalten.
- **Spracheingabe**: Wie deine gesprochenen Worte in Text umgewandelt werden und welche Stimme Talk live verwendet. Weitere Infos findest du unter [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: Der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: Weitere Infos findest du unter [Sharing-Regeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: Alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Weitere Infos findest du unter [Auf einen anderen Computer übertragen](moving.md).
  - **Wissen für eine andere KI**: Was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Weitere Infos findest du unter [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die deine Machine verwendet. Updates werden automatisch installiert. Sobald eine neue Version für eine gehostete Machine verfügbar ist, installiert **Jetzt aktualisieren** sie sofort. Das dauert ein paar Minuten, und deine Daten bleiben erhalten. Über **Quellcode** kannst du den Code der verwendeten Version öffnen.

Auf deinem eigenen Computer installiert ein nächtlicher Prozess jede neue signierte Version unter Linux, Windows und macOS. Wenn ein Update fehlschlägt oder eine Woche hinterherhinkt, informiert dich eine Aufgabe. Weitere Infos findest du unter [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

In **Einstellungen** unter **Modell**. Damit findest du E-Mails, Nachrichten und Notizen nach ihrem Inhalt und nicht nur nach einzelnen Wörtern. Bei einer gehosteten Machine übernimmt das eine kleine KI direkt auf der Machine. Dabei werden keine Daten übertragen. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie mit dem Schalter aktivieren. Sie benötigt etwa ein halbes Gigabyte Arbeitsspeicher und kann eine ausgelastete Machine daher verlangsamen. Ist sie deaktiviert, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach passenden Nachrichten.

Auf deinem eigenen Computer findest du die Funktion im `embeddings`-Block in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, werden einige Dinge dort in einem Terminal erledigt:

- Die Einstellungsdatei `config.json`: alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: fügt eine Quelle hinzu, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten auf Telegram. Weitere Infos findest du unter [Telegram](telegram.md).
- `assistant doctor`: überprüft alles und gibt für jedes Problem eine Lösung aus.

## Deine Adressen

Alle Adressen von dir, die The Machine gefunden hat: deine Konten, Gmail- oder Outlook-Aliasse, dein Kalender sowie deine Slack- und Intercom-Profile. E-Mails und Termine von jeder dieser Adressen gelten als deine. Über **Entfernen** kannst du Adressen löschen, die nicht dir gehören.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google Group gilt nie automatisch als deine. Bei Adressen, bei denen sich The Machine nicht sicher ist, findest du sie unter **Vielleicht deine**. Wähle eine Option:

- **Meine: Nur ich beantworte sie**: Die Adresse gilt als deine. E-Mails an sie können zu deinen Aufgaben werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse gilt nicht als deine. E-Mails, die nur an diese Adresse gingen, führen bei dir zu keinen Aufgaben und Entwürfen. Sie fließen trotzdem in den Graph ein.
- **Nicht meine**: Die Adresse gilt nicht als deine.

Entscheide danach, wer die Adresse heute beantwortet. Ein Team-Postfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Auswahl, sobald auch andere sie beantworten.

Mit **Ändern** in der jeweiligen Zeile kannst du die Auswahl später ändern. Deine eigene Anmeldeadresse gilt immer als deine.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co neben acme.com? Gib sie unter **Domains deiner Firma** ein und wähle **Hinzufügen**.

Personen mit diesen Domains gelten dann als Kolleginnen und Kollegen, nicht als Kundschaft: Ihre Unterhaltungen erscheinen nicht im Team Graph, und es wird keine Organisation für sie angelegt. Mit **Entfernen** kannst du die Domain wieder löschen. Kostenlose E-Mail-Domains wie gmail.com lassen sich nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **From** für einen Entwurf verwendet werden, wenn Gmail bestätigt, dass du damit E-Mails senden kannst. Weitere Infos findest du unter [Gmail](gmail.md#what-it-can-send).
