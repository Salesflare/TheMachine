---
title: Einstellungen
area: settings
summary: Hier findest du alle Einstellungen: vom hellen Modus bis zu Sicherheit und Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: 62218b60d81798f7
---
Öffne **Einstellungen** über das Zahnrad oben. Die Tabs:

- **Konto**: Oben findest du **Deine Adressen** (Adressen, die als deine gelten) und **Abmelden**. Bei einer gehosteten Machine außerdem deinen Tarif, Rechnungen, Fleet, Freunde, Anmeldung und Daten sowie ganz unten **Tarif kündigen** und **Konto löschen**. Bei einer Machine auf deinem eigenen Computer, die mit dem Network gekoppelt ist: deine Fleet, dein Benutzername, Freunde und Anmeldung. Zu jedem Punkt führt ein Link zu diesem Bereich deines Kontos, wo du dich anmelden kannst. **Konto löschen** findest du ganz unten. Noch nicht gekoppelt? Oben findest du **Dem Network beitreten**. Mehr dazu unter [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, deine Fleet, Export und Import sowie die Version, die sie verwendet. Ohne Tab „Konto“ findest du **Dem Network beitreten** am Ende.
- **Sicherheit**: Standard oder Vorsichtig. Mehr dazu unter [Sicherheitsstufen](security-levels.md). Außerdem **Support-Zugriff**, solange er aktiviert ist: siehe [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: alles, was The Machine für dich getan hat, beginnend mit dem Neuesten. Mehr dazu unter [Aktivität](activity.md).
- **Benachrichtigungen**: Was dich wo erreicht und deine Arbeitszeiten. Mehr dazu unter [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und dein Schreibstil. Mehr dazu unter [Schreiben](writing.md).
- **Skills**: Anleitungen, denen deine Machine folgt. Mehr dazu unter [Skills](skills.md).
- **Apps**: Die Apps von The Machine für dein Handy und deinen Computer. Darunter findest du Claude, ChatGPT und andere KIs, die du verbunden hast, sowie die Berechtigungen der einzelnen Apps. Auf einem Computer werden die Desktop-Apps für Windows, Mac und Linux angezeigt. Für Windows und Linux gibt es **Herunterladen**, für Mac den **Mac App Store**. Die App für **Dieser Computer** ist gekennzeichnet. Mehr dazu unter [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KI-Assistentinnen verbinden](ai-connections.md).
- **Modell**: Die KI, die für dich liest und Entwürfe schreibt, und ihre Grenzen. Mehr dazu unter [Modell](model.md). Außerdem **Codex und Claude Code**: siehe [An Claude Code oder Codex übergeben](hand-to-agent.md). Weiter unten findest du auch **Suche nach Bedeutung**.

Tabs ohne Inhalte werden ausgeblendet.

## Allgemein

- **Sprache und Region**: Mit **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (24. Okt. oder 24.10.). **Zeitformat** bestimmt, ob die Uhrzeit im 12-Stunden-Format (2:05 PM) oder im 24-Stunden-Format (14:05) angezeigt wird. Aufgaben, Telegram, die Zusammenfassung und Fleet-Nachrichten richten sich nach beiden Einstellungen. Bei einer gehosteten Machine gilt zunächst die Zeitzone, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 oder Русский. Als Ausgangspunkt dient die Sprache deines Browsers. Sobald du eine Sprache auswählst, wechseln das Dashboard, die Hilfe, Benachrichtigungen, Telegram, die wöchentliche Zusammenfassung und die Aufgaben, die deine Machine schreibt, zu dieser Sprache. Ältere Texte bleiben unverändert. Deine Teammitglieder erhalten Fragen zu Fleet und Family in ihrer eigenen Sprache. Entwürfe an andere Personen bleiben in der Sprache des jeweiligen Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus**. Diese Einstellungen gelten nur für diesen Browser oder dieses Handy. Mehr dazu unter [App installieren und Benachrichtigungen einschalten](phone-app.md). Unter [Omarchy](omarchy.md) gibt es außerdem **Omarchy-Theme**.
- **Spracheingabe**: Wie deine gesprochenen Worte zu Text werden und welche Stimme Talk live verwendet. Mehr dazu unter [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: Der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: Mehr dazu unter [Teilregeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: Alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Mehr dazu unter [Auf einen anderen Computer übertragen](moving.md).
  - **Wissen für eine andere KI**: Was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Mehr dazu unter [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die deine Machine verwendet. Updates werden automatisch installiert. Wenn eine neuere Version für eine gehostete Machine bereitsteht, wird sie mit **Jetzt aktualisieren** sofort installiert. Das dauert ein paar Minuten. Deine Daten bleiben erhalten.

Auf deinem eigenen Computer installiert ein täglicher Timer unter Linux jede neue signierte Version. Mehr dazu unter [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

Unter **Einstellungen** und **Modell** findest du **Suche nach Bedeutung**. Damit findest du E-Mails, Nachrichten und Notizen anhand ihres Inhalts, nicht nur anhand ihrer Wörter. Bei einer gehosteten Machine übernimmt eine kleine KI direkt auf der Machine die Suche. Dabei werden keine Daten weitergegeben. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie über den Schalter einschalten. Sie benötigt etwa ein halbes Gigabyte Arbeitsspeicher und kann eine stark ausgelastete Machine verlangsamen. Ist sie ausgeschaltet, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach passenden Nachrichten.

Auf deinem eigenen Computer findest du die Funktion im Block `embeddings` in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, erledigst du einige Dinge dort in einem Terminal:

- Die Einstellungsdatei `config.json`: Hier findest du alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: Fügt eine Quelle hinzu, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten auf Telegram. Mehr dazu unter [Telegram](telegram.md).
- `assistant doctor`: Überprüft alles und gibt für jedes Problem eine Lösung aus.

## Deine Adressen

Hier findest du alle Adressen von dir, die deine Machine gefunden hat: deine Konten, Aliasse bei Gmail oder Outlook, deinen Kalender sowie deine Slack- und Intercom-Profile. E-Mails und Besprechungen von jeder dieser Adressen gelten als deine. Mit **Entfernen** kannst du Adressen löschen, die nicht dir gehören.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google Group gilt nie automatisch als deine. Bei Adressen, bei denen sich deine Machine nicht sicher ist, findest du sie unter **Vielleicht deine**. Wähle eine Option:

- **Meine: Nur ich beantworte sie**: Die Adresse gilt als deine. E-Mails an sie können zu deinen Aufgaben werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse gilt nicht als deine. E-Mails, die nur an diese Adresse gingen, führen bei dir zu keinen Aufgaben oder Entwürfen. Sie fließen aber weiterhin in den Graph ein.
- **Nicht meine**: Die Adresse gilt nicht als deine.

Entscheide danach, wer die Adresse heute beantwortet. Ein Team-Postfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Einstellung, sobald auch andere sie beantworten.

Mit **Ändern** in der jeweiligen Zeile kannst du die Einstellung später ändern. Deine eigene Anmeldeadresse gilt immer als deine.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co zusätzlich zu acme.com? Gib sie unter **Domains deiner Firma** ein und klicke auf **Hinzufügen**.

Personen unter diesen Domains gelten dann als Kolleginnen und Kollegen, nicht als Kundinnen oder Kunden. Ihre Unterhaltungen erscheinen nicht im Team Graph und dafür wird keine Organisation angelegt. Mit **Entfernen** kannst du eine Domain wieder löschen. Kostenlose E-Mail-Domains wie gmail.com kannst du nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **From** eines Entwurfs verwendet werden, wenn Gmail bestätigt, dass du damit senden kannst. Mehr dazu unter [Gmail](gmail.md#what-it-can-send).
