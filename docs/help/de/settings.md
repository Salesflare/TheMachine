---
title: Einstellungen
area: settings
summary: Hier findest du alle Einstellungen, von hellem Modus über Sicherheit bis zu deinem Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: 36a8792ad525d549
---
Öffne **Einstellungen** über das Zahnrad oben. Die Tabs:

- **Konto**: Oben findest du **Deine Adressen** (Adressen, die als deine gelten) und **Abmelden**. Auf einer gehosteten Machine außerdem deinen Tarif, Rechnungen, Backups, Fleet, Freund:innen, Anmeldung und Daten. Ganz unten findest du **Tarif kündigen** und **Konto löschen**. Auf einer Machine auf deinem eigenen Computer, die mit dem Network verbunden ist: deine Fleet, deinen Benutzernamen, Freund:innen und die Anmeldung. Zu jedem Bereich gibt es einen Link, der den entsprechenden Teil deines Kontos öffnet (melde dich dort an). **Konto löschen** findest du ganz unten. Noch nicht verbunden: **Dem Network beitreten** oben. Weitere Infos findest du unter [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, deine Fleet, Export und Import sowie die Version, die darauf läuft. Ohne Tab „Konto“ findest du **Dem Network beitreten** ganz unten.
- **Sicherheit**: Standard oder Vorsichtig. Weitere Infos findest du unter [Sicherheitsstufen](security-levels.md). Solange **Support-Zugriff** aktiviert ist, findest du hier auch weitere Infos unter [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: Alles, was The Machine für dich getan hat, neueste Einträge zuerst. Weitere Infos findest du unter [Aktivität](activity.md).
- **Benachrichtigungen**: Was dich wo erreicht und wann deine Arbeitszeiten sind. Weitere Infos findest du unter [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und dein Schreibstil. Weitere Infos findest du unter [Schreiben](writing.md).
- **Skills**: Anleitungen, an die sich deine Machine hält. Weitere Infos findest du unter [Skills](skills.md).
- **Apps**: Apps von The Machine für dein Handy und deinen Computer, danach Claude, ChatGPT und andere KIs, die du verbunden hast, und was jede davon tun darf. Auf einem Computer werden die Desktop-App für Windows, Mac und Linux angezeigt. Für Windows und Linux gibt es **Herunterladen**, für Mac den **Mac App Store**. Die App für **Dieser Computer** ist gekennzeichnet. Weitere Infos findest du unter [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KIs verbinden](ai-connections.md).
- **Modell**: Die KI, die für dich liest und Entwürfe schreibt, und ihre Grenzen. Weitere Infos findest du unter [Modell](model.md). Außerdem **Codex und Claude Code**: Weitere Infos findest du unter [An Claude Code oder Codex übergeben](hand-to-agent.md). Und weiter unten **Suche nach Bedeutung**.

Tabs ohne Inhalte werden ausgeblendet.

## Allgemein

- **Sprache und Region**: Mit **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (Oct 24 oder 24 Oct). Unter **Zeitformat** wählst du zwischen 12-Stunden-Format (2:05 PM) und 24-Stunden-Format (14:05). Aufgaben, Telegram, die Zusammenfassung und Fleet-Nachrichten richten sich nach beiden Einstellungen. Eine gehostete Machine übernimmt zunächst die Zeitzone, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: Englisch, Niederländisch, Französisch, Deutsch, Spanisch, Italienisch, Portugiesisch (Brasilien), 简体中文, 日本語, 한국어 oder Русский. Die Sprache wird zunächst anhand der Sprache deines Browsers festgelegt. Das Dashboard, die Hilfe, Benachrichtigungen, Telegram, der wöchentliche Rückblick und die Aufgaben, die deine Machine schreibt, wechseln sofort zu der Sprache, die du auswählst. Ältere Texte bleiben unverändert. Teammitglieder erhalten Fleet- und Family-Fragen in ihrer eigenen Sprache. Entwürfe für andere bleiben in der Sprache des Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus**, nur für diesen Browser oder dieses Handy. Weitere Infos findest du unter [App installieren und Benachrichtigungen einschalten](phone-app.md). Auf [Omarchy](omarchy.md) gibt es außerdem **Omarchy-Theme**. Von Mitte Dezember bis Anfang Januar kannst du mit **Festlicher Look** den Schnee und den Hut des Roboters ausschalten.
- **Spracheingabe**: Wie das, was du sagst, in Text umgewandelt wird, und welche Stimme Talk live verwendet. Weitere Infos findest du unter [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: Der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: Weitere Infos findest du unter [Teilregeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: Alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Weitere Infos findest du unter [Auf einen anderen Computer übertragen](moving.md).
  - **Wissen für eine andere KI**: Was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Weitere Infos findest du unter [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die auf deiner Machine läuft. Updates werden automatisch installiert. Wenn auf einer gehosteten Machine eine neuere Version verfügbar ist, kannst du sie mit **Jetzt aktualisieren** sofort installieren. Das dauert ein paar Minuten. Deine Daten bleiben erhalten.

Auf deinem eigenen Computer installiert ein nächtlicher Prozess jede neue signierte Version unter Linux, Windows und macOS. Wenn ein Update fehlschlägt oder mehr als eine Woche hinterherhinkt, weist dich eine Aufgabe darauf hin. Weitere Infos findest du unter [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

Unter **Einstellungen** > **Modell**. Damit findest du E-Mails, Nachrichten und Notizen nach ihrem Inhalt, nicht nur nach ihren Wörtern. Auf einer gehosteten Machine erledigt das eine kleine KI direkt auf der Machine. Dabei wird nichts irgendwohin gesendet. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie über den Schalter aktivieren. Sie benötigt etwa ein halbes Gigabyte Arbeitsspeicher, deshalb kann eine stark ausgelastete Machine langsamer werden. Ist die Funktion ausgeschaltet, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach passenden Nachrichten.

Auf deinem eigenen Computer ist es der Block `embeddings` in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, erledigst du einige Dinge dort in einem Terminal:

- Die Einstellungsdatei `config.json`: Alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: Füge eine Quelle hinzu, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten auf Telegram. Weitere Infos findest du unter [Telegram](telegram.md).
- `assistant doctor`: Überprüft alles und gibt für jedes Problem eine Lösung aus.

## Deine Adressen

Alle Adressen von dir, die die Machine gefunden hat: deine Konten, Aliasse für Gmail oder Outlook, dein Kalender sowie deine Profile bei Slack und Intercom. E-Mails und Termine von all diesen Adressen gelten als deine. Mit **Entfernen** kannst du eine Adresse entfernen, die nicht dir gehört.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google Group gilt nie von selbst als deine. Bei Adressen, bei denen sich die Machine nicht sicher ist, findest du sie unter **Vielleicht deine**. Wähle eine Option:

- **Meine: Nur ich beantworte sie**: Die Adresse gilt als deine. E-Mails an sie können zu deinen Aufgaben werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse gilt nicht als deine. E-Mails, die nur an diese Adresse gingen, führen bei dir zu keinen Aufgaben oder Entwürfen. Sie fließen aber weiterhin in den Graph ein.
- **Nicht meine**: Die Adresse gilt nicht als deine.

Entscheide danach, wer die Adresse heute beantwortet. Ein Team-Postfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Einstellung, sobald auch andere die Adresse beantworten.

Mit **Ändern** in der Zeile kannst du die Einstellung später ändern. Deine eigene Anmeldeadresse gilt immer als deine.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co neben acme.com? Gib sie unter **Domains deiner Firma** ein und klicke auf **Hinzufügen**.

Personen mit diesen Domains gelten dann als Kolleg:innen, nicht als Kund:innen: Ihre Threads erscheinen nicht im Team Graph, und es wird keine Organisation dafür angelegt. Mit **Entfernen** kannst du eine Domain wieder entfernen. Kostenlose E-Mail-Domains wie gmail.com lassen sich nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **From** für einen Entwurf verwendet werden, wenn Gmail bestätigt, dass du damit senden kannst. Weitere Infos findest du unter [Gmail](gmail.md#what-it-can-send).
