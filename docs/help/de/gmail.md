---
title: Gmail
area: connections
summary: Liest deine E-Mails und verfasst Antworten in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 90401dd20d64c705
---
## Was gelesen wird

Alle deine E-Mails: beim Verbinden die der letzten 7 Tage, danach alle neuen, eingehenden und ausgehenden. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch von dir gesendete E-Mails zählen. So lernt sie, wie du schreibst und was du versprochen hast.

E-Mails, die du über eine Sendeadresse empfängst, zeigen diese Adresse als Absender. Wenn Gmail eine E-Mail von dieser Adresse als gesendet markiert, wird sie als deine E-Mail angezeigt.

Werbe-E-Mails, Newsletter sowie E-Mails aus „Updates“ und „Foren“ werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine bleibt ungesehen außen vor.

Eine Emoji-Reaktion aus Gmail wird als kleines Emoji unter der E-Mail angezeigt, auf die sie sich bezieht, nicht als eigene E-Mail. Sie erfordert nie eine Antwort und wird nie zu einer Aufgabe.

## Dateien in deinen E-Mails

Deine Machine bewahrt auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien auf, die an deine E-Mails angehängt sind. Sie speichert ihn in Abschnitten und hält fest, wo jeder Abschnitt zu finden ist: auf einer Seite, unter einer Überschrift, in den Zellen eines Tabellenblatts oder auf einer Folie. Bei der Arbeit an einer Aufgabe, in „Fragen“ und für eine verbundene KI mit aktivierten **Nachrichten** wird dann der passende Abschnitt zusammen mit dem Dateinamen und der E-Mail bereitgestellt, mit der die Datei kam.

- Eine Datei ist Wissen und wird nie von selbst zu einer Aufgabe.
- Sie gehört zu ihrer E-Mail: dieselbe Zuordnung zu Arbeit oder Privat (ein privater Thread in einem geschäftlichen Postfach bleibt Privat), dieselben Regeln, und sie wird gelöscht, wenn die E-Mail gelöscht wird. Bei aktiviertem Nachrichtenschutz ist sie verschlüsselt.
- Dieselbe Datei in mehreren E-Mails wird nur einmal gelesen. Dateien über 10 MB, eingescannte PDFs und andere Dateitypen werden nicht gespeichert.
- Bei Outlook und anderen E-Mail-Diensten (IMAP) werden nur Dateien aus E-Mails der letzten 30 Tage gelesen. Diese Postfächer geben nicht an, wann du ältere E-Mails löschst.
- Dateien aus neuen E-Mails werden im Hintergrund nach und nach verarbeitet, danach die aus älteren E-Mails, sobald der erste Durchgang abgeschlossen ist. Wie beim [Verlauf](history.md) wird die Verarbeitung pausiert. Keine KI liest die Dateien.

## Was gesendet werden kann

Eine E-Mail aus einer Aufgabe, und erst nachdem du sie freigegeben hast. **Ausführen** erstellt einen Entwurf. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird erst, wenn du **Jetzt senden** drückst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Wenn du deine eigene App auf deinem eigenen Computer verwendest, ist die Anmeldung nur lesend, bis du selbst den Versand einrichtest.

**Von** in der Prüfung ist ein kleines Auswahlmenü, wenn Gmail es diesem Postfach erlaubt, E-Mails über eine deiner Sendeadressen zu senden (eine, die in den Einstellungen unter [Deine Adressen](settings.md#your-addresses) mit **Meine** gekennzeichnet ist). Eine Antwort auf eine E-Mail, die an diese Adresse ging, wird von dort gesendet. Neue E-Mails werden von der Adresse deines Postfachs gesendet. Direkt vor dem Senden wird Gmail erneut gefragt. Bestätigt Gmail die Adresse nicht, wird nichts gesendet.

Eine Antwort wird in den Thread der E-Mail eingefügt, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, an das die E-Mail kam, weist die Aufgabe dich vor dem Senden darauf hin. Die Antwort landet trotzdem in deren Thread.

Nachdem eine Antwort gesendet wurde, wird ihr Thread für einige Tage (3, sofern in der Aufgabe nichts anderes angegeben ist) mit dem Label „Zurückgestellt“ aus deinem Posteingang entfernt und kommt danach wieder zurück, oder früher, wenn jemand antwortet. Er bleibt nie über den Fälligkeitstermin der Aufgabe hinaus entfernt: Am Arbeitstag davor ist er wieder da. Ist die Aufgabe heute fällig, bleibt er in deinem Posteingang. Die Prüfung weist dich vor dem Senden darauf hin. Das gilt für dein Postfach: Eine Antwort, die die Arbeit nur verspricht, lässt die Aufgabe offen.

Reagiere von hier aus einmal auf eine direkte E-Mail von einer persönlichen Gmail-Adresse an deine Adresse, sofern deine Verbindung E-Mails senden kann. Gmail stellt die Reaktion als Antwort zu. Nach der Zustellung kann sie nicht zurückgenommen werden. Für Gruppen-E-Mails, Blindkopien und geschützte E-Mails gibt es keine Auswahlmöglichkeit.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **E-Mail und Kalender** auf **Google verbinden** und melde dich an. Auf der Google-Seite wird Salesflare als Anbieter von The Machine genannt.
3. Gmail und Google Kalender werden gemeinsam verbunden.

Wenn du dich mit Google registriert und auf dieser Seite Gmail und Kalender erlaubt hast, werden sie automatisch verbunden. E-Mails werden nur gesendet, wenn du auf „Senden“ drückst.

Oder im Dashboard: **Verbindungen**, **E-Mail**, Gmail auswählen und auf **Mit Google anmelden** drücken. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail aus.
2. Drücke auf **Mit Google anmelden** und melde dich im geöffneten Tab an. Gmail und Google Kalender werden gemeinsam verbunden.

Durch das Koppeln wird die Machine mit deinem Konto verknüpft. Für Gmail ist weiterhin eine eigene Google-Anmeldung nötig. Wenn bei einer Gmail-Verbindung **Noch nicht eingerichtet** steht, drücke dort auf **Gmail verbinden**, um den Zugriff zu erlauben. Bis dahin wartet sie und zählt nicht als fehlgeschlagene Synchronisierung.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke auf **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Kalender für dieselbe Adresse wird ebenfalls verbunden.

Ein Google-Workspace-Admin muss der App eventuell zuerst in der Admin-Konsole Zugriff erlauben.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Gmail und Kalender für diese Adresse werden getrennt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Verbindungen. Im Dashboard führt **Trennen ↗** unter Verbindungen dorthin. Mit **Neu verbinden** kannst du dich dort erneut anmelden, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle Gmail aus, dann **Details** und anschließend **Trennen**. Die E-Mails werden nicht mehr gelesen. Bereits importierte Inhalte bleiben erhalten. Wenn keine andere Verbindung diese Google-Anmeldung nutzt, wird sie vergessen. Deine anderen Machines behalten ihre Verbindungen.

## Auf Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“ und dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort Salesflare (bei „Mit Google anmelden“ oder einer gehosteten Machine) oder deine eigene App.
