---
title: Einstellungen
area: settings
summary: Hier findest du alle Einstellungen, vom hellen Modus bis zu Sicherheit und Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: 5e07aafff603877a
---
Öffne **Einstellungen** über das Zahnrad oben. Die Tabs:

- **Konto**: Oben findest du **Deine Adressen** (Adressen, die als deine gelten) und **Abmelden**. Bei einer gehosteten Machine findest du ganz unten außerdem deinen Tarif, Rechnungen, Backups, Fleet, Freunde, Anmeldung und Daten sowie **Tarif kündigen** und **Konto löschen**. Bei einer Machine auf deinem eigenen Computer, die mit dem Network verbunden ist, findest du deine Fleet, deinen Benutzernamen, Freunde und die Anmeldung. Neben jedem Punkt gibt es einen Link, der den entsprechenden Bereich deines Kontos öffnet (melde dich dort an). **Konto löschen** steht ganz unten. Noch nicht verbunden? Oben findest du **Dem Network beitreten**. Siehe [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, deine Fleet, Export und Import sowie die installierte Version. Ohne Tab „Konto“ steht **Dem Network beitreten** ganz am Ende.
- **Sicherheit**: Standard oder Vorsichtig. Siehe [Sicherheitsstufen](security-levels.md). Außerdem **Support-Zugriff**, solange er aktiviert ist: siehe [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: Alles, was The Machine für dich getan hat, zuerst das Neueste. Siehe [Aktivität](activity.md).
- **Benachrichtigungen**: Was dich wo erreicht und deine Arbeitszeiten. Siehe [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und dein Schreibstil. Siehe [Schreiben](writing.md).
- **Apps**: Zuerst The Machines Apps für dein Handy und deinen Computer, dann Claude, ChatGPT und andere verbundene KIs sowie die Berechtigungen der einzelnen Apps. Auf einem Computer werden die Desktop-App für Windows, Mac und Linux, **Herunterladen** für Windows und Linux sowie der **Mac App Store** für Mac angezeigt. Die App für **Dieser Computer** ist gekennzeichnet. Siehe [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KIs verbinden](ai-connections.md).
- **Modell**: Die KI, die für dich liest und Entwürfe schreibt, und ihre Grenzen. Siehe [Modell](model.md). Außerdem **Codex und Claude Code**: siehe [An Claude Code oder Codex übergeben](hand-to-agent.md). Und weiter unten **Suche nach Bedeutung**.

Tabs ohne Inhalte werden ausgeblendet.

## Allgemein

- **Sprache und Region**: Unter **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (24. Okt. oder 24.10.). Unter **Zeitformat** wählst du zwischen 12-Stunden- (2:05 PM) und 24-Stunden-Format (14:05). Aufgaben, Telegram, die Zusammenfassung und Fleet-Nachrichten richten sich nach beiden Einstellungen. Bei einer gehosteten Machine gilt zunächst die Zeitzone, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 oder Русский. Standardmäßig wird die Sprache deines Browsers verwendet. Das Dashboard, die Hilfe, Benachrichtigungen, Telegram, die wöchentliche Zusammenfassung und die Aufgaben, die deine Machine schreibt, wechseln sofort nach deiner Auswahl die Sprache. Ältere Texte bleiben unverändert. Teammitglieder erhalten Fleet- und Family-Fragen in ihrer eigenen Sprache. Entwürfe an andere Personen bleiben in der Sprache des jeweiligen Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus** gelten nur für diesen Browser oder dieses Handy. Siehe [App installieren und Benachrichtigungen einschalten](phone-app.md). Auf [Omarchy](omarchy.md) gibt es außerdem **Omarchy-Theme**. Von Mitte Dezember bis Anfang Januar kannst du mit **Festlicher Look** den Schnee und den Hut des Roboters ausschalten.
- **Spracheingabe**: Wie deine Spracheingabe in Text umgewandelt wird und welche Stimme Talk live verwendet. Siehe [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: Der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: Siehe [Sharing-Regeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: Alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Siehe [Auf einen anderen Computer umziehen](moving.md).
  - **Wissen für eine andere KI**: Was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Siehe [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die auf deiner Machine läuft. Updates werden automatisch installiert. Wenn für eine gehostete Machine eine neuere Version verfügbar ist, installierst du sie mit **Jetzt aktualisieren** sofort. Das dauert ein paar Minuten. Deine Daten bleiben erhalten. Über **Quellcode** öffnest du den Code der Version, die du verwendest.

Auf deinem eigenen Computer installiert ein nächtlicher Prozess jedes neue signierte Release für Linux, Windows und macOS. Wenn ein Update fehlschlägt oder mehr als eine Woche zurückliegt, wirst du durch eine Aufgabe darauf hingewiesen. Siehe [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

Unter **Einstellungen** > **Modell**. Damit findest du E-Mails, Nachrichten und Notizen nach ihrem Inhalt und nicht nur nach einzelnen Wörtern. Bei einer gehosteten Machine erledigt das eine kleine KI direkt auf der Machine. Dabei werden keine Daten übertragen. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie über den Schalter aktivieren. Sie belegt etwa ein halbes Gigabyte, deshalb kann eine stark ausgelastete Machine langsamer werden. Wenn die Funktion deaktiviert ist, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach passenden Nachrichten.

Auf deinem eigenen Computer ist sie der `embeddings`-Block in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, werden einige Dinge dort in einem Terminal erledigt:

- Die Einstellungsdatei `config.json`: Hier stehen alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: Füge eine Quelle hinzu, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten auf Telegram. Siehe [Telegram](telegram.md).
- `assistant doctor`: Überprüft alles und gibt für jedes Problem eine Lösung aus. Solange die eigene Engine von The Machine läuft, zeigt sie außerdem nur in Zahlen an, wie viel sie erledigt hat, was fehlgeschlagen ist und, falls du OpenClaw verwendest, was OpenClaw erledigt hat.

## Deine Adressen

Alle Adressen von dir, die deine Machine gefunden hat: deine Konten, Gmail- oder Outlook-Aliase, dein Kalender sowie deine Slack- und Intercom-Profile. E-Mails und Termine von jeder dieser Adressen gelten als deine. **Entfernen** löscht eine Adresse, die nicht dir gehört.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google-Gruppe gilt nie automatisch als deine. Bei Adressen, bei denen sich deine Machine nicht sicher ist, findest du unter **Vielleicht deine** diese Auswahl:

- **Meine: Nur ich beantworte sie**: Die Adresse gilt als deine. E-Mails an sie können zu deinen Aufgaben werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse gilt nicht als deine. E-Mails, die nur an diese Adresse gesendet wurden, erstellen keine Aufgaben oder Entwürfe für dich. Sie fließen aber weiterhin in den Graph ein.
- **Nicht meine**: Die Adresse gilt nicht als deine.

Wähle die Option danach aus, wer die Adresse aktuell beantwortet. Ein Team-Postfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Auswahl, sobald auch andere darauf antworten.

Mit **Ändern** in der Zeile kannst du die Auswahl später wechseln. Deine eigene Anmeldeadresse gehört immer dir.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co neben acme.com? Gib sie unter **Domains deiner Firma** ein und klicke auf **Hinzufügen**.

Personen mit diesen Domains gelten dann als Kolleginnen und Kollegen, nicht als Kundschaft. Ihre Unterhaltungen erscheinen nicht im Team Graph, und dafür wird keine Organisation erstellt. Mit **Entfernen** kannst du eine Domain wieder löschen. Kostenlose E-Mail-Domains wie gmail.com lassen sich nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **Von** für einen Entwurf verwendet werden, wenn Gmail bestätigt, dass du über diese Adresse senden kannst. Siehe [Gmail](gmail.md#what-it-can-send).
