---
title: Gmail
area: connections
summary: Liest deine E-Mails und entwirft Antworten in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4c90de9b9bc34fd8
---
## Was gelesen wird

Alle deine E-Mails: beim Verbinden die der letzten 7 Tage, danach alle neuen, eingehenden und ausgehenden. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch von dir gesendete E-Mails werden berücksichtigt. So lernt sie, wie du schreibst und was du versprochen hast.

E-Mails, die du über einen Sendealias empfängst, zeigen diesen Alias als Absender. Wenn Gmail eine E-Mail von diesem Alias als gesendet markiert, wird sie als deine angezeigt.

Werbung, Newsletter und E-Mails aus den Kategorien Updates und Foren werden zunächst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine davon wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Nichts wird ungesehen übersprungen.

Eine Emoji-Reaktion in Gmail wird als kleines Emoji unter der E-Mail angezeigt, auf die sie sich bezieht, nicht als eigene E-Mail. Sie braucht nie eine Antwort und wird nie zu einer Aufgabe.

## Dateien in deinen E-Mails

Deine Machine speichert auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind. Sie zerlegt ihn in Abschnitte und merkt sich, woher jeder Abschnitt stammt: von einer Seite, einer Überschrift, den Zellen eines Tabellenblatts oder einer Folie. Bei der Arbeit an einer Aufgabe, in „Fragen“ und für eine verbundene KI mit aktivierten **Nachrichten** wird dann der passende Abschnitt mit dem Dateinamen und der E-Mail bereitgestellt, an die die Datei angehängt war.

- Eine Datei ist Wissen und für sich allein nie eine Aufgabe.
- Sie folgt ihrer E-Mail: derselben Kategorie „Arbeit“ oder „Persönlich“ (ein persönlicher Thread in einem geschäftlichen Postfach bleibt „Persönlich“), denselben Regeln und wird zusammen mit der E-Mail gelöscht. Wenn der Nachrichtenschutz aktiviert ist, wird sie verschlüsselt.
- Dieselbe Datei wird nur einmal gelesen, auch wenn sie in mehreren E-Mails vorkommt. Dateien über 10 MB, gescannte PDFs und andere Dateitypen werden nicht gespeichert.
- Bei Outlook und anderen E-Mail-Diensten (IMAP) werden nur Dateien aus E-Mails der letzten 30 Tage gelesen. Diese Postfächer melden nicht, wenn du ältere E-Mails löschst.
- Dateien aus neuen E-Mails werden im Hintergrund nach und nach verarbeitet, danach die aus älteren E-Mails. Das beginnt nach der ersten Prüfung. Wie bei [Verlauf](history.md) wird die Verarbeitung pausiert. Keine KI liest die Dateien.

## Was gesendet werden kann

Eine E-Mail aus einer Aufgabe, und erst, nachdem du sie freigegeben hast. Mit **Ausführen** wird ein Entwurf erstellt. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird erst, wenn du **Jetzt senden** drückst. Bei **Mit Google anmelden** wird Google auch um Zugriff zum Senden gebeten. Mit deiner eigenen App auf deinem eigenen Computer ist der Zugriff nach der Anmeldung zunächst nur lesend. Den Zugriff zum Senden musst du selbst hinzufügen.

Unter **Von** kannst du in der Prüfansicht einen Alias auswählen, wenn Gmail erlaubt, dass dieses Postfach als einer deiner Aliasse sendet. Wähle in den Einstellungen unter [Deine Adressen](settings.md#your-addresses) einen Alias mit der Markierung **Meine** aus. Eine Antwort auf eine E-Mail, die an diesen Alias ging, wird von diesem Alias gesendet. Neue E-Mails werden von deiner Postfachadresse gesendet. Direkt vor dem Senden fragt Gmail noch einmal nach. Wenn Gmail die Adresse nicht bestätigt, wird nichts gesendet.

Eine Antwort wird in den Thread der E-Mail eingefügt, auf die sie antwortet. Wenn sie aus einem anderen deiner Postfächer gesendet wird als dem, in dem die E-Mail eingegangen ist, weist die Aufgabe dich vor dem Senden darauf hin. Die Antwort landet trotzdem im Thread der ursprünglichen E-Mail.

Nachdem eine Antwort gesendet wurde, verschwindet ihr Thread für ein paar Tage aus deinem Posteingang und erhält das Label „Zurückgestellt“ (standardmäßig 3 Tage, außer in der Aufgabe steht etwas anderes). Danach erscheint er wieder oder früher, wenn jemand antwortet. Er bleibt nie länger als bis zum Fälligkeitstermin der Aufgabe verborgen: Am Arbeitstag davor erscheint er wieder. Ist die Aufgabe heute fällig, bleibt der Thread in deinem Posteingang. Die Prüfansicht weist dich vor dem Senden darauf hin. Das gilt für dein Postfach: Wenn eine Antwort nur die Arbeit verspricht, bleibt die Aufgabe offen.

Reagiere von hier aus einmal auf eine direkte E-Mail von einer privaten Gmail-Adresse an dich, wenn deine Verbindung E-Mails senden kann. Gmail sendet die Reaktion als Antwort. Nach der Zustellung kann sie nicht zurückgenommen werden. Für E-Mails an Gruppen, Blindkopien und geschützte E-Mails gibt es keine Auswahlmöglichkeit.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **E-Mail und Kalender** auf **Google verbinden** und melde dich an. Auf der Google-Seite wird Salesflare als Anbieter von The Machine angezeigt.
3. Gmail und Google Kalender werden zusammen verbunden.

Wenn du dich mit Google registriert und auf dieser Seite den Zugriff auf Gmail und Kalender erlaubt hast, werden sie automatisch verbunden. E-Mails werden nur mit deiner Freigabe gesendet.

Oder im Dashboard: Öffne **Verbindungen**, wähle **E-Mail**, dann Gmail und drücke auf **Mit Google anmelden**. Wenn du fertig bist, kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem er [mit deinem Konto verknüpft wurde](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail.
2. Drücke auf **Mit Google anmelden** und melde dich im neuen Tab an. Gmail und Google Kalender werden zusammen verbunden.

Durch die Verknüpfung wird die Machine mit deinem Konto verbunden. Für Gmail musst du dich trotzdem separat bei Google anmelden. Wenn bei einer Gmail-Verbindung **Noch nicht eingerichtet** steht, drücke dort auf **Gmail verbinden**, um den Zugriff zu erlauben. Bis dahin wartet die Verbindung. Sie wird nicht als fehlgeschlagene Synchronisierung gezählt.

Wenn die Machine nicht verknüpft ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke auf **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Kalender für dieselbe Adresse wird ebenfalls verbunden.

Möglicherweise muss ein Google-Workspace-Administrator die App zuerst in der Admin-Konsole erlauben.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Gmail und Kalender für diese Adresse werden getrennt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Verbindung. Über **Trennen ↗** unter „Verbindungen“ im Dashboard gelangst du dorthin. Mit **Neu verbinden** meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle Gmail, dann **Details** und **Trennen**. E-Mails werden nicht mehr gelesen. Bereits importierte Inhalte bleiben erhalten. Wenn keine andere Verbindung diese Google-Anmeldung verwendet, wird sie vergessen. Deine anderen Machines behalten ihre Verbindung.

## In Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“, dann „Verbindungen zu Drittanbieter-Apps und -Diensten“, und entferne Salesflare (bei „Mit Google anmelden“ oder auf einer gehosteten Machine) oder deine eigene App.
