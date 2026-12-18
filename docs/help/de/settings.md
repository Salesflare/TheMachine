---
title: Einstellungen
area: settings
summary: Wo du die einzelnen Einstellungen findest, vom hellen Modus bis zu Sicherheit und Konto.
covers: settings:general
code: dashboard.html
order: 1
translated: 25c91cae69b14b0e
---
Öffne **Einstellungen** über das Zahnrad oben. Die Tabs:

- **Konto**: Oben findest du **Deine Adressen** (Adressen, die als deine gelten) und **Abmelden**. Bei einer gehosteten Machine außerdem deinen Tarif, Rechnungen, Backups, Fleet, Freunde, Anmeldung und Daten. **Tarif kündigen** und **Konto löschen** findest du ganz unten. Bei einer Machine auf deinem eigenen Computer, die mit dem Network verbunden ist: deine Fleet, deinen Benutzernamen, Freunde und Anmeldung. Jeder Punkt enthält einen Link, der den entsprechenden Bereich deines Kontos öffnet, in dem du dich anmelden kannst. **Konto löschen** findest du ganz unten. Noch nicht verbunden: Oben findest du **Dem Network beitreten**. Siehe [Tarife und Abrechnung](plans-and-billing.md).
- **Allgemein**: Sprache und Region, dieses Gerät, Spracheingabe, der Browser deiner Machine, deine Fleet, Export und Import sowie die Version, die sie ausführt. Ohne Tab „Konto“ findest du **Dem Network beitreten** ganz am Ende.
- **Sicherheit**: Standard oder Vorsichtig. Siehe [Sicherheitsstufen](security-levels.md). Außerdem **Support-Zugriff**, solange er aktiviert ist: siehe [Support kontaktieren](get-support.md#support-access).
- **Aktivität**: alles, was The Machine für dich getan hat, neuestes zuerst. Siehe [Aktivität](activity.md).
- **Benachrichtigungen**: welche Benachrichtigungen dich wo erreichen und deine Arbeitszeiten. Siehe [Benachrichtigungen](notifications.md) und [Arbeitszeiten](work-hours.md).
- **Schreiben**: Signaturen und dein Schreibstil. Siehe [Schreiben](writing.md).
- **Apps**: zuerst die Apps von The Machine für dein Handy und deinen Computer, dann Claude, ChatGPT und andere KIs, die du verbunden hast, und was sie jeweils tun dürfen. Auf einem Computer werden die Desktop-Apps für Windows, Mac und Linux angezeigt. Für Windows und Linux gibt es **Herunterladen**, für Mac den **Mac App Store**. Die App für **Dieser Computer** ist gekennzeichnet. Siehe [Die mobile App](mobile-app.md), [Die Desktop-App](desktop-app.md) und [Andere KIs verbinden](ai-connections.md).
- **Modell**: die KI, die für dich liest und Entwürfe schreibt, und ihre Grenzen. Siehe [Modell](model.md). Außerdem **Codex und Claude Code**: siehe [An Claude Code oder Codex übergeben](hand-to-agent.md). Und weiter unten **Suche nach Bedeutung**.

Ein Tab ohne Inhalt wird ausgeblendet.

## Allgemein

- **Sprache und Region**: Über **Region** legst du fest, wie Datumsangaben, Uhrzeiten und Zahlen angezeigt werden (24. Okt. oder 24. Okt.). Mit **Zeitformat** wählst du zwischen dem 12-Stunden-Format (2:05 PM) und dem 24-Stunden-Format (14:05). Aufgaben, Telegram, die Zusammenfassung und Nachrichten von Fleet richten sich nach beiden Einstellungen. Bei einer gehosteten Machine wird zunächst die Zeitzone verwendet, die du bei der Anmeldung ausgewählt hast.
- **Sprache**: English, Nederlands, Français, Deutsch, Español, Italiano, Português (Brasil), 简体中文, 日本語, 한국어 oder Русский. Die Sprache richtet sich zunächst nach der Sprache deines Browsers. Dashboard, Hilfe, Benachrichtigungen, Telegram, die wöchentliche Zusammenfassung und die Aufgaben, die deine Machine schreibt, wechseln sofort nach deiner Auswahl. Ältere Texte bleiben unverändert. Teammitglieder erhalten Fragen zu Fleet und Family in ihrer eigenen Sprache. Entwürfe an andere bleiben in der Sprache des jeweiligen Gesprächs.
- **Dieses Gerät**: **App installieren**, **Benachrichtigungen** mit **Test senden** und **Heller Modus** gelten nur für diesen Browser oder dieses Handy. Siehe [App installieren und Benachrichtigungen einschalten](phone-app.md). Auf [Omarchy](omarchy.md) gibt es außerdem **Omarchy-Theme**. Von Mitte Dezember bis Anfang Januar kannst du mit **Festlicher Look** den Schnee und den Hut des Roboters ausschalten.
- **Spracheingabe**: wie deine gesprochenen Worte in Text umgewandelt werden und welche Stimme Talk live verwendet. Siehe [Spracheingabe](voice-input.md) und [Live sprechen](talk-live.md).
- **Browser der Machine öffnen ↗**: der Browser, den deine Machine für Websites wie LinkedIn verwendet.
- **Fleet-Regeln**: siehe [Teilregeln](sharing-rules.md).
- **Exportieren**:
  - **Alles**: alles, was deine Machine weiß, in einer verschlüsselten Datei, zum Übertragen oder Aufbewahren. Mit **Importieren** kannst du eine Datei importieren. Siehe [Auf einen anderen Computer übertragen](moving.md).
  - **Wissen für eine andere KI**: was deine Machine gelernt hat, in Dateien, die jede KI lesen kann. Siehe [Wissen für eine andere KI](knowledge-export.md).

## Version

Die Version, die deine Machine ausführt. Updates werden automatisch installiert. Wenn für eine gehostete Machine eine neuere Version verfügbar ist, installiert **Jetzt aktualisieren** sie sofort. Das dauert ein paar Minuten. Deine Daten bleiben erhalten.

Auf deinem eigenen Computer installiert ein nächtlicher Prozess jede neue, signierte Version unter Linux, Windows und macOS. Wenn ein Update fehlschlägt oder eine Woche hinterherhinkt, informiert dich eine Aufgabe darüber. Siehe [Auf deinem eigenen Computer ausführen](self-hosted-setup.md).

## Suche nach Bedeutung

Unter **Einstellungen** > **Modell** findest du die Einstellung. Sie findet E-Mails, Nachrichten und Notizen nach ihrem Thema, nicht nur nach ihren Wörtern. Auf einer gehosteten Machine übernimmt das eine kleine KI direkt auf der Machine. Dabei werden keine Daten irgendwohin gesendet. Ab 8 GB Arbeitsspeicher ist die Funktion aktiviert. Bei 4 GB kannst du sie über den Schalter aktivieren. Sie nutzt etwa ein halbes Gigabyte. Bei einer stark ausgelasteten Machine kann sie dadurch langsamer werden. Ist sie ausgeschaltet, sucht die Vorbereitung einer Aufgabe weiterhin anhand von Wörtern nach passenden Nachrichten.

Auf deinem eigenen Computer ist es der Block `embeddings` in `config.json`. Starte die Machine nach einer Änderung neu.

## Auf dieser Machine

Wenn deine Machine auf deinem eigenen Computer läuft, erledigst du einige Dinge dort in einem Terminal:

- Die Einstellungsdatei `config.json`: alle Einstellungen an einem Ort. Starte die Machine nach einer Änderung neu.
- `assistant connect`: füge eine Quelle hinzu, zum Beispiel `assistant connect gmail` oder `assistant connect outlook`.
- `assistant telegram on` oder `off`: Nachrichten auf Telegram. Siehe [Telegram](telegram.md).
- `assistant doctor`: überprüft alles und gibt für jedes Problem eine Lösung aus.

## Deine Adressen

Alle Adressen von dir, die deine Machine gefunden hat: deine Konten, Gmail- oder Outlook-Aliase, dein Kalender sowie deine Slack- und Intercom-Profile. E-Mails und Termine von all diesen Adressen gelten als deine. **Entfernen** entfernt eine Adresse, die nicht dir gehört.

Eine gemeinsam genutzte Adresse wie info@ oder eine Google Group gilt nie automatisch als deine. Bei Adressen, bei denen sich deine Machine nicht sicher ist, findest du sie unter **Vielleicht deine**. Wähle eine Option:

- **Meine: Nur ich beantworte sie**: Die Adresse gilt als deine. E-Mails an sie können zu deinen Aufgaben werden.
- **Vom Team: Andere beantworten sie auch**: Die Adresse gilt nicht als deine. E-Mails, die nur an diese Adresse gingen, erzeugen keine Aufgaben oder Entwürfe für dich. Sie fließen trotzdem in den Graph ein.
- **Nicht meine**: Die Adresse gilt nicht als deine.

Entscheide danach, wer die Adresse heute beantwortet. Ein gemeinsames Postfach wie support@ gehört dem Team. Eine Adresse wie partnerships@, die nur du beantwortest, gehört dir. Ändere die Einstellung, sobald auch andere die Adresse beantworten.

Mit **Ändern** in der Zeile kannst du die Einstellung später ändern. Deine eigene Anmeldeadresse gilt immer als deine.

### Domains deiner Firma

Die Domains deiner eigenen Adressen gelten als Domains deiner Firma. Verwendest du noch eine andere, zum Beispiel acme.co neben acme.com? Gib sie unter **Domains deiner Firma** ein und klicke auf **Hinzufügen**.

Personen dort gelten dann als Kolleginnen und Kollegen, nicht als Kundinnen und Kunden. Ihre Nachrichtenverläufe erscheinen nicht im Team Graph, und dafür wird keine Organisation erstellt. Mit **Entfernen** kannst du die Domain wieder löschen. Kostenlose E-Mail-Domains wie gmail.com lassen sich nicht hinzufügen.

Ein Gmail-Alias von dir kann auch als **Von** für einen Entwurf verwendet werden, wenn Gmail bestätigt, dass du über diesen Alias senden kannst. Siehe [Gmail](gmail.md#what-it-can-send).
