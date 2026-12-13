---
title: Gmail
area: connections
summary: Liest deine Mails und entwirft Antworten in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e75b65d19ce3d8ac
---
## Was gelesen wird

Alle deine Mails: die der letzten 7 Tage, wenn du Gmail verbindest, und danach alle neuen, gesendeten wie empfangenen. Neue Mails erreichen deine Machine in etwa einer Minute. Auch deine gesendeten Mails werden berücksichtigt, damit sie lernt, wie du schreibst und was du versprochen hast.

Mails, die du über einen Sendealias empfängst, zeigen den Alias als Absender. Wenn Gmail eine Mail von diesem Alias als gesendet markiert, wird sie als von dir gesendet angezeigt.

Werbung, Newsletter sowie Mails aus den Kategorien „Updates“ und „Foren“ werden zunächst kurz geprüft: Absender, Betreff und ein paar Wörter, oft mehrere auf einmal. Wenn eine Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine Mail bleibt ungeprüft.

Eine Emoji-Reaktion aus Gmail erscheint als kleines Emoji unter der E-Mail, auf die sie sich bezieht, und nicht als eigene E-Mail. Darauf muss nie geantwortet werden und sie wird nie zu einer Aufgabe.

## Dateien in deinen E-Mails

Deine Machine speichert auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind. Sie zerlegt ihn in Abschnitte und merkt sich, woher jeder Abschnitt stammt: von einer Seite, einer Überschrift, Zellen eines Tabellenblatts oder einer Folie. Bei der Arbeit an einer Aufgabe, bei Fragen und für eine verbundene KI mit aktivierten **Nachrichten** wird dann der passende Abschnitt zusammen mit dem Dateinamen und der E-Mail bereitgestellt, an die die Datei angehängt war.

- Eine Datei ist Wissen und wird nie allein zu einer Aufgabe.
- Sie folgt der E-Mail: Sie bleibt in derselben Kategorie „Arbeit“ oder „Privat“ (ein privater Thread im Arbeitskonto bleibt „Privat“), unterliegt denselben Regeln und wird entfernt, wenn die E-Mail entfernt wird. Bei aktiviertem Nachrichtenschutz wird sie verschlüsselt.
- Dieselbe Datei in mehreren E-Mails wird nur einmal gelesen. Dateien über 10 MB, eingescannte PDFs und andere Dateitypen werden nicht gespeichert.
- Bei Outlook und anderen E-Mail-Diensten (IMAP) werden nur Dateien aus Mails der letzten 30 Tage gelesen. Diese Postfächer geben nicht an, wann ältere Mails gelöscht werden.
- Dateien aus neuen Mails werden nach dem ersten Durchgang nach und nach im Hintergrund verarbeitet, danach die aus älteren Mails. Der Vorgang wird wie bei [Verlauf](history.md) pausiert. Keine KI liest die Dateien.

## Was gesendet werden kann

Eine E-Mail aus einer Aufgabe, und erst, wenn du sie freigibst. **Ausführen** erstellt einen Entwurf. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Nichts wird gesendet, bis du **Jetzt senden** drückst. Bei **Mit Google anmelden** wird Google auch um die Berechtigung zum Senden gebeten. Mit deiner eigenen App auf deinem eigenen Computer ist der Zugriff zunächst nur lesend, bis du selbst das Senden einrichtest.

Unter **Von** erscheint bei der Prüfung eine kleine Auswahlliste, wenn Gmail diesem Postfach erlaubt, als einer deiner Aliasse zu senden. In den Einstellungen ist das ein Alias, der als **Meine** markiert ist ([Deine Adressen](settings.md#your-addresses)). Eine Antwort auf eine E-Mail, die an diesen Alias gesendet wurde, wird von diesem Alias aus erstellt. Neue Mails werden von deiner Postfachadresse aus erstellt. Unmittelbar vor dem Senden wird Gmail noch einmal gefragt. Wenn Gmail die Adresse nicht bestätigt, wird nichts gesendet.

Eine Antwort wird in den Thread der E-Mail eingefügt, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, in dem die E-Mail eingegangen ist, weist die Aufgabe vor dem Senden darauf hin. Die Antwort landet trotzdem im Thread der ursprünglichen E-Mail.

Nach dem Senden einer Antwort wird der Thread für einige Tage aus deinem Posteingang entfernt und mit dem Label „Zurückgestellt“ versehen (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach erscheint er wieder oder früher, wenn jemand antwortet. Er bleibt nie über die Frist der Aufgabe hinaus ausgeblendet: Am Arbeitstag davor ist er wieder da. Ist die Aufgabe heute fällig, bleibt er in deinem Posteingang. Bei der Prüfung wird vor dem Senden darauf hingewiesen. Das betrifft nur dein Postfach: Eine Antwort, die lediglich die Arbeit verspricht, lässt die Aufgabe offen.

Reagiere von hier aus einmal auf eine direkte E-Mail von einer einzelnen persönlichen Gmail-Adresse an dich, sofern deine Verbindung senden kann. Gmail stellt die Reaktion als Antwort zu. Nach der Zustellung lässt sie sich nicht zurücknehmen. Bei Gruppenmails, Blindkopien und geschützten Mails gibt es keine Auswahlliste.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **E-Mail und Kalender** auf **Google verbinden** und melde dich an. Auf Googles Seite wird Salesflare als Anbieter von The Machine genannt.
3. Gmail und Google Kalender werden gemeinsam verbunden.

Hast du dich mit Google registriert und auf diesem Bildschirm Gmail und Kalender erlaubt? Dann werden beide automatisch verbunden. Gesendet wird nur, wenn du auf „Senden“ drückst.

Oder über das Dashboard: **Verbindungen**, **E-Mail**, Gmail auswählen und auf **Mit Google anmelden** drücken. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail aus.
2. Drücke auf **Mit Google anmelden** und melde dich im geöffneten Tab an. Gmail und Google Kalender werden gemeinsam verbunden.

Wenn dein Computer nicht gekoppelt ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke auf **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Kalender für dieselbe Adresse wird ebenfalls verbunden.

Ein Google-Workspace-Admin muss der App möglicherweise zuerst in der Admin-Konsole Zugriff gewähren.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Kalender für diese Adresse getrennt und deine Machine löscht die Anmeldedaten. Deine anderen Machines behalten ihre Verbindungen. Im Dashboard führt **Trennen ↗** unter „Verbindungen“ dorthin. Über **Neu verbinden** meldest du dich dort wieder an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann Gmail, **Details** und **Trennen**. Dadurch wird das Lesen beendet. Bereits importierte Inhalte bleiben erhalten. Wenn keine andere Funktion diese Google-Anmeldung verwendet, wird sie gelöscht. Deine anderen Machines behalten ihre Verbindungen.

## In Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“, dann „Verbindungen zu Drittanbieter-Apps und -Diensten“ und entferne Salesflare (bei „Mit Google anmelden“ oder einer gehosteten Machine) oder deine eigene App.
